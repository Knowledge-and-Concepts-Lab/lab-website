"""Copy abstracts typed into missing_abstracts.md into abstracts.json (marked "source": "manual", which
fetch_abstracts.py never overwrites), then rebuild the map.
    C:/Users/ttrog/anaconda3/envs/kclab-pubmap/python.exe scripts/pubmap/import_manual_abstracts.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "abstracts.json"
DOC = HERE / "missing_abstracts.md"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cache = json.loads(CACHE.read_text(encoding="utf-8"))
    text = DOC.read_text(encoding="utf-8")
    added = 0
    for block in re.split(r"(?m)^## ", text)[1:]:
        key = block.split("\n", 1)[0].strip()
        m = re.search(r"(?m)^Abstract:[ \t]*\n?(.*)", block, flags=re.S)
        abstract = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
        if not abstract:
            continue
        entry = cache.setdefault(key, {"title": "", "year": "", "kind": ""})
        if entry.get("abstract") != abstract:
            entry.update({"abstract": abstract, "source": "manual"})
            added += 1
            print(f"  {key}")
    CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{added} abstracts imported")
    if added:
        sys.path.insert(0, str(HERE))
        import build_map
        build_map.main()


if __name__ == "__main__":
    main()
