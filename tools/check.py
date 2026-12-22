#!/usr/bin/env python3
"""Sanity checks for the built site: broken links/assets/anchors, missing alt text, duplicate ids.

    python3 tools/check.py
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

SITE = Path(__file__).resolve().parent.parent      # the website is the repo root
CFG = json.loads((Path(__file__).resolve().parent / "config.json").read_text(encoding="utf-8"))
# the path the live site is served from: "/" on a custom domain, "/HeartLand/" on a GitHub Pages project site
BASE = urlparse(CFG["site_url"]).path.rstrip("/") + "/"


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.imgs_no_alt, self.h1 = [], [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "img" and "alt" not in a:
            self.imgs_no_alt.append(a.get("src"))
        if tag == "h1":
            self.h1 += 1
        for k in ("href", "src"):
            if k in a and a[k]:
                self.links.append((tag, a[k]))
        if tag == "link" and a.get("href"):
            pass


GEN_DIRS = ("about", "book", "capabilities", "careers", "contact", "insights", "people", "sectors")
html_files = list(SITE.glob("*.html"))
for d in GEN_DIRS:
    if (SITE / d).is_dir():
        html_files.extend((SITE / d).rglob("*.html"))
pages = {p.resolve(): P() for p in sorted(html_files)}
for p, parser in pages.items():
    parser.feed(p.read_text(encoding="utf-8"))

problems = 0
for p, parser in pages.items():
    rel = p.relative_to(SITE)
    dup = {i for i in parser.ids if parser.ids.count(i) > 1}
    if dup:
        print(f"{rel}: duplicate ids {sorted(dup)}"); problems += 1
    if parser.imgs_no_alt:
        print(f"{rel}: <img> without alt: {parser.imgs_no_alt}"); problems += 1
    if parser.h1 != 1:
        print(f"{rel}: expected one <h1>, found {parser.h1}"); problems += 1
    for tag, href in parser.links:
        u = urlparse(href)
        if u.scheme in ("http", "https", "mailto", "tel", "data", "javascript") or href.startswith("#") and len(href) == 1:
            continue
        if u.path.startswith("/"):
            # root-absolute links (only the 404 page uses them) must sit under the live site's base path
            if not u.path.startswith(BASE):
                print(f"{rel}: {tag} -> {href} is outside the site base {BASE}"); problems += 1
                continue
            target = (SITE / unquote(u.path)[len(BASE):]).resolve()
        else:
            target = p if (not u.path) else (p.parent / unquote(u.path)).resolve()
        if target.is_dir():
            target = (target / "index.html").resolve()
        if not target.exists():
            print(f"{rel}: broken {tag} -> {href}"); problems += 1
            continue
        if u.fragment and target.suffix == ".html":
            tp = pages.get(target)
            if tp is not None and unquote(u.fragment) not in tp.ids:
                print(f"{rel}: missing anchor -> {href}"); problems += 1

print(f"\nChecked {len(pages)} pages: {'no problems' if not problems else str(problems) + ' problem(s)'}")
sys.exit(1 if problems else 0)
