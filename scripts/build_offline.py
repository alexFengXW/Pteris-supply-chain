#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把站点目录打包成可双击打开的离线版（JSON 内联成 <script> 全局变量，绕开 file:// 的 CORS）。
用法：python scripts/build_offline.py --dir .
"""
import argparse
import datetime
import json
import os
import shutil
import sys
import zipfile

DATA = [("intel.json", "intel.data.js", "__INTEL__"),
        ("supplier-map.json", "supplier.data.js", "__SUPPLIERMAP__")]
SKIP_DIRS = {"build", ".git", "__pycache__", "data", "scripts", "docs", "db"}


def js_literal(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def patch_html(path, scripts):
    with open(path, encoding="utf-8", newline="") as f:
        html = f.read()
    if "intel.data.js" in html:
        return False
    anchor = '<script src="app.js"'
    i = html.find(anchor)
    html = html[:i] + scripts + html[i:] if i >= 0 else html.replace("</body>", scripts + "</body>")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(html)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--name", default="")
    a = ap.parse_args()

    site = os.path.abspath(a.dir)
    if not os.path.isfile(os.path.join(site, "index.html")):
        sys.exit("不是站点目录（缺 index.html）：%s" % site)
    out = os.path.abspath(a.out) if a.out else os.path.join(site, "build", "offline")
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)

    for item in os.listdir(site):
        if item.startswith("_") or item in SKIP_DIRS or item.endswith(".zip"):
            continue
        s, d = os.path.join(site, item), os.path.join(out, item)
        shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy2(s, d)

    sizes, scripts = [], []
    for src, dst, g in DATA:
        p = os.path.join(out, src)
        if not os.path.isfile(p):
            continue
        obj = json.load(open(p, encoding="utf-8"))
        with open(os.path.join(out, dst), "w", encoding="utf-8") as f:
            f.write("/* 自动生成，勿手改：离线数据内联 */\nwindow.%s=%s;\n" % (g, js_literal(obj)))
        sizes.append("%s %.0fKB" % (dst, os.path.getsize(os.path.join(out, dst)) / 1024))
        scripts.append('<script src="%s"></script>' % dst)
        os.remove(p)

    patched = patch_html(os.path.join(out, "index.html"), "".join(scripts))
    stamp = datetime.date.today().strftime("%Y%m%d")
    label = a.name or "北美BHS供应商寻源"
    zip_path = os.path.join(site, "build", "%s_离线版_%s.zip" % (label, stamp))
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for base, _, files in os.walk(out):
            for fn in files:
                full = os.path.join(base, fn)
                z.write(full, os.path.relpath(full, out))
    total = sum(os.path.getsize(os.path.join(b, f)) for b, _, fs in os.walk(out) for f in fs)
    print("离线目录:", out)
    print("数据脚本:", " / ".join(sizes) or "无")
    print("已插入数据脚本:", patched)
    print("目录体积: %.2f MB" % (total / 1048576))
    print("压缩包:", zip_path, "%.2f MB" % (os.path.getsize(zip_path) / 1048576))


if __name__ == "__main__":
    main()
