#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""站点自检：占位符残留 / 关键节点渲染 / 数据自洽。
有 Chrome 时用 file:// dump-dom 统计节点；无浏览器时退化为静态检查。
用法：python scripts/verify_site.py --dir build/offline
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHROME_CANDIDATES = [
    os.environ.get("CHROME_PATH", ""),
    "/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable", "/snap/bin/chromium",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    r"C:/Program Files/Google/Chrome/Application/chrome.exe",
]


def chrome_path():
    for c in CHROME_CANDIDATES:
        if c and os.path.isfile(c):
            return c
    return ""


def render(chrome, page):
    prof = tempfile.mkdtemp(prefix="vrfy-")
    cmd = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
           "--virtual-time-budget=6000", "--dump-dom", "file://" + os.path.abspath(page)]
    out = os.path.join(prof, "dom.html")
    try:
        with open(out, "w", encoding="utf-8", errors="replace") as f:
            subprocess.run(cmd, stdout=f, stderr=subprocess.DEVNULL, timeout=120)
        with open(out, encoding="utf-8", errors="replace") as f:
            return f.read()
    except subprocess.TimeoutExpired:
        return ""
    finally:
        shutil.rmtree(prof, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--chrome", default="")
    a = ap.parse_args()

    root = os.path.abspath(a.dir)
    idx = os.path.join(root, "index.html")
    if not os.path.isfile(idx):
        print(json.dumps({"ok": False, "reason": "index.html 缺失"}, ensure_ascii=False))
        sys.exit(1)

    report, ok = {}, True
    html_src = open(idx, encoding="utf-8").read()
    left = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", html_src)))
    if left:
        report["placeholder_left"] = left
        ok = False

    intel_path = os.path.join(root, "intel.json")
    if os.path.isfile(intel_path):
        intel = json.load(open(intel_path, encoding="utf-8"))
        ids = {s["id"] for s in intel["sources"]}
        dangling = [r["id"] for r in intel["supplier_links"]
                    if not r.get("source_ids") or any(i not in ids for i in r["source_ids"])]
        report["records"] = len(intel["supplier_links"])
        report["sources"] = len(intel["sources"])
        report["rfq"] = len(intel.get("rfq_items", []))
        report["dangling_sources"] = dangling
        if dangling:
            ok = False
    elif not os.path.isfile(os.path.join(root, "intel.data.js")):
        report["data"] = "缺 intel.json / intel.data.js"
        ok = False

    if not all(k in html_src for k in ("supplier-us-map", "sc-body", "rfq-cols", "kpis")):
        report["dom_missing"] = True
        ok = False

    chrome = a.chrome or chrome_path()
    if chrome:
        dom = render(chrome, idx)
        if not dom:
            report["render"] = "失败（超时或无输出）"
            ok = False
        else:
            report["pins"] = len(re.findall(r'class="pin\b', dom))
            report["rows"] = len(re.findall(r'<tr data-id="', dom))
            report["kpi"] = len(re.findall(r'class="kpi', dom))
            if re.search(r"数据加载失败|暂无数据", dom):
                report["empty_flag"] = True
                ok = False
            if report["rows"] == 0 or report["pins"] == 0:
                ok = False
    else:
        report["render"] = "跳过（未找到 Chrome/Chromium，可用 CHROME_PATH 指定）"

    print(json.dumps({"ok": ok, "dir": root, "report": report}, ensure_ascii=False, indent=1))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
