#!/usr/bin/env python3
"""
Migrate every post from grantxstorer.com (WordPress) into this Quarto site.

For each post it:
  * pulls title, date, categories, and HTML through the WordPress REST API
  * removes injected spam links (the site has been hacked: several posts
    contain hidden pharmacy links)
  * downloads images into the post's folder and rewrites their src
  * converts the HTML to Markdown with pandoc
  * writes blog/posts/<slug>/index.qmd with an `aliases:` entry so the old
    URL https://grantxstorer.com/<slug>/ redirects to the new location
    once the domain points at GitHub Pages

Run this BEFORE you cancel the WordPress hosting.

Usage (from the repo root):
    pip install requests beautifulsoup4
    # pandoc must be installed: https://pandoc.org/installing.html
    python scripts/migrate_wordpress.py
"""
import html
import pathlib
import re
import subprocess
import sys
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

SITE = "https://grantxstorer.com"
OUT = pathlib.Path(__file__).resolve().parent.parent / "blog" / "posts"
SPAM = re.compile(r"viagra|cialis|levitra|generika|generique|tadalafil|sildenafil|sildentadal|kamagra|apotheke|apoteker|pharmacie|casino|payday|pharmacy|pills?\b", re.I)
HEADERS = {"User-Agent": "Mozilla/5.0 (blog migration)"}


def get_all(endpoint, fields):
    items, page = [], 1
    while True:
        r = requests.get(f"{SITE}/wp-json/wp/v2/{endpoint}",
                         params={"per_page": 100, "page": page, "_fields": fields},
                         headers=HEADERS, timeout=30)
        if r.status_code == 400:  # past last page
            break
        r.raise_for_status()
        batch = r.json()
        if not batch:
            break
        items += batch
        page += 1
    return items


def clean_spam(soup):
    removed = 0
    for a in soup.find_all("a"):
        if SPAM.search(a.get_text(" ") or "") or SPAM.search(a.get("href", "")):
            a.decompose()
            removed += 1
    # stray spam words left as bare text (e.g. "... Guatemala viagra generika")
    for t in soup.find_all(string=SPAM):
        t.replace_with(SPAM.sub("", t))
        removed += 1
    # hidden blocks are a common injection pattern
    for el in soup.select('[style*="display:none"], [style*="display: none"]'):
        el.decompose()
        removed += 1
    return removed


def fetch_images(soup, folder):
    for i, img in enumerate(soup.find_all("img")):
        src = img.get("src")
        if not src:
            continue
        src = src if src.startswith("http") else SITE + src
        # Jetpack CDN (i0/i1/i2.wp.com/grantxstorer.com/...) -> original file on the site
        m = re.match(r"https?://i\d\.wp\.com/(grantxstorer\.com/[^?]+)", src)
        if m:
            src = "https://" + m.group(1)
        src = src.split("?")[0]
        name = pathlib.Path(urlparse(src).path).name or f"img{i}.jpg"
        try:
            r = requests.get(src, headers=HEADERS, timeout=30)
            r.raise_for_status()
            (folder / name).write_bytes(r.content)
            img["src"] = name
        except Exception as e:  # keep the remote URL if download fails
            print(f"    ! image not saved ({e}): {src}")
        for attr in ("srcset", "sizes", "width", "height", "class"):
            img.attrs.pop(attr, None)


def html_to_md(raw_html):
    res = subprocess.run(["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none"],
                         input=raw_html, capture_output=True, text=True, check=True)
    return res.stdout


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    cats = {c["id"]: html.unescape(c["name"]) for c in get_all("categories", "id,name")}
    posts = get_all("posts", "slug,date,link,title,excerpt,content,categories")
    print(f"Found {len(posts)} posts")
    OUT.mkdir(parents=True, exist_ok=True)
    spam_total = 0

    for p in posts:
        slug = p["slug"]
        folder = OUT / slug
        folder.mkdir(exist_ok=True)
        soup = BeautifulSoup(p["content"]["rendered"], "html.parser")
        n = clean_spam(soup)
        spam_total += n
        fetch_images(soup, folder)
        body = html_to_md(str(soup))

        title = html.unescape(p["title"]["rendered"]).strip()
        categories = [cats[c] for c in p["categories"] if cats.get(c) and cats[c] != "Uncategorized"]
        old_path = urlparse(p["link"]).path  # e.g. /de-la-gente/
        desc = BeautifulSoup(p["excerpt"]["rendered"], "html.parser").get_text(" ").strip()
        desc = SPAM.sub("", desc)[:200]

        front = [
            "---",
            f"title: {yaml_str(title)}",
            f"date: {p['date'][:10]}",
            f"description: {yaml_str(desc)}",
            "categories: [" + ", ".join(yaml_str(c) for c in categories) + "]",
            "aliases:",
            f"  - {yaml_str(old_path)}",
            "---",
            "",
            f"*Originally published on {p['date'][:10]} at grantxstorer.com.*",
            "",
        ]
        (folder / "index.qmd").write_text("\n".join(front) + body, encoding="utf-8")
        print(f"  ✓ {slug}" + (f"  (removed {n} spam items)" if n else ""))

    print(f"\nDone: {len(posts)} posts written to {OUT}")
    print(f"Removed {spam_total} spam links/blocks in total — skim the flagged posts to confirm.")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError:
        sys.exit("pandoc not found — install it from https://pandoc.org/installing.html")
