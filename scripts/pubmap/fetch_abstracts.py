"""Collect titles and abstracts for every entry in assets/publications.bib.

Looks each paper up in OpenAlex (by DOI, then by title); with --s2 also Semantic Scholar by title (slow: it is
rate-limited). abstracts_from_pdfs.py can then fill gaps from PDFs. Results are cached in
scripts/pubmap/abstracts.json, so a rerun only looks up entries that are new or still missing an abstract. To supply
an abstract by hand, add it to that file with "source": "manual"; manual entries are never overwritten.

Run with the kclab-pubmap conda environment:
    C:/Users/ttrog/anaconda3/envs/kclab-pubmap/python.exe scripts/pubmap/fetch_abstracts.py
"""
import difflib
import html
import json
import re
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
BIB = ROOT / "assets" / "publications.bib"
CACHE = Path(__file__).resolve().parent / "abstracts.json"
HEADERS = {"User-Agent": "kclab-website-pubmap/1.0"}


def parse_bib(path):
    """Minimal parser for this file's layout: '@type{key,' then one 'field = {value},' per line, then '}'."""
    entries, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*@(\w+)\{([^,]+),", line)
        if m:
            cur = {"entrytype": m.group(1).lower(), "key": m.group(2).strip()}
            entries.append(cur)
            continue
        m = re.match(r"\s*(\w+)\s*=\s*\{(.*)\},?\s*$", line)
        if cur is not None and m:
            cur[m.group(1).lower()] = m.group(2)
    return entries


def clean(text):
    text = html.unescape(text or "")
    text = re.sub(r"<[^>]+>", " ", text)          # JATS/HTML tags
    text = text.replace("{", "").replace("}", "")
    text = re.sub(r"^\s*(abstract|summary)[:.\s]+", "", text, flags=re.I)
    return re.sub(r"\s+", " ", text).strip()


def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", clean(t).lower())


def from_inverted(inv):
    if not inv:
        return ""
    pos = [(i, w) for w, idx in inv.items() for i in idx]
    return " ".join(w for _, w in sorted(pos))


def get(url, params=None, tries=4):
    for k in range(tries):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=30)
        except requests.RequestException:
            time.sleep(2 * (k + 1))
            continue
        if r.status_code == 200:
            return r.json()
        if r.status_code in (429, 500, 502, 503):
            time.sleep(3 * (k + 1))
            continue
        return None
    return None


def title_match(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def openalex_doi(doi):
    w = get(f"https://api.openalex.org/works/doi:{doi}", {"select": "title,abstract_inverted_index,publication_year"})
    return clean(from_inverted(w.get("abstract_inverted_index"))) if w else ""


def openalex_title(title, year):
    q = re.sub(r"[^\w\s-]", " ", clean(title))
    res = get("https://api.openalex.org/works", {"search": q, "per-page": 8,
                                                 "select": "title,abstract_inverted_index,publication_year"})
    best = ""
    for w in (res or {}).get("results", []):
        ab = clean(from_inverted(w.get("abstract_inverted_index")))
        if ab and title_match(title, w.get("title") or "") > 0.9:
            if not year or not w.get("publication_year") or abs(int(year) - w["publication_year"]) <= 2:
                return ab
            best = best or ab
    return best


def s2_title(title):
    time.sleep(1.1)  # unauthenticated rate limit
    res = get("https://api.semanticscholar.org/graph/v1/paper/search",
              {"query": clean(title)[:300], "fields": "title,abstract,year", "limit": 5})
    for p in (res or {}).get("data", []):
        if p.get("abstract") and title_match(title, p.get("title") or "") > 0.9:
            return clean(p["abstract"])
    return ""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    entries = parse_bib(BIB)
    for n, e in enumerate(entries, 1):
        key, title = e["key"], clean(e.get("title", ""))
        old = cache.get(key, {})
        if old.get("source") == "manual" or old.get("abstract"):
            continue
        abstract, source = "", ""
        doi = e.get("doi", "").strip()
        if doi:
            abstract, source = openalex_doi(doi), "openalex-doi"
        if not abstract:
            abstract, source = openalex_title(title, e.get("year")), "openalex-title"
        if not abstract and "--s2" in sys.argv:
            abstract, source = s2_title(title), "semanticscholar"
        cache[key] = {"title": title, "year": e.get("year", ""), "kind": e.get("keywords", ""),
                      "abstract": abstract, "source": source if abstract else ""}
        print(f"{n:3}/{len(entries)} {'OK ' if abstract else '-- '} {source:15} {key}", flush=True)
        time.sleep(0.15)
        if n % 10 == 0:
            CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")
    # drop entries no longer in the bib file
    keys = {e["key"] for e in entries}
    cache = {k: v for k, v in cache.items() if k in keys}
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")
    have = sum(1 for v in cache.values() if v.get("abstract"))
    print(f"\n{have} of {len(cache)} entries have abstracts")
    by_kind = {}
    for v in cache.values():
        k = v.get("kind") or "?"
        by_kind.setdefault(k, [0, 0])
        by_kind[k][0] += bool(v.get("abstract")); by_kind[k][1] += 1
    for k, (a, t) in sorted(by_kind.items()):
        print(f"  {k:12} {a}/{t}")


if __name__ == "__main__":
    sys.exit(main())
