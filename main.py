#!/usr/bin/env python3
"""
ARAM Armenian Books Scraper
Scrapes: https://webaram.com/en/biblio/livre?langues-biblio=armenien
Install:  pip install requests beautifulsoup4 lxml
Run:      python scraper.py
"""

import requests
from bs4 import BeautifulSoup
import csv
import json
import time
import re
import sys
from urllib.parse import urljoin

BASE_URL = "https://webaram.com"
LIST_BASE = "/en/biblio/livre"
LANG_FILTER = "?langues-biblio=armenien"
TOTAL_PAGES = 10
DELAY = 1.5

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ARAMBookScraper/1.0)",
    "Accept-Language": "en-US,en;q=0.9",
}

CSV_FIELDS = [
    "title",
    "year",
    "authors",
    "num_pages",
    "editor_city",
    "pdf_url",
    "book_url",
]


def get_list_page_url(page_num):
    if page_num == 1:
        return f"{BASE_URL}{LIST_BASE}{LANG_FILTER}"
    return f"{BASE_URL}{LIST_BASE}/page/{page_num}{LANG_FILTER}"


def fetch(url, session):
    try:
        resp = session.get(url, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        return BeautifulSoup(resp.text, "html.parser")
    except requests.RequestException as e:
        print(f"  [ERROR] {url}: {e}", file=sys.stderr)
        return None


def parse_book_urls(soup):
    urls = []
    for h3 in soup.select("h3 a[href]"):
        href = h3["href"]
        if "/biblio/livre/" in href and href not in urls:
            urls.append(href)
    return urls


def clean(text):
    return re.sub(r"\s+", " ", text).strip() if text else ""


def parse_book(url, soup):
    record = {f: "" for f in CSV_FIELDS}
    record["book_url"] = url

    # Title
    h1 = soup.find("h1")
    if h1:
        record["title"] = clean(h1.get_text())

    # PDF link only (reader URL is redundant)
    for a in soup.find_all("a", href=True):
        href = a["href"]
        text = clean(a.get_text())
        if "Download PDF" in text or href.endswith(".pdf"):
            record["pdf_url"] = href if href.startswith("http") else urljoin(BASE_URL, href)

    # Metadata table
    table = soup.find("table")
    if table:
        for row in table.find_all("tr"):
            cells = row.find_all(["td", "th"])
            if len(cells) < 2:
                continue
            key = clean(cells[0].get_text()).lower()
            val = clean(cells[1].get_text())
            if key == "year":
                record["year"] = val
            elif key == "number of pages":
                record["num_pages"] = val
            elif key in ("editor's city", "editors city", "city"):
                record["editor_city"] = val

    # Authors — only <a> tags pointing to /auteur-biblio/, skip "View BOOK" links
    authors = []
    for a in soup.find_all("a", href=True):
        if "/auteur-biblio/" in a["href"]:
            name = clean(a.get_text())
            # "View" is the text of a button that sometimes shares the same area — exclude it
            if name and name.lower() != "view" and name not in authors:
                authors.append(name)
    record["authors"] = " | ".join(authors)

    return record


def main():
    session = requests.Session()
    all_urls = []

    print("=== ARAM Armenian Books Scraper ===")
    print("Collecting book URLs...")
    for page in range(1, TOTAL_PAGES + 1):
        url = get_list_page_url(page)
        print(f"  Page {page}/{TOTAL_PAGES}: {url}")
        soup = fetch(url, session)
        if soup:
            urls = parse_book_urls(soup)
            print(f"    → {len(urls)} books")
            all_urls.extend(u for u in urls if u not in all_urls)
        time.sleep(DELAY)

    print(f"\nTotal: {len(all_urls)} books. Scraping detail pages...\n")
    records = []
    for i, book_url in enumerate(all_urls, 1):
        full_url = book_url if book_url.startswith("http") else urljoin(BASE_URL, book_url)
        print(f"  [{i:>3}/{len(all_urls)}] {full_url}")
        soup = fetch(full_url, session)
        if soup:
            records.append(parse_book(full_url, soup))
        time.sleep(DELAY)

    with open("aram_armenian_books.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(records)

    with open("aram_armenian_books.jsonl", "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\nDone! {len(records)} records saved.")
    print("  → aram_armenian_books.csv")
    print("  → aram_armenian_books.jsonl")


if __name__ == "__main__":
    main()