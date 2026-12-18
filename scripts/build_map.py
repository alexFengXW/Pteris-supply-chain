#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按供应商总部城市重建 supplier-map.json 点位（同城合并为一点）。

投影：Albers 等积（标准纬线 29.5°N / 45.5°N，中央经线 96°W），跳过 AK/HI/PR，
与 db/us-states.json 的 48 州州界共用同一 viewBox（0 0 1000 626）。

用法：python scripts/build_map.py [--check]
"""
import argparse
import json
import math
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATES = os.path.join(BASE, "db", "us-states.json")

MINX, MAXX, MINY, MAXY, SC, PAD = (
    -0.3688614990, 0.3531712461, -0.2030771166, 0.2446980331, 1362.8190780740, 8.0)

# "City, ST" → (lat, lon, 展示名, 中文名)
CITY_COORDS = {
    "Allen, TX": (33.1032, -96.6706, "Allen, TX", "艾伦"),
    "Atlanta, GA": (33.7490, -84.3880, "Atlanta, GA", "亚特兰大"),
    "Cumming, GA": (34.2073, -84.1402, "Cumming, GA", "卡明"),
    "New Albany, IN": (38.2856, -85.8241, "New Albany, IN", "新奥尔巴尼"),
    "Springfield, OH": (39.9242, -83.8088, "Springfield, OH", "斯普林菲尔德"),
    "Conroe, TX": (30.3119, -95.4560, "Conroe, TX", "康罗"),
    "Wheatland, PA": (41.2001, -80.4990, "Wheatland, PA", "惠特兰"),
    "Orlando, FL": (28.5383, -81.3792, "Orlando, FL", "奥兰多"),
    "Montrose, CO": (38.4783, -107.8762, "Montrose, CO", "蒙特罗斯"),
    "Alexandria, SD": (43.6536, -97.7792, "Alexandria, SD", "亚历山德里亚"),
    "Jacksonville, FL": (30.3322, -81.6557, "Jacksonville, FL", "杰克逊维尔"),
    "Levittown, PA": (40.1551, -74.8291, "Levittown, PA", "莱维敦"),
    "Sandy, OR": (45.3973, -122.2615, "Sandy, OR", "桑迪"),
    "Winamac, IN": (41.0514, -86.6031, "Winamac, IN", "威纳马克"),
    "Lawrenceville, GA": (33.9562, -83.9880, "Lawrenceville, GA", "劳伦斯维尔"),
    "West Chester, OH": (39.3362, -84.4133, "West Chester, OH", "西切斯特"),
    "El Paso, TX": (31.7619, -106.4850, "El Paso, TX", "埃尔帕索"),
    "Ellenville, NY": (41.7162, -74.3957, "Ellenville, NY", "埃伦维尔"),
    "Ogden, UT": (41.2230, -111.9738, "Ogden, UT", "奥格登"),
    "Jackson, TN": (35.6145, -88.8139, "Jackson, TN", "杰克逊"),
    "Germantown, WI": (43.2286, -88.1104, "Germantown, WI", "日耳曼敦"),
    "Streetsboro, OH": (41.2392, -81.3459, "Streetsboro, OH", "斯特里茨伯勒"),
    "Albertville, AL": (34.2684, -86.2091, "Albertville, AL", "阿尔伯特维尔"),
    "Three Rivers, MI": (41.9437, -85.6322, "Three Rivers, MI", "三河城"),
    "Coopersville, MI": (43.0642, -85.9348, "Coopersville, MI", "库珀斯维尔"),
    "Kittanning, PA": (40.8165, -79.5220, "Kittanning, PA", "基坦宁"),
    "York, PA": (39.9626, -76.7277, "York, PA", "约克"),
    "Kiel, WI": (43.9125, -88.0351, "Kiel, WI", "基尔"),
    "Las Vegas, NV": (36.1699, -115.1398, "Las Vegas, NV", "拉斯维加斯"),
    "Memphis, TN": (35.1495, -90.0490, "Memphis, TN", "孟菲斯"),
    "Bristol, CT": (41.6718, -72.9493, "Bristol, CT", "布里斯托尔"),
    "Salt Lake City, UT": (40.7608, -111.8910, "Salt Lake City, UT", "盐湖城"),
    "Avon, MA": (42.1307, -71.0414, "Avon, MA", "埃文"),
    "Covington, LA": (30.4755, -90.1009, "Covington, LA", "卡温顿"),
    "Springfield, TN": (36.5092, -86.8850, "Springfield, TN", "斯普林菲尔德"),
    "Dallas, TX": (32.7767, -96.7970, "Dallas, TX", "达拉斯"),
    "Chicago, IL": (41.8781, -87.6298, "Chicago, IL", "芝加哥"),
    "Wichita, KS": (37.6872, -97.3301, "Wichita, KS", "威奇托"),
    "Somerset, NJ": (40.4976, -74.4885, "Somerset, NJ", "萨默塞特"),
    "Saddle Brook, NJ": (40.9012, -74.0771, "Saddle Brook, NJ", "萨德尔布鲁克"),
    "Hamilton, OH": (39.3995, -84.5613, "Hamilton, OH", "汉密尔顿"),
    "Riverdale, NJ": (40.9893, -74.3140, "Riverdale, NJ", "里弗代尔"),
    "Hartford, WI": (43.3178, -88.3790, "Hartford, WI", "哈特福德"),
    "High Point, NC": (35.9557, -80.0053, "High Point, NC", "海波因特"),
    "Raleigh, NC": (35.7796, -78.6382, "Raleigh, NC", "罗利"),
    "Hudson, NC": (35.8485, -81.4959, "Hudson, NC", "哈德森"),
    "Kansas City, MO": (39.0997, -94.5786, "Kansas City, MO", "堪萨斯城"),
    "Hollywood, FL": (26.0112, -80.1495, "Hollywood, FL", "好莱坞"),
}


def albers(lon, lat, lat1=29.5, lat2=45.5, lat0=37.5, lon0=-96.0):
    p1, p2, p0 = map(math.radians, (lat1, lat2, lat0))
    lam, phi = math.radians(lon), math.radians(lat)
    n = (math.sin(p1) + math.sin(p2)) / 2
    C = math.cos(p1) ** 2 + 2 * n * math.sin(p1)
    rho = math.sqrt(max(C - 2 * n * math.sin(phi), 0)) / n
    rho0 = math.sqrt(C - 2 * n * math.sin(p0)) / n
    th = n * (lam - math.radians(lon0))
    return rho * math.sin(th), rho0 - rho * math.cos(th)


def project(lon, lat):
    x, y = albers(lon, lat)
    return round((x - MINX) * SC + PAD, 1), round((MAXY - y) * SC + PAD, 1)


def safe_path(p):
    base = os.path.realpath(BASE)
    target = os.path.realpath(p)
    if os.path.commonpath([base, target]) != base:
        raise SystemExit("拒绝越界路径：%s" % p)
    return target


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--intel", default=os.path.join(BASE, "intel.json"))
    ap.add_argument("--map", dest="mapf", default=os.path.join(BASE, "supplier-map.json"))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    intel = json.load(open(safe_path(a.intel), encoding="utf-8"))
    base_map = json.load(open(STATES, encoding="utf-8"))

    buckets, unlocated = {}, []
    for r in intel.get("supplier_links", []):
        if r.get("hq_country") != "美国":
            continue
        key = "%s, %s" % (r.get("city", ""), r.get("state", ""))
        hit = CITY_COORDS.get(key)
        if not hit:
            unlocated.append("%s（%s）" % (r["name"], key.strip(", ")))
            continue
        lat, lon, label, cn = hit
        b = buckets.setdefault(key, {"city": label, "city_cn": cn, "state": r.get("state"),
                                     "lat": lat, "lon": lon, "names": [], "ok": False, "cats": set()})
        b["names"].append(r["name"])
        b["cats"].add(r["vendor_category"])
        if r.get("evidence_level") == "已核实" and not r.get("watchlist"):
            b["ok"] = True

    points = []
    for key, b in buckets.items():
        x, y = project(b["lon"], b["lat"])
        points.append({
            "name": b["names"][0] if len(b["names"]) == 1 else "%s · %d 家" % (b["city_cn"], len(b["names"])),
            "names": b["names"], "x": x, "y": y,
            "city": b["city"], "city_cn": b["city_cn"], "state": b["state"],
            "precision": "city", "lat": b["lat"], "lon": b["lon"],
            "img": "", "img_note": "暂无公开实景图", "img_source": "", "img_kind": "",
            "kind": "ok" if b["ok"] else "todo",
        })
    points.sort(key=lambda p: (p["y"], p["x"]))

    out = {"viewBox": base_map.get("viewBox", "0 0 1000 626"), "w": base_map.get("w", 1000.0),
           "h": base_map.get("h", 626.24), "states": base_map.get("states", []),
           "points": points, "unlocated": unlocated}

    us = sum(1 for r in intel.get("supplier_links", []) if r.get("hq_country") == "美国")
    print("美国记录 %d 条 → 点位 %d 个 / 未定位 %d 家" % (us, len(points), len(unlocated)))
    if unlocated:
        print("  未定位：%s" % "；".join(unlocated))
    if a.check:
        return
    json.dump(out, open(safe_path(a.mapf), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("已写入 %s" % safe_path(a.mapf))


if __name__ == "__main__":
    main()
