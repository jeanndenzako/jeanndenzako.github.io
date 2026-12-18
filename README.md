# jeanndenzako.github.io

Personal website of Jean Ndenzako (The Policy Vector), served by GitHub Pages.

- `src/site.html` is the only file to edit. English text goes in elements with `class="en"`, French in `class="fr"`.
- `python3 tools/build.py` (needs `pip install beautifulsoup4`) writes the English page `index.html` and the French page `fr/index.html`. Commit all three.
- Papers live in `papers/` and are listed in the `const P=[...]` array near the end of `src/site.html`. A paper without a `u:` link appears under "In progress".
- `assets/og-card.png` is the preview image shown when the site is shared on LinkedIn or X.
