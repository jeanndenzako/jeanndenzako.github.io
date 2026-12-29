"""Build the English (/) and French (/fr/) pages from one source: src/site.html.

Elements with class "en" are kept only on the English page, class "fr" only on
the French page. Run after every edit:  python3 tools/build.py
"""
from pathlib import Path
from bs4 import BeautifulSoup
import json
from html import escape as e

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "src" / "site.html").read_text(encoding="utf-8")
PAPERS = json.loads((ROOT / "tools" / "papers.json").read_text(encoding="utf-8"))


# Order and headings of the themes on the home pages; each paper with a PDF names one in "theme"
THEMES = [
    ("money", "Exchange rates, prices and monetary policy", "Taux de change, prix et politique monétaire"),
    ("jobs", "Jobs, skills and education", "Emploi, compétences et éducation"),
    ("firms", "Firms and structural change", "Entreprises et transformation structurelle"),
    ("fiscal", "Public finance and governance", "Finances publiques et gouvernance"),
]
bad = [p["slug"] for p in PAPERS if p.get("pdf") and p.get("theme") not in [t[0] for t in THEMES]]
assert not bad, f"no valid theme: {bad}"


def themed(lang):
    return "".join(f'<h3 class="sub">{e(fr if lang == "fr" else en)}</h3><ul class="papers">{paper_rows(lang, True, k)}</ul>'
                   for k, en, fr in THEMES)


def paper_rows(lang, done, theme=None):
    """Paper list written straight into the HTML so search engines see it without JavaScript."""
    rows = []
    for p in PAPERS:
        if p.get("listed") is False or bool(p.get("pdf")) != done or (theme and p["theme"] != theme):
            continue
        alt = next((q for q in PAPERS if p.get("alt") and q.get("slug") == p["alt"]), None)
        same = bool(alt and alt["pdf"] == p.get("pdf"))  # one document, one page per language
        # "by_lang": two PDFs, but each home page links to the page in its own language
        q = alt if alt and (same or p.get("by_lang")) and alt["lang"] == lang else p
        title = e(q["title"])
        if done:
            title = f'<a href="/papers/{q["slug"]}/" hreflang="{q["lang"]}">{title}</a>'
            kind = p.get("list_kind", {}).get(lang) or ("Document de travail" if lang == "fr" else "Working paper")
            meta = f'<span class="meta">{kind}, {q["n"]} pages</span>'
            doi = q.get("doi") or p.get("doi")  # the DOI of the language version this page links to
            if doi:
                meta += f' <span class="meta">DOI <a href="https://doi.org/{doi}">{doi}</a> · <a href="https://zenodo.org/records/{doi.rsplit(".", 1)[1]}">Zenodo</a></span>'
            files = [(p["pdf"], "EN" if p.get("alt") and not same else "")]
            if p.get("alt") and not same:
                files.append((next(q for q in PAPERS if q.get("slug") == p["alt"])["pdf"], "FR"))
            lab = "Lire le PDF" if lang == "fr" else "Read the PDF"
            pdf = '<span class="dl">' + ", ".join(
                f'<a href="/papers/{f}" target="_blank" rel="noopener">{lab}{" (" + l + ")" if l else ""}</a>' for f, l in files) + "</span>"
            if p.get("slides"):
                pdf += f' <span class="dl"><a href="/papers/{p["slides"]}" target="_blank" rel="noopener">{"Présentation" if lang == "fr" else "Slides"}</a></span>'
        else:
            meta = pdf = ""
        cls = ' fr-t' if p["tag"] == "FR" else ""
        rows.append(f'<li><span class="tag{cls}">{p["tag"]}</span><div><h3>{title}</h3><p>{e(p[lang])}</p>{meta}{pdf}</div></li>')
    return "".join(rows)


PAGES = {
    "en": dict(out=ROOT / "index.html", URL="https://jeanndenzako.github.io/", HOME="/",
               LOCALE="en_CA",
               TITLE="Jean Ndenzako | Development economist, The Policy Vector",
               DESC="Jean Ndenzako, senior development economist (former World Bank, AfDB and ILO). "
                    "Independent research and consulting on public finance, jobs and growth in Burundi, the EAC and Africa."),
    "fr": dict(out=ROOT / "fr" / "index.html", URL="https://jeanndenzako.github.io/fr/", HOME="/fr/",
               LOCALE="fr_CA",
               TITLE="Jean Ndenzako | Économiste du développement, The Policy Vector",
               DESC="Jean Ndenzako, économiste principal du développement (ancien de la Banque mondiale, de la BAD et de l'OIT). "
                    "Recherche et conseil indépendants sur les finances publiques, l'emploi et la croissance au Burundi, dans la CAE et en Afrique."),
}

for lang, p in PAGES.items():
    other = "fr" if lang == "en" else "en"
    html = SRC.replace("{{LANG}}", lang).replace("{{PAPERS}}", themed(lang)).replace("{{WIP}}", paper_rows(lang, False))
    for k in ("URL", "HOME", "LOCALE", "TITLE", "DESC"):
        html = html.replace("{{" + k + "}}", p[k].replace('"', "&quot;"))
    html = html.replace("{{EN_CUR}}", 'aria-current="page"' if lang == "en" else "")
    html = html.replace("{{FR_CUR}}", 'aria-current="page"' if lang == "fr" else "")
    soup = BeautifulSoup(html, "html.parser")
    for el in soup.select("." + other):
        el.decompose()
    for el in soup.select("." + lang):
        el["class"] = [c for c in el["class"] if c != lang]
        if not el["class"]:
            del el["class"]
    assert "{{" not in str(soup), "unfilled placeholder"
    p["out"].parent.mkdir(exist_ok=True)
    p["out"].write_text(str(soup), encoding="utf-8")
    print("wrote", p["out"].relative_to(ROOT))
