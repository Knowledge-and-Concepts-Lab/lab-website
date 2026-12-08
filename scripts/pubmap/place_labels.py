"""Place the topic labels of the publication map so they sit beside their cluster without covering any dots.

Reads data/pubmap.json (dot positions) and data/pubmap_labels.yaml (each topic's label lines), tries positions on
rings around each cluster's median point, and keeps the nearest one that overlaps no dot, no other label and stays
inside the map. Only the x: and y: lines of pubmap_labels.yaml are rewritten, so hand-edited names and line breaks
are kept: rerun this after changing a label's wording. build_map.py runs it when it creates the labels file.
    C:/Users/ttrog/anaconda3/envs/kclab-pubmap/python.exe -I scripts/pubmap/place_labels.py
To fix one label by hand instead, set its x and y and add "pinned: true" under it; this script then leaves it alone.
Sub-labels (the "sublabels" list in pubmap_labels.yaml) are placed the same way, next to the papers they list.
"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "data" / "pubmap.json"
LABELS = ROOT / "data" / "pubmap_labels.yaml"

# Must match layouts/_shortcodes/pubmap.html and the .pubmap-labels CSS: SVG viewBox 1000 x 700 with 40 units of
# padding; labels are 15-unit semibold text with 1.15em line spacing.
W, H, PAD = 1000.0, 700.0, 40.0
CHAR_W, LINE_H, DOT_R, GAP = 8.4, 17.25, 7.0, 4.0
SUB_SCALE = 0.8   # sub-labels are 12-unit text (.pubmap-labels text.sub)


def to_view(x, y):
    return PAD + x * (W - 2 * PAD) / W, PAD + y * (H - 2 * PAD) / H


def to_data(vx, vy):
    return (vx - PAD) * W / (W - 2 * PAD), (vy - PAD) * H / (H - 2 * PAD)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    m = json.loads(MAP.read_text(encoding="utf-8"))
    text = LABELS.read_text(encoding="utf-8")
    labels = yaml.safe_load(text) or {}
    pts = np.array([to_view(n["x"], n["y"]) for n in m["nodes"]])
    clus = np.array([n["cluster"] for n in m["nodes"]])
    placed = []          # boxes (x0, y0, x1, y1) of labels already placed
    result = {}

    def box(cx, cy, w, h):
        return cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2

    def clear(b):
        x0, y0, x1, y1 = b
        if x0 < 4 or y0 < 4 or x1 > W - 4 or y1 > H - 4:
            return False
        nx = np.clip(pts[:, 0], x0, x1)
        ny = np.clip(pts[:, 1], y0, y1)  # nearest point of the box to each dot
        if np.any(np.hypot(pts[:, 0] - nx, pts[:, 1] - ny) < DOT_R + GAP):
            return False
        return all(x1 + GAP < a0 or x0 - GAP > a1 or y1 + GAP < b0 or y0 - GAP > b1 for a0, b0, a1, b1 in placed)

    # Items to place: topic labels (key ("c", id)) and the smaller sub-labels (key ("s", index)), each with the
    # dots it labels. Pinned items go first so the others avoid them, then sub-labels, which must hug a few dots,
    # then topic labels, largest topic first.
    keys = [n["key"] for n in m["nodes"]]
    items = []
    for c in m["clusters"]:
        lab = labels.get(c["id"]) or {}
        lines = lab.get("lines") or [lab.get("name") or c["label"]]
        items.append({"key": ("c", c["id"]), "lab": lab, "lines": lines, "scale": 1.0, "own": clus == c["id"],
                      "rank": (0 if lab.get("pinned") else 2, -c["size"])})
    for i, lab in enumerate(labels.get("sublabels") or []):
        own = np.isin(keys, lab.get("papers") or [])
        if not own.any():
            print(f"  sub-label {i}: none of its papers are on the map; skipped")
            continue
        items.append({"key": ("s", i), "lab": lab, "lines": lab.get("lines") or ["?"], "scale": SUB_SCALE,
                      "own": own, "rank": (0 if lab.get("pinned") else 1, 0)})

    for it in sorted(items, key=lambda it: it["rank"]):
        lab, lines, sc = it["lab"], it["lines"], it["scale"]
        w, h = max(len(s) for s in lines) * CHAR_W * sc, len(lines) * LINE_H * sc
        if lab.get("pinned"):
            placed.append(box(*to_view(lab["x"], lab["y"]), w, h))
            continue
        own, other = pts[it["own"]], pts[~it["own"]]
        mx, my = np.median(own[:, 0]), np.median(own[:, 1])
        best = None
        for r in np.arange(0, 400, 4 if sc < 1 else 6):
            steps = max(1, int(2 * math.pi * r / 10))
            for k in range(steps):
                a = 2 * math.pi * k / steps
                cx, cy = mx + r * math.cos(a), my + r * math.sin(a)
                b = box(cx, cy, w, h)
                if not clear(b):
                    continue
                # prefer spots close to the labelled dots and further from other dots
                d_own = np.min(np.hypot(own[:, 0] - cx, own[:, 1] - cy))
                d_other = np.min(np.hypot(other[:, 0] - cx, other[:, 1] - cy)) if len(other) else 999
                cost = r + 1.5 * d_own - 0.5 * min(d_other, 60)
                if best is None or cost < best[0]:
                    best = (cost, cx, cy, b)
            if best and r > best[0] + 40:   # cost only grows with r from here
                break
        if best is None:
            print(f"  {it['key']} no clear spot; left where it was")
            continue
        placed.append(best[3])
        x, y = to_data(best[1], best[2])
        result[it["key"]] = (round(x), round(y))
        print(f"  {it['key'][0]}{it['key'][1]} {' / '.join(lines):45} -> x {round(x)}, y {round(y)}")

    # rewrite only the x:/y: lines of each entry
    out, cur, sub = [], None, None
    for line in text.splitlines():
        mk = re.match(r"^(\d+):\s*$", line)
        if mk:
            cur = ("c", int(mk.group(1)))
        elif re.match(r"^sublabels:", line):
            cur, sub = None, -1
        elif sub is not None and re.match(r"^\s*- ", line):
            sub += 1
            cur = ("s", sub)
        mx_ = re.match(r"^(\s+)([xy]):\s*\S+", line)
        if mx_ and cur in result:
            line = f"{mx_.group(1)}{mx_.group(2)}: {result[cur][0] if mx_.group(2) == 'x' else result[cur][1]}"
        out.append(line)
    LABELS.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"updated {LABELS}")


if __name__ == "__main__":
    main()
