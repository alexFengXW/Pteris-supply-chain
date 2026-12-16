#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""定点抓取：python scripts/fetch_urls.py SL014 https://a/ https://b/ ...
落盘到 .verify/<id>/zz_<n>.txt，用于补充页面。"""
import os, sys, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_crawl import clean_html, OUT, UA
import requests

sid = sys.argv[1]
urls = sys.argv[2:]
d = os.path.join(OUT, sid); os.makedirs(d, exist_ok=True)
s = requests.Session(); s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
for i, u in enumerate(urls, 1):
    try:
        r = s.get(u, timeout=30)
        r.encoding = r.apparent_encoding if r.encoding in (None, "ISO-8859-1") else r.encoding
        title, text = clean_html(r.text)
        fn = os.path.join(d, "zz_%02d.txt" % i)
        open(fn, "w", encoding="utf-8").write("URL: %s\nSTATUS: %s\nTITLE: %s\n---\n%s" % (r.url, r.status_code, title, text))
        print("%-3s %6d  %s" % (r.status_code, len(text), u))
    except Exception as e:
        print("ERR  %s  %s  %s" % (u, type(e).__name__, e))
    time.sleep(1.0)
