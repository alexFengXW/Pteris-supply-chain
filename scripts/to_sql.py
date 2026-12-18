#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 intel.json / supplier-map.json 导入 SQLite（db/sourcing.sqlite3）。幂等。
用法：python scripts/to_sql.py
"""
import argparse
import json
import os
import sqlite3

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = os.path.join(BASE, "db", "schema.sql")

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


def upsert(con, table, row, key="id"):
    cols = list(row)
    sql = "INSERT INTO %s (%s) VALUES (%s) ON CONFLICT(%s) DO UPDATE SET %s" % (
        table, ",".join(cols), ",".join("?" * len(cols)), key,
        ",".join("%s=excluded.%s" % (c, c) for c in cols if c != key))
    con.execute(sql, [row[c] for c in cols])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.path.join(BASE, "db", "sourcing.sqlite3"))
    ap.add_argument("--intel", default=os.path.join(BASE, "intel.json"))
    ap.add_argument("--map", dest="mapf", default=os.path.join(BASE, "supplier-map.json"))
    a = ap.parse_args()

    db = safe_path(a.db)
    intel = json.load(open(safe_path(a.intel), encoding="utf-8"))
    smap = json.load(open(safe_path(a.mapf), encoding="utf-8")) if os.path.isfile(a.mapf) else {"points": []}

    os.makedirs(os.path.dirname(db), exist_ok=True)
    con = sqlite3.connect(db)
    con.executescript(open(SCHEMA, encoding="utf-8").read())

    for k in ("asof", "method", "version"):
        con.execute("INSERT INTO meta(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                    (k, str(intel.get(k, ""))))

    for s in intel.get("sources", []):
        row = {f: s.get(f) for f in SRC_FIELDS}
        row["active"] = 1 if s.get("active", True) else 0
        row["blocked_reason"] = row["blocked_reason"] or ""
        upsert(con, "sources", row)

    for s in intel.get("supplier_links", []):
        row = {f: s.get(f) for f in SL_FIELDS}
        row["source_ids"] = json.dumps(s.get("source_ids", []), ensure_ascii=False)
        row["capability_json"] = s.get("capability_json") or ""
        row["watchlist"] = 1 if s.get("watchlist") else 0
        upsert(con, "supplier_links", row)

    for r in intel.get("rfq_items", []):
        upsert(con, "rfq_items", {f: r.get(f) for f in RFQ_FIELDS})

    for p in smap.get("points", []):
        row = {f: p.get(f) for f in PT_FIELDS}
        row["names"] = json.dumps(p.get("names", []), ensure_ascii=False)
        upsert(con, "map_points", row, key="name")

    con.commit()
    stat = [con.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0]
            for t in ("supplier_links", "sources", "map_points", "rfq_items")]
    con.close()
    print("已导入 %s" % db)
    print("  supplier_links %d / sources %d / map_points %d / rfq_items %d" % tuple(stat))


if __name__ == "__main__":
    main()
