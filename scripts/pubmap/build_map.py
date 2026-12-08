"""Build the publication map: embed titles + abstracts, link each paper to its nearest neighbours, find topic clusters,
lay out the graph, and write data/pubmap.json for the site.

Run fetch_abstracts.py first, then (with the kclab-pubmap conda environment):
    C:/Users/ttrog/anaconda3/envs/kclab-pubmap/python.exe scripts/pubmap/build_map.py

Topic names: the script labels each cluster with its most distinctive words. To give clusters proper names, list them
in scripts/pubmap/topic_names.json with a few "anchor" papers each (bib keys); a cluster takes the name whose anchors
it mostly contains.
"""
import json
import sys
from datetime import date
from pathlib import Path

import networkx as nx
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from sklearn.manifold import TSNE

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "data" / "pubmap.json"
NAMES = HERE / "topic_names.json"

MODEL = "sentence-transformers/all-mpnet-base-v2"
K = 5               # nearest neighbours per paper
RESOLUTION = 0.85   # higher = more, smaller clusters
SEED = 7
PERPLEXITY = 15    # t-SNE neighbourhood size

EXTRA_STOP = {"model", "models", "study", "studies", "results", "result", "using", "used", "use", "show", "shows",
              "shown", "suggest", "suggests", "findings", "data", "based", "approach", "paper", "present", "evidence",
              "research", "different", "new", "proposed", "demonstrate", "work", "role", "task", "tasks", "ability",
              "effects", "effect", "participants", "experiment", "experiments", "investigated", "examined", "across",
              "including", "provide", "provides", "terms", "may", "also", "however", "two", "one", "three", "within"}


LABELS = ROOT / "data" / "pubmap_labels.yaml"


def write_labels(clusters):
    """Write data/pubmap_labels.yaml, the hand-editable topic names and label positions, unless it exists already.
    Delete it to regenerate it after the clusters change (cluster numbers can shift when papers are added)."""
    if LABELS.exists():
        print(f"kept {LABELS.name} (delete it to regenerate)")
        return False
    out = ["# Topic labels for the publication map (/publications/map/). Edit freely; Hugo reads this file directly.",
           "#   name:  shown in the legend, tooltips and the list of papers by topic",
           "#   lines: the label drawn on the map, one item per line (defaults to name on one line)",
           "#   x, y:  where the label's centre goes, in map coordinates: x 0-1000 left to right, y 0-700 top to",
           "#          bottom (the same coordinates as the dots in pubmap.json). place_labels.py sets them so labels sit",
           "#          beside their cluster without covering dots; rerun it after changing lines. To fix a label by",
           "#          hand, set x and y and add pinned: true under it, and place_labels.py will leave it alone.",
           "# Keys are cluster numbers from build_map.py. Rebuilding the map can renumber clusters: if it does, delete",
           "# this file, rerun build_map.py to regenerate it, and redo the edits.", ""]
    for c in clusters:
        name = c["label"]
        lines = [name]
        if len(name) > 24:  # break long names at the space nearest the middle
            cut = min((i for i, ch in enumerate(name) if ch == " "), key=lambda i: abs(i - len(name) / 2))
            lines = [name[:cut], name[cut + 1:]]
        out += [f"{c['id']}:", f"  name: \"{name}\"", "  lines: [" + ", ".join(f'"{s}"' for s in lines) + "]",
                f"  x: {c['lx']}", f"  y: {c['ly']}", f"  # members: {c['size']} papers; words: {', '.join(c['words'])}", ""]
    LABELS.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {LABELS}")
    return True


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    # Every bib entry is mapped. Abstract: online lookup first, then one taken from a PDF, else the title alone.
    sys.path.insert(0, str(HERE))
    from fetch_abstracts import BIB, clean, parse_bib
    online = json.loads((HERE / "abstracts.json").read_text(encoding="utf-8")) if (HERE / "abstracts.json").exists() else {}
    pdf = json.loads((HERE / "pdf_abstracts.json").read_text(encoding="utf-8")) if (HERE / "pdf_abstracts.json").exists() else {}
    cache = {}
    for e in parse_bib(BIB):
        k = e["key"]
        ab = (online.get(k) or {}).get("abstract") or (pdf.get(k) or {}).get("abstract") or ""
        src = (online.get(k) or {}).get("source") if (online.get(k) or {}).get("abstract") else (pdf.get(k) or {}).get("source", "")
        cache[k] = {"title": clean(e.get("title", "")), "year": e.get("year", ""), "kind": e.get("keywords", ""),
                    "abstract": ab, "source": src or "title only"}
    keys = list(cache)
    texts = [(cache[k]["title"] + ". " + (cache[k].get("abstract") or "")).strip() for k in keys]
    from collections import Counter
    print("text sources:", dict(Counter(v["source"] for v in cache.values())))

    model = SentenceTransformer(MODEL, device="cpu")
    emb = model.encode(texts, batch_size=16, normalize_embeddings=True, show_progress_bar=False)
    sim = emb @ emb.T
    np.fill_diagonal(sim, -1)

    g = nx.Graph()
    g.add_nodes_from(range(len(keys)))
    for i in range(len(keys)):
        for j in np.argsort(-sim[i])[:K]:
            g.add_edge(i, int(j), weight=float(sim[i, j]))

    comms = nx.community.louvain_communities(g, weight="weight", resolution=RESOLUTION, seed=SEED)
    comms = sorted(comms, key=len, reverse=True)
    cluster = {n: c for c, members in enumerate(comms) for n in members}

    # Label clusters by class-based TF-IDF over their pooled text
    docs = [" ".join(texts[n] for n in members) for members in comms]
    vec = CountVectorizer(stop_words=list(ENGLISH_STOP_WORDS | EXTRA_STOP), ngram_range=(1, 2), min_df=2,
                          token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z-]+\b")
    counts = vec.fit_transform(docs).toarray().astype(float)
    tf = counts / counts.sum(axis=1, keepdims=True)
    idf = np.log(1 + counts.sum() / (1 + counts.sum(axis=0)))
    score = tf * idf
    vocab = np.array(vec.get_feature_names_out())
    # topic_names.json: [{"name": ..., "anchors": [bib keys]}]. A cluster takes the name most of whose anchor papers
    # it contains, so names survive renumbering when papers are added.
    named = json.loads(NAMES.read_text(encoding="utf-8")) if NAMES.exists() else []
    names = {}
    for t in named:
        hits = [cluster[keys.index(a)] for a in t["anchors"] if a in keys]
        if hits:
            c = max(set(hits), key=hits.count)
            if hits.count(c) * 2 > len(hits) and str(c) not in names:
                names[str(c)] = t["name"]
    clusters = []
    for c, members in enumerate(comms):
        words = []
        for w in vocab[np.argsort(-score[c])]:
            if not any(w in x or x in w for x in words):
                words.append(w)
            if len(words) == 6:
                break
        clusters.append({"id": c, "size": len(members), "words": words,
                         "label": names.get(str(c)) or ", ".join(words[:3])})

    # Place papers by t-SNE on the embeddings, so distance on the map reflects similarity of meaning; the lines
    # then show each paper's nearest neighbours. Fixed random_state keeps the layout reproducible.
    tsne = TSNE(n_components=2, perplexity=PERPLEXITY, metric="cosine", init="pca", random_state=SEED)
    xy = tsne.fit_transform(emb)
    xy = (xy - xy.min(axis=0)) / (xy.max(axis=0) - xy.min(axis=0))

    nodes = []
    for i, k in enumerate(keys):
        nodes.append({"key": k, "title": cache[k]["title"], "year": cache[k]["year"], "kind": cache[k]["kind"],
                      "cluster": cluster[i], "abstract": bool(cache[k].get("abstract")),
                      "x": round(float(xy[i, 0]) * 1000, 1), "y": round(float(xy[i, 1]) * 700, 1),
                      "neighbours": [keys[int(j)] for j in np.argsort(-sim[i])[:K]]})
    for c in clusters:  # default label spot: just above the cluster's median point, in map coordinates
        pts = [(n["x"], n["y"]) for n in nodes if n["cluster"] == c["id"]]
        c["lx"] = round(float(np.median([p[0] for p in pts])))
        c["ly"] = round(float(np.median([p[1] for p in pts])) - 20)
    new_labels = write_labels(clusters)
    edges = [[keys[a], keys[b]] for a, b in g.edges()]
    OUT.write_text(json.dumps({"generated": str(date.today()), "model": MODEL, "k": K, "clusters": clusters,
                               "nodes": nodes, "edges": edges}, ensure_ascii=False, indent=1), encoding="utf-8")
    if new_labels:  # put the fresh labels beside their clusters rather than on top of them
        import place_labels
        place_labels.main()

    print(f"{len(nodes)} papers, {len(edges)} links, {len(clusters)} clusters -> {OUT}")
    for c in clusters:
        print(f"  [{c['id']}] {c['size']:3}  {', '.join(c['words'])}")
        for n in sorted(comms[c["id"]], key=lambda n: -sum(sim[n, m] for m in comms[c['id']]))[:3]:
            print(f"        - {cache[keys[n]]['title'][:95]}")


if __name__ == "__main__":
    main()
