#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 SQLite 导出站点数据。--check 只比对不写盘（语义比对，忽略缩进与浮点写法）。
用法：python scripts/from_sql.py [--check]
"""
import argparse
import json
import os
import sqlite3
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SL_FIELDS = ["id", "name", "vendor_category", "address", "city", "state", "hq_country", "founded_year",
             "employees", "facility_sqft", "revenue_range", "industries", "role", "summary",
             "certs", "bhs_customers", "capability_json", "score_vertical", "score_process",
             "evidence_level", "todo", "watchlist", "reject_reason", "revive_condition",
             "source_url", "source_ids", "first_seen", "last_checked"]
SRC_FIELDS = ["id", "url", "title", "publisher", "kind", "grade", "category", "country_code",
               "priority", "frequency_days", "active", "access_status", "blocked_reason",
               "first_seen", "last_checked", "last_change", "note"]
PT_FIELDS = ["name", "x", "y", "city", "city_cn", "state", "precision", "lat", "lon", "img",
             "img_note", "img_source", "img_kind"]
RFQ_FIELDS = ["id", "vendor_category", "seq", "question", "why", "expected"]


def safe_path(p):
    base = os.path.realpath(BASE)
    target = os.path.realpath(p)
    if os.path.commonpath([base, target]) != base:
        raise SystemExit("拒绝越界路径：%s" % p)
    return target


def load_json(p):
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.path.join(BASE, "db", "sourcing.sqlite3"))
    ap.add_argument("--intel", default=os.path.join(BASE, "intel.json"))
    ap.add_argument("--map", dest="mapf", default=os.path.join(BASE, "supplier-map.json"))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    db = safe_path(a.db)
    if not os.path.isfile(db):
        raise SystemExit("数据库不存在：%s（先跑 scripts/to_sql.py）" % db)
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row

    meta = {r["key"]: r["value"] for r in con.execute("SELECT key,value FROM meta")}
    out = {"asof": meta.get("asof", ""), "version": meta.get("version", ""), "method": meta.get("method", "")}

    out["supplier_links"] = []
    for r in con.execute("SELECT %s, source_ids FROM supplier_links ORDER BY vendor_category, id" % ",".join(SL_FIELDS)):
        d = {k: r[k] for k in SL_FIELDS}
        try:
            d["source_ids"] = json.loads(r["source_ids"] or "[]")
        except Exception:
            d["source_ids"] = []
        out["supplier_links"].append(d)

    out["sources"] = []
    for r in con.execute("SELECT %s FROM sources ORDER BY id" % ",".join(SRC_FIELDS)):
        s = {k: r[k] for k in SRC_FIELDS}
        s["active"] = bool(s["active"])
        out["sources"].append(s)

    out["rfq_items"] = [{k: r[k] for k in RFQ_FIELDS}
                        for r in con.execute("SELECT %s FROM rfq_items ORDER BY vendor_category, seq" % ",".join(RFQ_FIELDS))]

    old_map = load_json(safe_path(a.mapf)) or {}
    smap = {"viewBox": old_map.get("viewBox", "0 0 1000 626"), "w": old_map.get("w", 1000.0),
            "h": old_map.get("h", 626.24), "states": old_map.get("states", []),
            "points": [], "unlocated": old_map.get("unlocated", [])}
    for r in con.execute("SELECT %s, names FROM map_points ORDER BY y, x, name" % ",".join(PT_FIELDS)):
        d = {k: r[k] for k in PT_FIELDS}
        try:
            names = json.loads(r["names"] or "[]")
        except Exception:
            names = []
        if names:
            d["names"] = names
        smap["points"].append(d)
    con.close()

    n_sl, n_src, n_pt = len(out["supplier_links"]), len(out["sources"]), len(smap["points"])

    if a.check:
        old_intel = load_json(safe_path(a.intel))
        same_intel = old_intel is not None and out == old_intel
        same_map = (old_map is not None
                    and {k: v for k, v in smap.items() if k != "points"} ==
                        {k: v for k, v in old_map.items() if k != "points"}
                    and sorted(smap.get("points", []), key=lambda p: p.get("name", "")) ==
                        sorted(old_map.get("points", []), key=lambda p: p.get("name", "")))
        print("intel.json 一致：%s / supplier-map.json 一致：%s" % (same_intel, same_map))
        print("记录：supplier_links %d / sources %d / points %d" % (n_sl, n_src, n_pt))
        sys.exit(0 if (same_intel and same_map) else 1)

    dump = lambda o: json.dumps(o, ensure_ascii=False, indent=1)
    open(safe_path(a.intel), "w", encoding="utf-8").write(dump(out) + "\n")
    open(safe_path(a.mapf), "w", encoding="utf-8").write(dump(smap) + "\n")
    print("已导出 intel.json（%d 家供应商 / %d 条来源 / %d 条 RFQ）与 supplier-map.json（%d 个点位）"
          % (n_sl, n_src, len(out["rfq_items"]), n_pt))


if __name__ == "__main__":
    main()
