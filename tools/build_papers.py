"""Build one landing page per working paper, plus the sitemap, from tools/papers.json.

Each paper with a PDF gets /papers/<slug>/index.html carrying its title, abstract,
keywords, a suggested citation and the Google Scholar (Highwire) citation tags
that let Scholar and Google index it under the author's name.
Run after editing papers.json:  python3 tools/build_papers.py
"""
import json
from pathlib import Path
from html import escape as e

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jeanndenzako.github.io"
AUTHOR = "Jean Ndenzako"
PAPERS = json.loads((ROOT / "tools" / "papers.json").read_text(encoding="utf-8"))
BY = {p["slug"]: p for p in PAPERS if p.get("slug")}

T = {
 "en": dict(abs="Abstract", kw="Keywords", jel="JEL classification", cite="Suggested citation", pdf="Download the PDF", rep="Replication package", repd="Code, simulation results and figures", lic="Reuse", lict='The paper and the results are licensed under <a rel="license" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>: you may share and adapt them, including commercially, if you credit the author, link to the licence and indicate any changes.', licc=' The code is under the <a href="https://opensource.org/license/mit">MIT</a> licence: you may use and modify it freely if you keep the copyright notice.',
            wp="Working paper", pages="pages", back="All research", home="/", other="Version française",
            series="The Policy Vector Working Paper", month={"10": "October", "12": "December"}),
 "fr": dict(abs="Résumé", kw="Mots-clés", jel="Classification JEL", cite="Citation suggérée", pdf="Télécharger le PDF", rep="Dossier de réplication", repd="Code, résultats des simulations et figures", lic="Réutilisation", lict="Le document et les résultats sont sous licence <a rel='license' href='https://creativecommons.org/licenses/by/4.0/'>CC BY 4.0</a> : vous pouvez les partager et les adapter, y compris à des fins commerciales, en citant l'auteur, en renvoyant à la licence et en signalant les modifications.", licc=" Le code est sous licence <a href='https://opensource.org/license/mit'>MIT</a> : vous pouvez l'utiliser et le modifier librement en conservant la mention de copyright.",
            wp="Document de travail", pages="pages", back="Tous les travaux", home="/fr/", other="English version",
            series="Document de travail The Policy Vector", month={"10": "octobre", "12": "décembre"}),
}

def human_date(p, t):
    y, m, *d = p["date"].split("-")
    s = f'{t["month"][m]} {y}'
    return f"{int(d[0])} {s}" if d else s

NOTE = {("fr", "en"): ", en anglais", ("en", "fr"): ", in French"}  # page and document in different languages

def page(p):
    L = p["lang"]; t = T[L]
    url = f'{SITE}/papers/{p["slug"]}/'
    pdf = f'{SITE}/papers/{p["pdf"]}'
    year = p["date"][:4]
    kws = [k.strip() for k in p["keywords"].replace(";", ",").split(",") if k.strip()]
    alt = BY.get(p.get("alt", ""))
    head_alt = ""
    if alt:
        head_alt = (f'<link rel="alternate" hreflang="{L}" href="{url}">\n'
                    f'<link rel="alternate" hreflang="{alt["lang"]}" href="{SITE}/papers/{alt["slug"]}/">\n')
    cite_tags = "\n".join(filter(None, [
        f'<meta name="citation_title" content="{e(p.get("cite_title", p["title"]))}">',
        f'<meta name="citation_author" content="Ndenzako, Jean">',
        f'<meta name="citation_publication_date" content="{p["date"].replace("-", "/")}">',
        f'<meta name="citation_online_date" content="{p.get("online", p["date"]).replace("-", "/")}">',
        f'<meta name="citation_technical_report_institution" content="The Policy Vector">',
        f'<meta name="citation_language" content="{p.get("doc_lang", L)}">',
        f'<meta name="citation_pdf_url" content="{pdf}">',
        f'<meta name="citation_doi" content="{p["doi"]}">' if p.get("doi") else "",
        f'<meta name="citation_abstract_html_url" content="{url}">',
        f'<meta name="citation_keywords" content="{e("; ".join(kws))}">' if kws else "",
        f'<meta name="DC.creator" content="Ndenzako, Jean">',
    ]))
    ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": p["title"][:110], "name": p["title"],
          "author": {"@type": "Person", "name": AUTHOR, "url": SITE + "/"}, "datePublished": p["date"],
          "inLanguage": L, **({"license": "https://creativecommons.org/licenses/by/4.0/"} if p.get("licence") == "CC BY 4.0" else {}), "abstract": p["abstract"], "url": url, "keywords": kws,
          **({"identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]}, "sameAs": "https://doi.org/" + p["doi"]} if p.get("doi") else {}),
          "encoding": {"@type": "MediaObject", "contentUrl": pdf, "encodingFormat": "application/pdf"},
          "publisher": {"@type": "Organization", "name": "The Policy Vector", "url": SITE + "/"}}
    desc = p["abstract"][:157].rsplit(" ", 1)[0] + "…"
    # "style": "green" papers have their own link-preview cover (tools/make_cover.py) and green titles
    green = p.get("style") == "green"
    og = f"{SITE}/assets/og-card.png"
    og_extra = css_extra = ""
    og_file = "og-page.png" if p.get("cover") == "page" else "og.png"
    if p.get("og_image"):  # ready-made 1200x630 link preview in papers/<slug>/
        green_og, og_file = True, p["og_image"]
    else:
        green_og = green
    if green_og and (ROOT / "papers" / p["slug"] / og_file).exists():
        og = f"{url}{og_file}"
        og_extra = (f'\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">'
                    f'\n<meta property="og:image:alt" content="{e(p["title"])}: {e(p.get("kind", t["wp"]).lower())}, Jean Ndenzako">'
                    f'\n<meta name="twitter:image" content="{og}">')
    if green:
        css_extra = "\nh1,.k{color:light-dark(#137B72,#5cc4b8)}.btn{background:#137B72}.sub{font-size:19px;color:var(--mute);margin:0 0 14px}"
    sub = f'\n<p class="sub">{e(p["subtitle"])}</p>' if p.get("subtitle") else ""
    rep = ""
    if p.get("replication"):
        kb = round((ROOT / "papers" / p["replication"]).stat().st_size / 1024)
        unit = "ko" if L == "fr" else "KB"
        if kb >= 10240:  # large packages read better in megabytes
            kb, unit = round(kb / 1024), "Mo" if L == "fr" else "MB"
        rep = f'\n<h2>{t["rep"]}</h2>\n<p><a href="/papers/{p["replication"]}" download>{p.get("replication_note", t["repd"])}</a> (ZIP, {kb} {unit})</p>'
    if p.get("licence") == "CC BY 4.0":
        rep += f'\n<h2>{t["lic"]}</h2>\n<p>{t["lict"]}{t["licc"] if p.get("replication") else ""}</p>'
    link = f'<a href="https://doi.org/{p["doi"]}">https://doi.org/{p["doi"]}</a>' if p.get("doi") else (f'{SITE}/papers/{p["alt"]}/' if p.get("cite_title") and alt else url)
    cite = f'Ndenzako, J. ({year}). <em>{e(p.get("cite_title", p["title"]))}</em>. {p.get("series", t["series"])}. {link}'
    other = f'<p class="alt"><a href="/papers/{alt["slug"]}/" hreflang="{alt["lang"]}">{T[L]["other"]}</a></p>' if alt else ""
    doi_line = f'<p class="doi">DOI: <a href="https://doi.org/{p["doi"]}">{p["doi"]}</a> (Zenodo)</p>' if p.get("doi") else ""
    if p.get("replaces"):  # earlier paper that this one supersedes, with its own DOI
        r = p["replaces"]
        lab = "Remplace" if L == "fr" else "Replaces"
        doi_line += f'<p class="doi">{lab}: <em>{e(r["title"])}</em>, DOI <a href="https://doi.org/{r["doi"]}">{r["doi"]}</a></p>'
    jel = f'<p><strong>{t["jel"]}:</strong> {e(p["jel"])}</p>' if p.get("jel") else ""
    kwp = f'<p><strong>{t["kw"]}:</strong> {e(", ".join(kws))}</p>' if kws else ""
    word = ""
    if p.get("word"):  # optional Word version next to the PDF button
        word = f' &nbsp; <a href="/papers/{p["word"]}" download>{"Version Word" if L == "fr" else "Word version"}</a>'
    if p.get("excel"):  # optional Excel model next to the PDF button
        word += f' &nbsp; <a href="/papers/{p["excel"]}" download>{"Modèle Excel" if L == "fr" else "Excel model"}</a>'
    if p.get("slides"):  # optional presentation next to the PDF button
        word += f' &nbsp; <a href="/papers/{p["slides"]}">{"Présentation (PDF)" if L == "fr" else "Slides (PDF)"}</a>'
    hist = f'\n<p class="by">{e(p["history"], quote=False)}</p>' if p.get("history") else ""  # documented draft dates only
    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])} | Jean Ndenzako</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{AUTHOR}">
<link rel="canonical" href="{url}">
{head_alt}{cite_tags}
<meta property="og:type" content="article">
<meta property="og:site_name" content="The Policy Vector">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">{og_extra}
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" type="image/svg+xml" href="/assets/logo-mark.svg">
<link rel="icon" type="image/png" sizes="512x512" href="/assets/logo-mark.png">
<link rel="apple-touch-icon" href="/assets/logo-mark.png">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0b1622);--ink:light-dark(#14212e,#e6edf5);--mute:light-dark(#51606f,#9fb0c2);--blue:light-dark(#004C97,#6aa8ea);--soft:light-dark(#eef4fa,#112235)}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 "Public Sans",system-ui,-apple-system,"Segoe UI",sans-serif}}
header{{background:#004C97;color:#fff;padding:12px max(5vw,16px);display:flex;align-items:center;justify-content:space-between;gap:16px}}header a{{color:#fff;text-decoration:none;font-weight:700}}header img{{display:block}}@media(max-width:460px){{header .n{{display:none}}}}
main{{max-width:820px;margin:0 auto;padding:40px max(5vw,16px) 64px}}
.k{{color:#E87722;font-weight:700;font-size:14px;letter-spacing:.04em;text-transform:uppercase}}
h1{{font-size:clamp(26px,3.6vw,38px);line-height:1.15;color:var(--blue);margin:.3em 0 .4em}}
.by{{color:var(--mute);margin:0 0 24px}}.by a{{color:inherit}}
h2{{font-size:20px;margin:28px 0 8px}}
.btn{{display:inline-block;background:#004C97;color:#fff;padding:12px 22px;border-radius:8px;font-weight:700;text-decoration:none}}
.cite{{background:var(--soft);padding:14px 18px;border-radius:8px;font-size:15px}}
a{{color:var(--blue)}}a:focus-visible{{outline:3px solid #E87722;outline-offset:2px}}{css_extra}
</style>
</head>
<body>
<header><a href="{t["home"]}" aria-label="The Policy Vector"><img src="/assets/logo-on-blue.svg" alt="" width="229" height="40"></a><a class="n" href="{t["home"]}">Jean Ndenzako</a></header>
<main>
<div class="k">{e(p.get("kind", t["wp"]))} · {human_date(p, t)}</div>
<h1>{e(p["title"])}</h1>{sub}
<p class="by"><a href="{t["home"]}" rel="author">Jean Ndenzako</a> · {p["n"]} {t["pages"]}{NOTE.get((L, p.get("doc_lang", L)), "")}</p>{hist}
<p><a class="btn" href="/papers/{p["pdf"]}">{t["pdf"]}</a>{word}</p>
{doi_line}
{other}
<h2>{t["abs"]}</h2>
<p>{e(p["abstract"])}</p>
{kwp}
{jel}{rep}
<h2>{t["cite"]}</h2>
<p class="cite">{cite}</p>
<p><a href="{t["home"]}#research">← {t["back"]}</a></p>
</main>
</body>
</html>
'''

urls = []
for p in PAPERS:
    if not p.get("pdf"):
        continue
    out = ROOT / "papers" / p["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(p), encoding="utf-8")
    urls.append((f'{SITE}/papers/{p["slug"]}/', None))
    print("wrote", out.relative_to(ROOT))

# sitemap: home pages, briefs (EN/FR pairs) and paper pages
pair = lambda a, b: [(a, (a, b)), (b, (a, b))]
entries = pair(SITE + "/", SITE + "/fr/") + pair(SITE + "/briefs/burundian-economy-six-charts-2026/", SITE + "/fr/notes/economie-burundaise-six-graphiques-2026/") + pair(SITE + "/briefs/women-in-management/", SITE + "/fr/notes/femmes-encadrement/") + urls
xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for loc, alts in entries:
    xml.append(f" <url><loc>{loc}</loc>")
    if alts:
        xml.append(f'  <xhtml:link rel="alternate" hreflang="en" href="{alts[0]}"/>')
        xml.append(f'  <xhtml:link rel="alternate" hreflang="fr" href="{alts[1]}"/>')
    xml.append(" </url>")
xml.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
print("wrote sitemap.xml with", len(entries), "URLs")
