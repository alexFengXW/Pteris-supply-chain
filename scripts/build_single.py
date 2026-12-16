#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把整站打包成**单个** HTML 文件：CSS / JS / 数据 / logo 全部内联。
双击即看，零依赖、断网可用、可直接发微信/邮件。

用法：python scripts/build_single.py
      python scripts/build_single.py --out 北美BHS供应商寻源平台.html
"""
import argparse
import base64
import json
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


def js_literal(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(BASE, "北美BHS供应商寻源平台.html"))
    a = ap.parse_args()

    html = read(os.path.join(BASE, "index.html"))
    css = read(os.path.join(BASE, "styles.css"))
    app = read(os.path.join(BASE, "app.js"))
    intel = json.loads(read(os.path.join(BASE, "intel.json")))
    smap = json.loads(read(os.path.join(BASE, "supplier-map.json")))

    logo = "data:image/png;base64," + b64(os.path.join(BASE, "assets", "cimc-pteris-logo.png"))
    fav_path = os.path.join(BASE, "assets", "favicon.svg")
    fav = "data:image/svg+xml;base64," + b64(fav_path) if os.path.isfile(fav_path) else ""

    html = re.sub(r'<link rel="stylesheet" href="styles\.css">',
                  lambda m: "<style>\n" + css + "\n</style>", html, count=1)
    if fav:
        html = html.replace('href="assets/favicon.svg"', 'href="%s"' % fav)
    html = html.replace('src="assets/cimc-pteris-logo.png"', 'src="%s"' % logo)
    html = html.replace('href="index.html"', 'href="#suppliers"')
    html = html.replace('<a class="header-link" href="intel.json" download>下载数据</a>',
                        '<a class="header-link" href="#" id="dl-json">下载数据</a>')

    inline = ("<script>window.__INTEL__=%s;</script>\n"
              "<script>window.__SUPPLIERMAP__=%s;</script>\n"
              "<script>\n%s\n</script>\n"
              % (js_literal(intel), js_literal(smap), app))
    html = re.sub(r'<script src="app\.js" defer></script>', lambda m: inline, html, count=1)

    skeleton = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.S)
    skeleton = re.sub(r"<style\b[^>]*>.*?</style>", "", skeleton, flags=re.S)
    left = re.findall(r'(?:src|href)="(?!data:|#|https?:)([^"]+)"', skeleton)
    if left:
        raise SystemExit("仍有外部引用未内联：%s" % sorted(set(left)))

    with open(a.out, "w", encoding="utf-8") as f:
        f.write(html)
    print("单文件已生成：%s（%.0f KB）" % (a.out, os.path.getsize(a.out) / 1024))
    print("  内联 CSS %.0fKB / JS %.0fKB / intel %.0fKB / map %.0fKB / logo %.0fKB"
          % (len(css) / 1024, len(app) / 1024, len(js_literal(intel)) / 1024,
             len(js_literal(smap)) / 1024, len(logo) / 1024))
    print("  记录 %d 家 / 来源 %d 条 / 点位 %d 个"
          % (len(intel["supplier_links"]), len(intel["sources"]), len(smap.get("points", []))))


if __name__ == "__main__":
    main()
