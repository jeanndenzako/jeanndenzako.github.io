"""Build one web page per policy brief, in English and French, from the BRIEFS list.

Each brief gets an English page under /briefs/<slug>/ and a French page under
/fr/notes/<slug_fr>/, with the summary, key messages, charts, a PDF download
and link-preview tags for LinkedIn and X. Run after editing:
    python3 tools/build_briefs.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jeanndenzako.github.io"
NB = "\u00a0"

BRIEFS = [
    dict(
        no="2026/01", date_en="18 December 2026", date_fr="18" + NB + "décembre 2026", iso="2026-12-18",
        slug="women-in-management", slug_fr="femmes-encadrement",
        pdf_en="/briefs/PV-brief-2026-01-women-in-management.pdf", pages_en=6,
        pdf_fr="/fr/notes/PV-note-2026-01-femmes-encadrement.pdf", pages_fr=7,
        en=dict(
            kicker="Labour markets · Gender · Africa",
            title="Qualified but passed over: women in management, 2000–2025",
            lede="Women now hold almost a third of the world's management jobs, up from a quarter in 2000. "
                 "At the pace of the past 25 years, parity would come around 2097. Quotas have doubled women's "
                 "seats in parliament over the same period, but those gains have not reached the firms.",
            msgs=[
                "Women held 31.3% of management posts worldwide in 2025, against 24.8% in 2000, a gain of 0.26 points a year. "
                "The pace has quickened since 2020 to about 0.67 points, which would still put parity around 2053.",
                "Countries differ widely. Women's share of senior and middle management runs from 66.7% in the Cook Islands "
                "to 5.9% in Afghanistan, with a median of 33.3% across 150 countries. Southern Asia is the only region where "
                "the share of women among managers fell after 2000.",
                "Women's share of parliamentary seats doubled after 2000, from 13.3% to 27.2%, but countries with more women "
                "in parliament do not have more women managers: the correlation across 139 countries is 0.12 and not "
                "significant. Rwanda has 63.8% women in parliament and 30.8% in management.",
                "Employers can move faster with sponsorship tied to promotion, published promotion criteria with results "
                "reported by sex, and leave and childcare that carry no career penalty. Statistical offices need annual "
                "labour force surveys: Burundi's latest figure on women in management dates from 2020.",
            ],
            figs=[("fig1_world_regions_imf.png", "Figure 1. Women's share of all managers, world 2000–2025 and regions 2000 and 2025"),
                  ("fig2_parl_mgmt_imf.png", "Figure 2. Women's share of seats in parliament against their share of senior and middle management, 139 countries"),
                  ("fig3_africa_imf.png", "Figure 3. Women in senior and middle management and in parliament, 40 African countries")],
        ),
        fr=dict(
            kicker="Marché du travail · Genre · Afrique",
            title="Qualifiées mais écartées" + NB + ": les femmes dans l’encadrement, 2000–2025",
            lede="Les femmes occupent aujourd’hui près d’un tiers des postes de direction dans le monde, contre un quart en 2000. "
                 "Au rythme des 25 dernières années, la parité serait atteinte vers 2097. Sur la même période, les quotas ont "
                 "doublé la part des femmes au parlement, mais ces progrès n’ont pas gagné les entreprises.",
            msgs=[
                "Les femmes occupaient 31,3" + NB + "% des postes de direction dans le monde en 2025, contre 24,8" + NB + "% en 2000, "
                "soit un gain de 0,26 point par an. Le rythme s’est accéléré depuis 2020, à environ 0,67 point par an, ce qui "
                "situerait encore la parité vers 2053.",
                "Les écarts entre pays sont considérables. La part des femmes dans l’encadrement supérieur et intermédiaire va de "
                "66,7" + NB + "% aux Îles Cook à 5,9" + NB + "% en Afghanistan, avec une médiane de 33,3" + NB + "% sur 150 pays. "
                "L’Asie du Sud est la seule région où la part des femmes parmi les cadres de direction a reculé depuis 2000.",
                "La part des femmes parmi les sièges parlementaires a doublé depuis 2000, passant de 13,3" + NB + "% à 27,2" + NB + "%, "
                "mais les pays où les femmes sont plus nombreuses au parlement ne comptent pas davantage de femmes cadres" + NB + ": "
                "la corrélation sur 139 pays est de 0,12 et n’est pas significative. Le Rwanda compte 63,8" + NB + "% de femmes au "
                "parlement et 30,8" + NB + "% dans l’encadrement.",
                "Les employeurs peuvent accélérer le mouvement par un parrainage lié à la promotion, des critères de promotion publiés "
                "avec des résultats ventilés par sexe, ainsi que des congés et des services de garde d’enfants qui ne pénalisent pas "
                "la carrière. Les instituts de statistique doivent mener des enquêtes annuelles sur la population active" + NB + ": "
                "au Burundi, le dernier chiffre sur les femmes dans l’encadrement date de 2020.",
            ],
            figs=[("fig1_world_regions_imf_fr.png", "Graphique 1. Part des femmes parmi les cadres de direction, monde 2000–2025 et régions 2000 et 2025"),
                  ("fig2_parl_mgmt_imf_fr.png", "Graphique 2. Part des femmes au parlement et dans l’encadrement supérieur et intermédiaire, 139 pays"),
                  ("fig3_africa_imf_fr.png", "Graphique 3. Femmes dans l’encadrement et au parlement, 40 pays africains")],
        ),
    ),
]

UI = {
    "en": dict(series="Policy brief", no="No.", by="Jean Ndenzako", km="Key messages",
               dl="Download the brief (PDF, {n} pages)", other="Lire en français", charts="Charts from the brief",
               home="/", homelab="Back to Policy Vector", share="Share:",
               cite="Cite as: Ndenzako, J. (2026). {t}. Policy Vector Policy Brief No. {no}. {url}",
               locale="en_CA"),
    "fr": dict(series="Note d’orientation", no="n°", by="Jean Ndenzako", km="Messages clés",
               dl="Télécharger la note (PDF, {n}" + NB + "pages)", other="Read in English", charts="Graphiques de la note",
               home="/fr/", homelab="Retour à Policy Vector", share="Partager" + NB + ":",
               cite="Référence" + NB + ": Ndenzako, J. (2026). {t}. Policy Vector, note d’orientation n°" + NB + "{no}. {url}",
               locale="fr_CA"),
}

CSS = """
:root{color-scheme:light;--ink:#14212e;--mute:#51606f;--blue:#004C97;--org:#E87722;--soft:#eef4fa;--line:#d5dfe9}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--ink);font:17px/1.65 "Public Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
header{background:var(--blue);color:#fff;padding:0 max(5vw,16px)}header .w{display:flex;align-items:center;gap:16px;min-height:60px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;margin-right:auto}.logo .word{font:400 16px Georgia,serif;letter-spacing:.16em}
.logo .rule{width:2px;height:28px;background:var(--org)}header a.l{color:#fff;font-weight:600;font-size:15px;text-decoration:none;border:1px solid rgba(255,255,255,.55);border-radius:8px;padding:6px 12px}
.w{max-width:900px;margin:0 auto}main{padding:clamp(28px,5vw,56px) max(5vw,16px)}
.k{font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--org)}
h1{font-size:clamp(30px,4.6vw,46px);line-height:1.1;color:var(--blue);margin:.2em 0 .4em}
.lede{font:19px/1.6 Georgia,serif;color:#3d4a57}.meta{font-size:15px;color:var(--mute);border-bottom:2px solid var(--blue);padding-bottom:14px;margin-bottom:24px}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0 30px}.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 20px;border-radius:8px;font-weight:700;text-decoration:none}
.btn.o{background:var(--org);color:#fff}.btn.b{border:2px solid var(--blue);color:var(--blue)}
.km{background:var(--soft);border-top:4px solid var(--blue);padding:20px 24px;margin:0 0 34px}.km h2{font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--blue);margin:0 0 10px}
.km ol{margin:0;padding-left:1.3em}.km li{margin:0 0 .7em}.km li::marker{color:var(--org);font-weight:800}
h2.c{font-size:22px;color:var(--blue)}figure{margin:0 0 30px}figure img{width:100%;height:auto;border:1px solid var(--line)}figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.share{display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 26px}.share a{font-size:15px;font-weight:600;color:var(--blue)}
.cite{font-size:14px;color:var(--mute);border-top:1px solid var(--line);padding-top:14px}
footer{padding:22px max(5vw,16px);font-size:14px;color:var(--mute);border-top:1px solid var(--line)}
"""


def page(b, lang):
    t, u = b[lang], UI[lang]
    other = "fr" if lang == "en" else "en"
    path = f"/briefs/{b['slug']}/" if lang == "en" else f"/fr/notes/{b['slug_fr']}/"
    opath = f"/briefs/{b['slug']}/" if other == "en" else f"/fr/notes/{b['slug_fr']}/"
    url = SITE + path
    pdf = b["pdf_" + lang]
    date = b["date_" + lang]
    title_plain = t["title"]
    desc = t["lede"]
    imgdir = path + "img/"
    share_x = "https://x.com/intent/post?text=" + escape(title_plain).replace(" ", "%20") + "&url=" + url
    share_li = "https://www.linkedin.com/sharing/share-offsite/?url=" + url
    figs = "\n".join(f'<figure><img src="{imgdir}{f}" alt="{escape(c)}" loading="lazy"><figcaption>{escape(c)}</figcaption></figure>'
                     for f, c in t["figs"])
    msgs = "\n".join(f"<li>{escape(m)}</li>" for m in t["msgs"])
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title_plain)} | Policy Vector</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{lang}" href="{url}">
<link rel="alternate" hreflang="{other}" href="{SITE + opath}">
<meta name="author" content="Jean Ndenzako">
<meta property="og:type" content="article">
<meta property="og:site_name" content="The Policy Vector">
<meta property="og:title" content="{escape(title_plain)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{u['locale']}">
<meta property="og:image" content="{SITE}{imgdir}og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="article:published_time" content="{b['iso']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@HollyEude">
<meta name="twitter:creator" content="@HollyEude">
<meta name="twitter:title" content="{escape(title_plain)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{SITE}{imgdir}og-card.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' fill='%23004C97'/%3E%3Ctext x='20' y='28' text-anchor='middle' font-family='Georgia,serif' font-weight='700' font-size='21' fill='%23fff'%3EPV%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;700;800&display=swap">
<style>{CSS}</style>
</head>
<body>
<header><div class="w">
 <a class="logo" href="{u['home']}"><span class="word">POLICY VECTOR</span></a>
 <a class="l" href="{opath}" hreflang="{other}">{u['other']}</a>
</div></header>
<main><div class="w">
 <div class="k">{escape(u['series'])} {u['no']}{NB}{b['no']} · {escape(t['kicker'])}</div>
 <h1>{escape(title_plain)}</h1>
 <p class="lede">{escape(t['lede'])}</p>
 <div class="meta">{u['by']} · {date}</div>
 <div class="btns">
  <a class="btn o" href="{pdf}" target="_blank" rel="noopener">{escape(u['dl'].format(n=b['pages_' + lang]))}</a>
  <a class="btn b" href="{opath}" hreflang="{other}">{u['other']}</a>
 </div>
 <section class="km"><h2>{u['km']}</h2><ol>
{msgs}
 </ol></section>
 <h2 class="c">{u['charts']}</h2>
{figs}
 <div class="share">{u['share']} <a href="{share_li}" target="_blank" rel="noopener">LinkedIn</a> · <a href="{share_x}" target="_blank" rel="noopener">X</a></div>
 <p class="cite">{escape(u['cite'].format(t=title_plain, no=b['no'], url=url))}</p>
 <p><a href="{u['home']}">← {u['homelab']}</a></p>
</div></main>
<footer><div class="w">© 2026 Jean Ndenzako · The Policy Vector</div></footer>
</body>
</html>
"""


for b in BRIEFS:
    for lang in ("en", "fr"):
        out = ROOT / ("briefs/" + b["slug"] if lang == "en" else "fr/notes/" + b["slug_fr"]) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(b, lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
