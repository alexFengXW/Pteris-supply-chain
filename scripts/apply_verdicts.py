#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 scripts/verdicts.py 里的核实结论写回 data/*.json（采集层），再走既有管线出库。

用法：python scripts/apply_verdicts.py [--dry-run]
写回内容：事实字段、两个维度的分数、证据级别、观察名单标记与出局原因、todo、摘要，
以及逐条新增来源（含原文摘句，grade=S/A/B/C）。
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verdicts as V  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASOF = V.ASOF
CAT_OF = {"fabricator": "钣金加工商能力", "installer": "安装能力"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    files = {c: os.path.join(BASE, "data", "%s.json" % c) for c in ("fabricators", "installers")}
    payload = {c: json.load(open(p, encoding="utf-8")) for c, p in files.items()}

    all_ids = {}
    next_sid = 200
    for c, pl in payload.items():
        for s in pl["sources"]:
            num = int("".join(ch for ch in s["id"] if ch.isdigit()) or 0)
            next_sid = max(next_sid, num + 1)
        for r in pl["supplier_links"]:
            all_ids[r["id"]] = (c, r)

    stats = dict(upgraded=0, watch=0, cand=0, new_src=0)
    for sid, v in V.V.items():
        if sid not in all_ids:
            sys.exit("未知供应商 id：%s" % sid)
        c, rec = all_ids[sid]
        pl = payload[c]

        for k, val in v["facts"].items():
            rec[k] = val
        sv, sp = v["scores"]
        rec["score_vertical"], rec["score_process"] = sv, sp
        rec["evidence_level"] = "已核实"
        rec["watchlist"] = 1 if v["verdict"] == "watch" else 0
        rec["reject_reason"] = v["reason"] if v["verdict"] == "watch" else ""
        rec["revive_condition"] = v["revive"] if v["verdict"] == "watch" else ""
        rec["last_checked"] = ASOF

        # 来源：同 URL 复用已有 id，否则新增
        by_url = {s["url"]: s["id"] for s in pl["sources"]}
        ids = list(rec.get("source_ids") or [])
        for s in v["sources"]:
            if s["url"] in by_url:
                if by_url[s["url"]] not in ids:
                    ids.append(by_url[s["url"]])
                continue
            new_id = "S%03d" % next_sid
            next_sid += 1
            pl["sources"].append({
                "id": new_id, "url": s["url"], "title": s["title"],
                "publisher": s["publisher"], "kind": s["kind"], "grade": s["grade"],
                "category": "核实补证", "country_code": "USA", "priority": 1,
                "frequency_days": 90, "active": 1,
                "access_status": "blocked" if "Cloudflare" in (v["reason"] + v["facts"].get("certs", "")) and s["grade"] == "C" else "ok",
                "blocked_reason": "官网 Cloudflare 人机验证拦截（HTTP 403）" if s["grade"] == "C" and "Cloudflare" in (v["reason"] + v["facts"].get("certs", "")) else "",
                "first_seen": ASOF, "last_checked": ASOF, "last_change": ASOF,
                "note": s["quote"][:300],
            })
            by_url[s["url"]] = new_id
            ids.append(new_id)
            stats["new_src"] += 1
        rec["source_ids"] = sorted(set(ids))

        if v["verdict"] == "watch":
            stats["watch"] += 1
        else:
            stats["cand"] += 1
        stats["upgraded"] += 1

    print("核实写回：%d 条 → 候选 %d / 观察名单 %d；新增来源 %d 条"
          % (stats["upgraded"], stats["cand"], stats["watch"], stats["new_src"]))
    if a.dry_run:
        print("（dry-run，未落盘）")
        return
    for c, p in files.items():
        with open(p, "w", encoding="utf-8") as f:
            json.dump(payload[c], f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("  已更新 %s：记录 %d / 来源 %d" % (p, len(payload[c]["supplier_links"]), len(payload[c]["sources"])))


if __name__ == "__main__":
    main()
