#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""证据采集：按供应商抓取同域关键页面，落盘原文 + 证据台账。

用法：python scripts/verify_crawl.py --ids SL002,SL003 --max-pages 8
输出：.verify/<id>/<n>.txt + .verify/ledger.json（不进入交付物，仅审计用）
"""
import argparse
import hashlib
import json
import os
import re
import time
from urllib.parse import urljoin, urlparse

import requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, ".verify")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/122.0 Safari/537.36")
KEY = re.compile(r"(about|capab|equip|service|quality|certif|industr|market|project|"
                 r"client|customer|contact|facilit|process|install|company|portfolio|case)", re.I)

BLOCK_MARK = ("Just a moment", "Enable JavaScript and cookies", "cf-browser-verification",
              "Checking your browser", "Attention Required", "Access denied",
              "请稍候", "请开启JavaScript")


def clean_html(html):
    html = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", html)
    title = re.search(r"(?is)<title[^>]*>(.*?)</title>", html)
    body = re.sub(r"(?is)<br\s*/?>|</p>|</div>|</li>|</tr>|</h[1-6]>", "\n", html)
    text = re.sub(r"(?s)<[^>]+>", " ", body)
    import html as h
    text = h.unescape(text)
    text = re.sub(r"[ \t\xa0]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    return (h.unescape(title.group(1)).strip() if title else ""), text.strip()


def links(html, base):
    out = []
    for m in re.finditer(r'(?is)<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', html):
        href, txt = m.group(1), re.sub(r"(?s)<[^>]+>", "", m.group(2))
        try:
            u = urljoin(base, href.strip())
        except Exception:
            continue
        if urlparse(u).netloc != urlparse(base).netloc:
            continue
        if re.search(r"\.(pdf|jpg|png|zip|mp4|gif|svg|webp)$", u, re.I):
            if not u.lower().endswith(".pdf"):
                continue
        out.append((u, txt.strip()))
    return out


def fetch(s, url):
    r = s.get(url, timeout=30, allow_redirects=True)
    return r


def crawl(sid, seeds, max_pages, sess):
    d = os.path.join(OUT, sid)
    os.makedirs(d, exist_ok=True)
    seen, queue, rows = set(), [(u, "") for u in seeds], []
    n = 0
    while queue and n < max_pages:
        url, _ = queue.pop(0)
        key = url.rstrip("/").lower()
        if key in seen:
            continue
        seen.add(key)
        try:
            r = fetch(sess, url)
            ct = r.headers.get("content-type", "")
            if "html" not in ct and "text" not in ct:
                rows.append({"url": url, "status": r.status_code, "bytes": len(r.content),
                             "chars": 0, "note": "non-html:%s" % ct[:40]})
                continue
            r.encoding = r.apparent_encoding if r.encoding in (None, "ISO-8859-1") else r.encoding
            html = r.text
            title, text = clean_html(html)
            blocked = r.status_code in (403, 429) or any(m in html for m in BLOCK_MARK)
            n += 1
            fn = "%02d.txt" % n
            with open(os.path.join(d, fn), "w", encoding="utf-8") as f:
                f.write("URL: %s\nSTATUS: %s\nTITLE: %s\n---\n%s" % (r.url, r.status_code, title, text))
            rows.append({"url": r.url, "status": r.status_code, "bytes": len(r.content),
                         "chars": len(text), "file": "%s/%s" % (sid, fn),
                         "title": title, "blocked": bool(blocked),
                         "sha1": hashlib.sha1(html.encode("utf-8", "ignore")).hexdigest()[:12]})
            if blocked:
                continue
            if len(queue) < max_pages:
                cands = [(u, t) for u, t in links(html, r.url)
                         if u.rstrip("/").lower() not in seen and KEY.search(u + " " + t)]
                cands.sort(key=lambda x: -len(KEY.findall(x[0] + x[1])))
                for u, t in cands[:4]:
                    if all(u != q[0] for q in queue):
                        queue.append((u, t))
            time.sleep(1.2)
        except Exception as e:
            rows.append({"url": url, "status": 0, "bytes": 0, "chars": 0, "error": "%s" % e})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True)
    ap.add_argument("--max-pages", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    fab = json.load(open(os.path.join(BASE, "data", "fabricators.json")))
    ins = json.load(open(os.path.join(BASE, "data", "installers.json")))
    recs = {r["id"]: r for r in fab["supplier_links"] + ins["supplier_links"]}
    srcs = {r["id"]: r for r in fab["sources"] + ins["sources"]}
    led_path = os.path.join(OUT, "ledger.json")
    ledger = json.load(open(led_path)) if os.path.isfile(led_path) else {}
    sess = requests.Session()
    sess.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    for sid in [x.strip() for x in a.ids.split(",") if x.strip()]:
        rec = recs[sid]
        seeds = [srcs[i]["url"] for i in rec.get("source_ids", []) if i in srcs]
        if rec.get("source_url") and rec["source_url"] not in seeds:
            seeds.append(rec["source_url"])
        print("\n#### %s %s" % (sid, rec["name"]))
        rows = crawl(sid, seeds, a.max_pages, sess)
        ledger[sid] = rows
        for r in rows:
            print("  %-3s %-6s %5s %6s  %s" % (r.get("status"), "BLOCK" if r.get("blocked") else "",
                                               r.get("bytes", 0), r.get("chars", 0), r["url"][:110]))
    json.dump(ledger, open(led_path, "w"), ensure_ascii=False, indent=1)
    print("\n台账：%s（%d 个供应商）" % (led_path, len(ledger)))


if __name__ == "__main__":
    main()
