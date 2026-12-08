"""Fill in missing abstracts from local PDFs.

For each entry in abstracts.json with no abstract, finds the PDF whose first pages contain that paper's title and
first author's surname, then takes the text after an "Abstract"/"Summary" heading, or failing that the first prose
paragraph after the title. Results go to pdf_abstracts.json, marked "source": "pdf" (or "pdf-opening") with the file used, so they can be
checked. build_map.py uses them only where the online lookup found nothing. Run:
    C:/Users/ttrog/anaconda3/envs/kclab-pubmap/python.exe scripts/pubmap/abstracts_from_pdfs.py "C:/Users/ttrog/Box/Work/Publications"
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
CACHE = HERE / "abstracts.json"
OUT = HERE / "pdf_abstracts.json"
BIB = HERE.parents[1] / "assets" / "publications.bib"
STOP = {"the", "and", "for", "with", "from", "into", "that", "this", "their", "what", "how", "does", "are"}


def norm(t):
    t = unicodedata.normalize("NFKC", t)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", t.lower())).strip()


def file_year(path):
    """Year in a file name such as CogSci2015, CNS04 or Rogers02, if any."""
    m = re.search(r"(19[89]\d|20[0-3]\d)", path.stem) or re.search(r"(?<!\d)(\d{2})(?!\d)", path.stem)
    if not m:
        return None
    y = int(m.group(1))
    return y if y > 100 else (2000 + y if y < 40 else 1900 + y)


def first_pages(path, n=2):
    try:
        r = PdfReader(str(path))
        text = " ".join((p.extract_text() or "") for p in r.pages[:n])
    except Exception:
        return ""
    text = re.sub(r"-\s*\n\s*", "", text)        # rejoin hyphenated line breaks
    return re.sub(r"\s+", " ", text)


def first_authors(bib):
    out, key = {}, None
    for line in bib.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*@\w+\{([^,]+),", line)
        if m:
            key = m.group(1).strip()
        m = re.match(r"\s*author\s*=\s*\{(.*)\},?\s*$", line)
        if key and m:
            out[key] = m.group(1).split(" and ")[0].split(",")[0].strip("{} ").lower()
    return out


def extract(text, title):
    m = re.search(r"\b(abstract|summary)\b[\s:.\-—]*", text, flags=re.I)
    if m:
        body = text[m.end():]
        stop = re.search(r"\b(keywords?|key words|index terms|introduction|1\.\s+introduction|©|copyright)\b", body, re.I)
        body = body[: stop.start()] if stop and stop.start() > 200 else body
        words = body.split()
        if len(words) >= 40:
            return " ".join(words[:300]), "pdf"
    # No abstract heading: take ~200 words of prose following the title
    tail = norm(title).split()[-3:]
    m = re.search(r"\W+".join(re.escape(w) for w in tail), text, flags=re.I) if tail else None
    body = text[m.end():] if m else text
    # skip author and affiliation lines: start at the first sentence-like run of text
    s = re.search(r"([A-Z][a-z]+(?: [a-z,;()\-]+){8,})", body)
    words = body[s.start():].split()[:260] if s else []
    return (" ".join(words), "pdf-opening") if len(words) >= 60 else ("", "")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "C:/Users/ttrog/Box/Work/Publications")
    # Every bib entry is matched, so this can run while fetch_abstracts.py is still going; build_map.py uses a PDF
    # abstract only where the online lookup found none.
    authors = first_authors(BIB)
    titles, years = {}, {}
    key = None
    for line in BIB.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*@\w+\{([^,]+),", line)
        if m:
            key = m.group(1).strip()
        m = re.match(r"\s*title\s*=\s*\{(.*)\},?\s*$", line)
        if key and m:
            titles[key] = m.group(1).replace("{", "").replace("}", "")
        m = re.match(r"\s*year\s*=\s*\{(\d{4})\}", line)
        if key and m:
            years[key] = m.group(1)
    missing = list(titles)
    cache = {k: {"title": t} for k, t in titles.items()}
    print(f"{len(missing)} entries; reading PDFs in {folder}")
    pdfs = {}
    for p in folder.rglob("*.pdf"):
        txt = first_pages(p)
        if txt:
            pdfs[p] = (txt, norm(txt))
    print(f"{len(pdfs)} readable PDFs")
    found, claims = 0, []
    for k in missing:
        title, surname = cache[k]["title"], authors.get(k, "")
        tw = [w for w in norm(title).split() if len(w) > 2 and w not in STOP]
        lead = " ".join(norm(title).split()[:5])
        year = int(years[k]) if years.get(k, "").isdigit() else None
        best, best_score = None, 0.0
        for p, (txt, flat) in pdfs.items():
            # the title's opening words must appear, in order, near the top of the first page
            pos = flat.find(lead)
            if not lead or pos < 0 or pos > 1500:
                continue
            fy = file_year(p)
            if year and fy and abs(fy - year) > 1:
                continue
            score = sum(1 for w in tw if f" {w} " in f" {flat} ") / max(1, len(tw)) - pos / 10000
            if norm(title) in flat:
                score += 0.5          # the whole title is there, not just its opening words
            if surname and surname not in flat:
                score -= 0.5
            if score > best_score:
                best, best_score = p, score
        if best is None or best_score < 0.8:
            continue
        claims.append((best_score, k, best))
    # each PDF goes to the single entry that matches it best
    used = set()
    for best_score, k, best in sorted(claims, key=lambda c: -c[0]):
        if best in used:
            continue
        used.add(best)
        abstract, source = extract(pdfs[best][0], cache[k]["title"])
        if abstract:
            cache[k] = {"abstract": abstract, "source": source, "file": str(best.relative_to(folder))}
            found += 1
            print(f"  {source:12} {k:32} <- {best.relative_to(folder)}")
    found_map = {k: v for k, v in cache.items() if v.get("abstract")}
    OUT.write_text(json.dumps(found_map, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\nMatched {found} of {len(titles)} entries to a PDF -> {OUT.name}")


if __name__ == "__main__":
    main()
