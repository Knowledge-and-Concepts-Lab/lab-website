# Knowledge and Concepts Lab website

Source for https://kclabgroup.org, built with [Hugo](https://gohugo.io) (extended, v0.171+). The site itself has no
other dependencies; the publication map has its own Python scripts (see below).

Every push to `main` rebuilds and publishes the live site within a couple of minutes, so preview changes locally
first.

## Preview locally

```powershell
cd C:\Github\lab-website
hugo server
```

Then open http://localhost:1313. The page reloads as you edit.

## Where things live

| To change | Edit |
|---|---|
| Publications | `assets/publications.bib` |
| People, alumni, former members | `data/people.yaml` (photos in `assets/images/people/`) |
| Collaborators, mentors, prior collaborators | `data/network.yaml` (same photo folder) |
| Research themes on the home page | `data/themes.yaml` |
| Software, tutorials, data, learning links | `data/resources.yaml` |
| Funding | `data/funding.yaml` |
| Social media links (footer) | `data/social.yaml` |
| University logos | Add `static/images/logos/ucl.svg` and `static/images/logos/uw-madison.svg` (PNG also works if you update `data/affiliations.yaml`) |
| Page text | `content/*.md` |
| News posts | `content/news/` |
| TensorFlow tutorials | `content/tutorials/tensorflow/` |
| Publication map labels | `data/pubmap_labels.yaml` |
| Contact details | `hugo.toml` (`[params]`) and `content/contact.md` |
| Look and feel | `assets/css/main.css` |

## Adding a publication

Add an entry anywhere in `assets/publications.bib`. Keep **one field per line** with values in `{braces}`;
the site reads the file directly. Easiest: get BibTeX from the DOI
(`https://doi.org/<doi>` with header `Accept: application/x-bibtex`, or Google Scholar's "Cite → BibTeX")
and reformat to one field per line.

```bibtex
@article{Rogers2026understanding,
  author       = {Rogers, Timothy T.},
  title        = {Understanding Understanding: Reconnecting Theories of Human Semantic Knowledge},
  year         = {2026},
  journal      = {Annual Review of Psychology},
  doi          = {10.1146/...},
  keywords     = {article},
}
```

- `keywords`: one of `article`, `proceedings`, `chapter`, `book`, `preprint`, `thesis`, `abstract` (sets the filter).
- Optional: `selected = {true}` (shown on the Research page), `pdf`, `code`, `data` (links).
- Lab members are bolded automatically using the `bib` names in `data/people.yaml` (current, alumni and former).
- New papers appear on the publication map only after it is rebuilt (see below).

## People and photos

`data/people.yaml` has four lists: `groups` (principal investigator and current students, shown as cards),
`alumni`, `cosupervised` and `former`. Alumni and former members are one line each:

```yaml
  - { name: Ivette Colón, photo: ivette-colon.jpg, role: PhD, year: 2026, bib: "Colón, Y.", url: "https://ivettecolon.org/", now: "Postdoctoral fellow, McGill University" }
```

- `bib`: how the person's name appears in formatted publications ("Last, F."), used to bold them.
- `now` / `now_url`: current position, optionally linked.
- `photo`: a file in `assets/images/people/`, named like `firstname-lastname.jpg`. Any size or shape works: photos
  are cropped to squares and shrunk automatically. People without a photo get a circle with their initial.

When someone graduates, move them from `groups` to the top of `alumni` and consider a news post.

## Network page

`data/network.yaml` has three parts:

- `institutions`: current collaborators grouped by institution (`name`, `place`, `url`, then `people`, each with
  `name` and optional `photo`, `unit`, `url`).
- `mentors` and `prior`: flat lists; each person has an `affiliation` instead of an institution group, and an
  optional `note` (shown in brackets).

A person can appear in more than one part (Jay McClelland is both a collaborator and a mentor).

## News posts

Copy an existing file in `content/news/` and change the front matter and text. The file name is only for sorting
(`YYYY-MM-short-title.md`); the `date` in the front matter sets the order on the site.

```markdown
---
title: Congratulations, Dr. Siddharth Suresh
date: 2026-10-01
---

Text of the post…
```

## TensorFlow tutorials

Each tutorial in `content/tutorials/tensorflow/` is a folder holding `index.md` (title, introduction and a list of
downloads), the full notebook shown on the page (`notebook:`), the stripped-down in-class version (`exercise:`) and
any data files. The site renders the notebook itself: code, outputs and figures. "Open in Colab" buttons open the
notebooks straight from this repository (`colab = true` in `hugo.toml`).

The website copies are made from the class originals (Box: `Classes/PDP711/Labs`) by
`scripts/tutorials/prep-notebooks.ps1`, which removes Google Drive mounting, adds data downloads, embeds figures and
clears outputs from the exercise versions. The originals are not changed. After editing a lab, rerun it:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\tutorials\prep-notebooks.ps1
```

## Publication map

`/publications/map/` shows every paper as a dot, linked to the five papers closest in meaning (from titles and
abstracts) and coloured by topic. The page draws `data/pubmap.json`, which is built by the Python scripts in
`scripts/pubmap/` using the `kclab-pubmap` conda environment (Python 3.11, PyTorch, sentence-transformers,
scikit-learn, networkx). The home page shows a small version of the same map.

**Editing labels (no Python needed).** `data/pubmap_labels.yaml` holds each topic's `name` (legend and lists),
`lines` (the label on the map, one item per line) and `x`, `y` position (x 0–1000 left to right, y 0–700 top to
bottom). `pinned: true` keeps a label where you put it. Smaller labels for sub-groups go in the `sublabels` list,
each naming its topic (`cluster`) and the bib keys of the papers it labels. Changes show up as soon as you save.

**After adding papers**, rebuild the map (from the repo folder):

```powershell
$py = "C:\Users\ttrog\anaconda3\envs\kclab-pubmap\python.exe"
& $py -I scripts\pubmap\fetch_abstracts.py      # look up abstracts online for new entries (OpenAlex)
& $py -I scripts\pubmap\build_map.py            # embed, cluster, lay out; writes data/pubmap.json
& $py -I scripts\pubmap\place_labels.py         # position any labels that are not pinned
```

- Abstracts the online lookup cannot find can be typed into `scripts/pubmap/missing_abstracts.md` and imported with
  `import_manual_abstracts.py`; `abstracts_from_pdfs.py` can take them from PDFs instead. Papers without an abstract
  are placed by title alone.
- Adding papers can renumber or reshape the topics. If the labels no longer fit, delete
  `data/pubmap_labels.yaml` and rerun `build_map.py` to regenerate it, then redo any edits. Topic names are carried
  over from `scripts/pubmap/topic_names.json`, which names each topic by a few "anchor" papers.

## Deployment

`.github/workflows/deploy.yml` builds the site and deploys it to GitHub Pages on every push to `main` (it can also be
run by hand from the Actions tab). Progress and errors appear under the repository's **Actions** tab.

- Pages: repository Settings → Pages, Source **GitHub Actions**, custom domain `kclabgroup.org`, Enforce HTTPS on.
  The lab's GitHub organisation is on the free plan, so the repository must stay public for Pages to work.
- `static/CNAME` also sets the custom domain.
- DNS is at Namecheap (Domain List → kclabgroup.org → Manage → Advanced DNS): four A records for `@` pointing to
  `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`, and a CNAME record for `www`
  pointing to `knowledge-and-concepts-lab.github.io`.
