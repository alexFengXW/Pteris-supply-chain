#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 .verify/<id>/*.txt 里按关键词抽取证据行，便于人工判读。"""
import argparse, os, re, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(BASE, ".verify")
KW = ["airport", "baggage", "bhs", "sortation", "sorter", "parcel", "conveyor", "material handling",
      "iso 9001", "as9100", "aws", "certified", "ul ", "nsf", "employees", "sq", "square",
      "founded", "since 19", "powder coat", "laser", "kw", "ton", "press brake", "deburr",
      "brush", "finishing", "weld", "union", "osha", "emr", "bond", "license", "licens",
      "install", "project", "contract", "clark county", "approved"]

def scan(sid, max_lines=60):
    d = os.path.join(V, sid)
    if not os.path.isdir(d):
        print("  (无数据)"); return
    hits = 0
    for fn in sorted(os.listdir(d)):
        p = os.path.join(d, fn)
        txt = open(p, encoding="utf-8").read()
        url = txt.split("\n")[0]
        lines = [l.strip() for l in txt.split("\n") if l.strip()]
        out = []
        for l in lines:
            low = l.lower()
            if any(k in low for k in KW) and 12 <= len(l) <= 400:
                if l not in out:
                    out.append(l)
        if out:
            print("\n--- %s %s" % (fn, url.replace("URL: ", "")))
            for l in out[:max_lines]:
                print("   ", l[:330])
            hits += 1
    print("\n[%s] 命中文件 %d 个" % (sid, hits))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ids"); ap.add_argument("--max", type=int, default=45)
    a = ap.parse_args()
    for sid in a.ids.split(","):
        print("\n================ %s" % sid.strip())
        scan(sid.strip(), a.max)
