# Knowledge and Concepts Lab website

Source for https://kclabgroup.org, built with [Hugo](https://gohugo.io) (extended, v0.171+). No other dependencies.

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
| Research themes on the home page | `data/themes.yaml` |
| Collaborators and affiliate labs | `data/network.yaml` |
| Software, tutorials, learning links | `data/resources.yaml` |
| Funding | `data/funding.yaml` |
| Social media links (footer) | `data/social.yaml` |
| University logos | Add `static/images/logos/ucl.svg` and `static/images/logos/uw-madison.svg` (PNG also works if you update `data/affiliations.yaml`) |
| Page text | `content/*.md` |
| News posts | `content/news/` (copy an existing post, change the date and text) |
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
- Lab members are bolded automatically using the `bib` names in `data/people.yaml`.

## Deployment

`.github/workflows/deploy.yml` builds and deploys to GitHub Pages on every push to `main`, once Pages is
enabled for the repository with **Source: GitHub Actions**. `static/CNAME` sets the custom domain.
