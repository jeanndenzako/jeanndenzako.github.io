# jeanndenzako.github.io

Personal website of Jean Ndenzako (The Policy Vector), served by GitHub Pages.

- `src/site.html` is the only file to edit. English text goes in elements with `class="en"`, French in `class="fr"`.
- `python3 tools/build.py` (needs `pip install beautifulsoup4`) writes the English page `index.html` and the French page `fr/index.html`. Commit all three.
- Papers: PDFs live in `papers/`; their titles, abstracts and keywords live in `tools/papers.json`. An entry without a `pdf` appears under "In progress". After editing, run `python3 tools/build_papers.py` (writes one indexable page per paper at `/papers/<slug>/`, with Google Scholar citation tags), then `python3 tools/build.py` (writes the paper list straight into the home pages).
- Always finish with `python3 tools/build_sitemap.py`: it finds every paper and brief page and writes `sitemap.xml` with the date each page last changed, which tells Google and Bing what to revisit.
- `<32 characters>.txt` at the root is the IndexNow key, used to tell Bing and other engines about new pages. Do not delete it.
- Logo: `assets/logo-on-blue.svg` (site headers), `logo-on-white.svg` (documents) and `logo-mark.svg` (browser icon), with PNG copies; `tools/make_logo.py` redraws them.
- `assets/og-card.png` is the preview image shown when the site is shared on LinkedIn or X.
- Policy briefs: PDFs and charts live in `briefs/` (English) and `fr/notes/` (French). Each brief is one entry in `BRIEFS` in `tools/build_briefs.py`; run `python3 tools/build_briefs.py` to write its two web pages, and add a card to the `#briefs` section of `src/site.html`. A brief in one language only has just that language in its entry.
- Green working-paper style: give the entry in `tools/papers.json` `"style": "green"`, a `subtitle` and a short `cover_abstract` (about 85 words), then run `python3 tools/make_cover.py <slug>` before `build_papers.py`. It makes the link-preview image and the X and LinkedIn covers in `papers/<slug>/`.
- `"cover": "page"` in a green entry makes its link preview reproduce the paper page (blue band, PDF button, full abstract), saved as `og-page.png`, `cover-x-page.png` and `cover-linkedin-page.png`.
- Optional fields of an entry: `kicker` (left part of the green cover's top line), `kind` (e.g. "Commentaire" instead of "Document de travail"), `list_kind` (`{"en": ..., "fr": ...}`, word shown in the home-page list instead of "Working paper"), `series` (name used in the suggested citation), `replication_note` (label of the ZIP link).
- Replication files: put the ZIP in `papers/` and add `"replication": "<file>.zip"` to the entry in `tools/papers.json`; the paper page then shows a download link.
- `"theme"` (required with a PDF: `money`, `jobs`, `firms` or `fiscal`) sets the home-page group; headings are in `THEMES` in `tools/build.py`.
- `"history"`: optional line under the author with documented draft dates, in the language of the page. `date` is the date of the version; add `"online"` when it was posted later.
- Licence: `"licence": "CC BY 4.0"` in an entry adds a Reuse section to that paper page (and the MIT notice for code when there is a replication ZIP).
- One document with a page in each language: give both entries the same `pdf`, link them with `alt`, set `"listed": false` on the second, and add `doc_lang` (language of the PDF) and `cite_title` (its real title). Each home page then links to the page in its own language.
- `"word": "<file>.docx"` (file in `papers/`) adds a Word download next to the PDF button; `"excel": "<file>.xlsx"` adds an Excel model the same way.
- `"replaces": {"title": ..., "doi": ...}` in an entry names the earlier paper that it supersedes on the paper page. Never keep the earlier paper's DOI as the `doi` of the new one.
- `"slides": "<file>.pdf"` (file in `papers/`) adds a Slides link on the paper page and in the home-page list; `"og_image": "og.png"` uses that file in `papers/<slug>/` (1200x630) as the link preview.
