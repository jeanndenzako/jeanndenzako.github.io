"""Build the English (/) and French (/fr/) pages from one source: src/site.html.

Elements with class "en" are kept only on the English page, class "fr" only on
the French page. Run after every edit:  python3 tools/build.py
"""
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "src" / "site.html").read_text(encoding="utf-8")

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
    html = SRC.replace("{{LANG}}", lang)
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
