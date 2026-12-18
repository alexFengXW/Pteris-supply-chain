#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把两路采集原始件（data/fabricators.json、data/installers.json）归并为 intel.json。

采集件字段口径不完全一致（安装商侧证据用 A/B 级、打分用 0–10），本脚本做一次规范化，
之后 SQL 才是唯一事实来源：

  data/*.json ──merge_raw.py──► intel.json ──to_sql.py──► SQLite ──from_sql.py──► intel.json

用法：
  python scripts/merge_raw.py
  python scripts/merge_raw.py --raw data --out intel.json
"""
import argparse
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASOF = "2026-12-17"

METHOD = (
    "双品类能力寻源：品类 A 精密钣金加工商（按行业垂直度 + 工序完整度打分，0–5 分），"
    "品类 B BHS 安装承包商（按 live airport 经验 + BHS 实绩打分，0–5 分）。证书只作加分项，"
    "与集成商的关系证据降为加分项而非准入条件。证据分四级：S=合同/招标公示原文，"
    "A=企业官网自述项目页，B=第三方或受限访问页，C=仅名录提及。"
    "证据级别口径：已核实 = 判定该条是否过门槛的关键项都有来源支撑（结论可能是过，也可能是不过）；"
    "观察名单 = 核实后明确不满足当期门槛（无垂直度 / 竞合 / 角色不符），写明出局原因与复活条件；"
    "待核实 = 公开渠道仍拿不到判定关键项。2026-12-17 增补 2 家（Equipment Erectors、Darana Hybrid），均已完成公开渠道核实；截至 2026-12-17，本表无待核实条目。"
)

EVIDENCE_MAP = {"A": "已核实", "B": "待核实", "C": "待核实",
                "已核实": "已核实", "待核实": "待核实", None: "待核实"}


def as_text(v):
    if v is None:
        return "未披露"
    if isinstance(v, list):
        parts = [str(x).strip() for x in v if str(x).strip()]
        return "、".join(parts) if parts else "未披露"
    s = str(v).strip()
    return s if s else "未披露"


def norm_score(v, scale=5):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    if scale == 10:
        x = x / 2.0
    return int(round(max(0.0, min(5.0, x))))


def norm_city(city):
    city = (city or "").strip()
    if not city:
        return "未披露"
    if "未披露" in city:
        inner = city.split("（")[1].split("，")[0].rstrip("）") if "（" in city else ""
        return inner or "未披露"
    return city


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=os.path.join(BASE, "data"))
    ap.add_argument("--out", default=os.path.join(BASE, "intel.json"))
    a = ap.parse_args()

    raw = {}
    for cat in ("fabricators", "installers"):
        p = os.path.join(a.raw, "%s.json" % cat)
        if not os.path.isfile(p):
            sys.exit("缺少采集件：%s" % p)
        raw[cat] = load(p)

    links, sources, seen_names, dropped = [], [], {}, []

    # 安装商先入：turnkey 承包商（如 Five Star）跨品类重复时保留 installer 身份
    for cat in ("installers", "fabricators"):
        payload = raw[cat]
        # 两个品类的采集件都已是 0–5 分制；早期安装商件曾用 0–10，已统一，勿再除 2
        scale = 5
        for r in payload["supplier_links"]:
            name = (r.get("name") or "").strip()
            # 名称归一：去括号注释，再把标点全部去掉（"Cupples' J&J Company Inc." 与
            # "Cupples' J&J Company, Inc." 只差一个逗号，曾因此各建一条）
            key = re.sub(r"\s*[\(（].*?[\)）]", "", name).lower()
            key = re.sub(r"[^a-z0-9]+", "", key) or name.lower()
            same_place = True
            if key in seen_names:
                kept_id, kept = seen_names[key]
                # 同名不同地 → 两家不同主体（如 GA 的 Accufab 与 NC 的 Accu-Fab），不合并
                kc = (kept.get("city") or "").strip().lower()
                ks = (kept.get("state") or "").strip().lower()
                rc = (r.get("city") or "").strip().lower()
                rs = (r.get("state") or "").strip().lower()
                same_place = (not kc or not rc or kc == rc) and (not ks or not rs or ks == rs)
            if key in seen_names and same_place:
                dropped.append("%s（%s 与 %s 重复，保留 %s）" % (name, r.get("id"), kept_id, kept_id))
                # 重复主体的来源并进保留那条，避免证据随去重丢失
                have = list(kept.get("source_ids") or [])
                extra = [sid for sid in (r.get("source_ids") or []) if sid not in have]
                kept["source_ids"] = have + extra
                continue
            seen_names[key] = (r.get("id"), r)

            cap = r.get("capability_json")
            links.append({
                "id": r["id"], "name": name, "vendor_category": r["vendor_category"],
                "address": (r.get("address") or None),
                "city": norm_city(r.get("city")), "state": (r.get("state") or "").strip(),
                "hq_country": "美国" if str(r.get("hq_country", "")).upper() in ("USA", "US", "美国") else as_text(r.get("hq_country")),
                "founded_year": r.get("founded_year"), "employees": r.get("employees"),
                "facility_sqft": r.get("facility_sqft"), "revenue_range": as_text(r.get("revenue_range")),
                "industries": as_text(r.get("industries")), "role": as_text(r.get("role")),
                "summary": as_text(r.get("summary")), "certs": as_text(r.get("certs")),
                "bhs_customers": as_text(r.get("bhs_customers")),
                "capability_json": json.dumps(cap, ensure_ascii=False) if isinstance(cap, (dict, list)) else as_text(cap),
                "score_vertical": norm_score(r.get("score_vertical"), scale),
                "score_process": norm_score(r.get("score_process"), scale),
                "evidence_level": EVIDENCE_MAP.get(r.get("evidence_level"), "待核实"),
                "todo": as_text(r.get("todo")),
                "watchlist": 1 if (r.get("watchlist") and (r.get("reject_reason") or "").strip()) else 0,
                "reject_reason": as_text(r.get("reject_reason")),
                "revive_condition": as_text(r.get("revive_condition")),
                "source_url": as_text(r.get("source_url")), "source_ids": r.get("source_ids") or [],
                "first_seen": r.get("first_seen") or ASOF, "last_checked": r.get("last_checked") or ASOF,
            })
        for s in payload.get("sources", []):
            sources.append({
                "id": s["id"], "url": s["url"], "title": as_text(s.get("title")),
                "publisher": as_text(s.get("publisher")), "kind": as_text(s.get("kind")),
                "grade": s.get("grade") or "C", "category": as_text(s.get("category")),
                "country_code": s.get("country_code") or "USA",
                "priority": s.get("priority") or 2, "frequency_days": s.get("frequency_days") or 90,
                "active": 1 if s.get("active", 1) else 0,
                "access_status": s.get("access_status") or "ok",
                "blocked_reason": as_text(s.get("blocked_reason")),
                "first_seen": s.get("first_seen") or ASOF,
                "last_checked": s.get("last_checked") or ASOF,
                "last_change": s.get("last_change") or ASOF, "note": as_text(s.get("note")),
            })

    src_ids = {s["id"] for s in sources}
    for r in links:
        missing = [i for i in r["source_ids"] if i not in src_ids]
        if missing:
            sys.exit("悬空来源引用：%s → %s" % (r["id"], missing))
        if not r["source_ids"]:
            sys.exit("缺来源：%s" % r["id"])

    links.sort(key=lambda r: (r["vendor_category"], r["id"]))
    sources.sort(key=lambda s: s["id"])
    out = {"asof": ASOF, "version": "2.0.0", "method": METHOD,
           "supplier_links": links, "sources": sources, "rfq_items": []}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")

    print("归并完成：%s" % a.out)
    print("  品类 A 钣金加工商 %d 家 / 品类 B 安装承包商 %d 家 / 来源 %d 条" % (
        sum(1 for r in links if r["vendor_category"] == "fabricator"),
        sum(1 for r in links if r["vendor_category"] == "installer"), len(sources)))
    print("  已核实 %d / 待核实 %d / 观察名单 %d" % (
        sum(1 for r in links if r["evidence_level"] == "已核实"),
        sum(1 for r in links if r["evidence_level"] != "已核实"),
        sum(1 for r in links if r["watchlist"])))
    if dropped:
        print("  去重：%s" % "；".join(dropped))


if __name__ == "__main__":
    main()
