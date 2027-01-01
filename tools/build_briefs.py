"""Build one web page per policy brief, in English and French, from the BRIEFS list.

Each brief gets an English page under /briefs/<slug>/ and a French page under
/fr/notes/<slug_fr>/, with the summary, key messages, charts, a PDF download
and link-preview tags for LinkedIn and X. A brief published in one language only
has just that language's entry, slug and PDF. Run after editing:
    python3 tools/build_briefs.py
"""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jeanndenzako.github.io"
NB = "\u00a0"

BRIEFS = [
    dict(
        no="2027/01", date_en="1 January 2027", date_fr="1er" + NB + "janvier 2027", iso="2027-01-01",
        slug="burundi-domestic-debt-2027", slug_fr="dette-interieure-burundi-2027",
        pdf_en="/briefs/PV-brief-2027-01-burundi-domestic-debt.pdf", pages_en=4,
        pdf_fr="/fr/notes/PV-note-2027-01-dette-interieure-burundi.pdf", pages_fr=4,
        en=dict(
            kicker='Public debt · Burundi · East Africa',
            title='Burundi: a mostly domestic debt, and what that changes',
            lede='Three quarters of Burundi’s public debt is owed to creditors inside the country. That limits currency risk, but shifts the adjustment to inflation, the banks and credit. And inflation, which brought the ratio down in 2025, will not do the same work again.',
            msgs=[
                'At end-2025, domestic debt was 74% of public debt, or 30.9% of GDP. Loans from the central bank (BRB) make up about 45% of it.',
                'The debt ratio fell by 11.7 points of GDP in 2025, 8.7 of them due to negative real interest rates. Without that effect, it would barely fall in 2026.',
                'The state must find 9.9% of GDP in 2026 and 11.6% in 2028. Without the BRB, this rests mainly on the banks, where claims on the state are already 28% of assets.',
                'Priorities: no return to BRB advances, longer maturities, stress tests for state-owned banks, and higher revenue.',
            ],
            figs=[("fig1.png", 'Figure 1. Burundi’s public debt by creditor, end-2025'),
                  ("fig2.png", 'Figure 2. What moves public debt, 2023–2031'),
                  ("fig3.png", 'Figure 3. Real interest rate on domestic debt, 2023–2031'),
                  ("fig4.png", 'Figure 4. Gross financing needs of the state, 2023–2031'),
                  ("fig5.png", 'Figure 5. Contingent liabilities and public debt, 2025–2036')],
        ),
        fr=dict(
            kicker='Dette publique · Burundi · Afrique de l’Est',
            title='Burundi\xa0: une dette surtout intérieure, et ce que cela change',
            lede='Les trois quarts de la dette publique du Burundi sont dus à des créanciers du pays. Le risque de change s’en trouve réduit, mais l’ajustement passe par l’inflation, les banques et le crédit. Or l’inflation, qui a fait baisser le ratio en 2025, ne jouera plus le même rôle.',
            msgs=[
                'Fin 2025, la dette intérieure représentait 74\xa0% de la dette publique, soit 30,9\xa0% du PIB. Les prêts de la banque centrale (BRB) en forment environ 45\xa0%.',
                'Le ratio de dette a perdu 11,7 points de PIB en 2025, dont 8,7 dus aux taux réels négatifs. Sans cet effet, il ne baisserait presque pas en 2026.',
                'L’État devra trouver 9,9\xa0% du PIB en 2026 et 11,6\xa0% en 2028. Sans la BRB, ce financement repose surtout sur les banques, dont 28\xa0% des actifs sont déjà des créances sur l’État.',
                'Priorités\xa0: ne pas reprendre les avances de la BRB, allonger les échéances, tester la résistance des banques publiques et augmenter les recettes.',
            ],
            figs=[("fig1.png", 'Graphique 1. Dette publique du Burundi par créancier, fin 2025'),
                  ("fig2.png", 'Graphique 2. Ce qui fait varier la dette publique, 2023-2031'),
                  ("fig3.png", 'Graphique 3. Taux d’intérêt réel de la dette intérieure, 2023-2031'),
                  ("fig4.png", 'Graphique 4. Besoin brut de financement de l’État, 2023-2031'),
                  ("fig5.png", 'Graphique 5. Passifs éventuels et dette publique, 2025-2036')],
        ),
    ),
    dict(
        no="2026/03", date_en="31 December 2026", date_fr="31" + NB + "décembre 2026", iso="2026-12-31",
        slug="how-to-measure-external-debt", slug_fr="mesurer-dette-exterieure",
        pdf_en="/briefs/PV-brief-2026-03-external-debt.pdf", pages_en=7,
        pdf_fr="/fr/notes/PV-note-2026-03-dette-exterieure.pdf", pages_fr=7,
        en=dict(
            kicker='Debt · Developing countries · Burundi',
            title='How to measure external debt',
            lede='There is no single figure for how indebted a country is to the rest of the world. This note sets out the main ratios, applies them to twelve countries with severe, moderate and low indebtedness, and shows how the ranking changes with the yardstick.',
            msgs=[
                'The yardstick decides the ranking. Mozambique has the highest debt relative to income (366% of GNI) but comes 44th for the present value of its public debt relative to exports.',
                'On the World Bank’s former cut-offs, 6 of the 112 countries with data are severely indebted in 2025, 20 moderately and 86 less so. Exports account for five of the six severe cases.',
                'Low payments can hide a debt problem. Sudan owes 829% of its exports and paid creditors 3.6% of them.',
                'Burundi is in the “less indebted” group, yet the IMF and the World Bank rate its risk of external debt distress as high. The ratios are a starting point for judging risk.',
            ],
            figs=[('fig1.png', 'Figure 1. The eight highest on four yardsticks, 2025'),
                  ('table1.png', 'Table 1. How external debt is measured'),
                  ('fig2.png', 'Figure 2. What external debt contains, 2025'),
                  ('fig3.png', 'Figure 3. Face value and present value, 2025'),
                  ('fig4.png', 'Figure 4. Two solvency ratios, 2025'),
                  ('fig5.png', 'Figure 5. Debt service actually paid, 2025'),
                  ('table2.png', 'Table 2. External debt scorecard, 2025'),
                  ('fig6.png', 'Figure 6. External debt since 2000'),
                  ('fig7.png', 'Figure 7. Debt and development, 2025')],
        ),
        fr=dict(
            kicker='Dette · Pays en développement · Burundi',
            title='Comment mesurer la dette extérieure',
            lede='Aucun chiffre ne dit à lui seul combien un pays doit au reste du monde. Cette note présente les principaux ratios, les applique à douze pays gravement, modérément ou peu endettés, et montre que le classement change avec la mesure choisie.',
            msgs=[
                'La mesure fait le classement. Le Mozambique a la dette la plus lourde par rapport au revenu (366\xa0% du RNB), mais il n’est que 44e pour la valeur actualisée de sa dette publique rapportée aux exportations.',
                'Selon les anciens seuils de la Banque mondiale, 6 des 112 pays disposant de données sont gravement endettés en 2025, 20 le sont modérément et 86 le sont peu. Cinq des six cas graves tiennent aux exportations.',
                'De faibles paiements peuvent cacher un problème de dette. Le Soudan doit 829\xa0% de ses exportations et n’en a versé que 3,6\xa0% à ses créanciers.',
                'Le Burundi figure parmi les pays «\xa0peu endettés\xa0», mais le FMI et la Banque mondiale jugent élevé son risque de surendettement extérieur. Les ratios ne sont qu’un point de départ.',
            ],
            figs=[('fig1.png', 'Graphique 1. Quatre mesures, quatre classements, 2025'),
                  ('table1.png', 'Tableau 1. Comment se mesure la dette extérieure'),
                  ('fig2.png', 'Graphique 2. Ce que contient la dette extérieure, 2025'),
                  ('fig3.png', 'Graphique 3. Valeurs nominale et actualisée, 2025'),
                  ('fig4.png', 'Graphique 4. Deux ratios de solvabilité, 2025'),
                  ('fig5.png', 'Graphique 5. Le service de la dette payé, 2025'),
                  ('table2.png', 'Tableau 2. La dette extérieure de douze pays, 2025'),
                  ('fig6.png', 'Graphique 6. La dette extérieure depuis 2000'),
                  ('fig7.png', 'Graphique 7. Dette et développement, 2025')],
        ),
    ),
    dict(
        no="2026/02", date_en="27 December 2026", date_fr="27" + NB + "décembre 2026", iso="2026-12-27",
        slug="burundian-economy-six-charts-2026", slug_fr="economie-burundaise-six-graphiques-2026",
        pdf_en="/briefs/PV-brief-2026-02-burundian-economy-six-charts.pdf", pages_en=4,
        pdf_fr="/fr/notes/PV-note-2026-02-economie-burundaise-six-graphiques.pdf", pages_fr=4,
        en=dict(
            kicker='Macroeconomics · Burundi · East Africa',
            title='The Burundian economy in six charts, 2026',
            lede='Burundi recovered some stability in 2026: inflation came down, the external deficit narrowed and the debt ratio fell. But inflation picked up again late in the year, gold receipts dropped, and income per person is still lower than in 1990.',
            msgs=[
                'Inflation fell from 45.5% in April 2025 to 7.7% in September 2026, then rose to 14.6% in November. Food inflation went from 1.7% to 13.0% in two months.',
                'Gold carried the external recovery of 2025. From January to April 2026 it earned only $8 million, against $43 million a year earlier, and reserves covered just 1.5 months of imports.',
                'The IMF debt ratio fell from 68.5% to 42% of GDP between 2022 and 2025. Inflation explains the fall, not repayment, and the World Bank figure is 67%.',
                'GDP per person is still 27% below its 1990 level. In Rwanda, it has tripled.',
            ],
            figs=[("fig1.png", 'Figure 1. Inflation in Burundi, 2022–2026'),
                  ("fig2.png", 'Figure 2. Burundian francs per US dollar, official and parallel rates, 2021–2026'),
                  ("fig3.png", 'Figure 3. Burundi’s goods exports, 2021–2026'),
                  ("fig4.png", 'Figure 4. Burundi’s current account deficit and official reserves, 2015–2027'),
                  ("fig5.png", 'Figure 5. Public debt in Burundi, 2015–2027'),
                  ("fig6.png", 'Figure 6. GDP per person in six EAC countries, 1990–2025')],
        ),
        fr=dict(
            kicker='Macroéconomie · Burundi · Afrique de l’Est',
            title='L’économie burundaise en six graphiques, 2026',
            lede='En 2026, le Burundi a retrouvé un peu de stabilité\xa0: l’inflation a reflué, le déficit extérieur s’est réduit et le ratio de dette a baissé. Mais l’inflation est repartie en fin d’année, les recettes de l’or ont chuté et le revenu par habitant reste inférieur à celui de 1990.',
            msgs=[
                'L’inflation est tombée de 45,5\xa0% en avril 2025 à 7,7\xa0% en septembre 2026, avant de remonter à 14,6\xa0% en novembre. L’alimentation est passée de 1,7\xa0% à 13,0\xa0% en deux mois.',
                'L’or a porté le rebond extérieur de 2025. De janvier à avril 2026, il n’a rapporté que 8\xa0millions de dollars, contre 43\xa0millions un an plus tôt, et les réserves ne couvraient que 1,5\xa0mois d’importations.',
                'Le ratio de dette du FMI a reculé de 68,5\xa0% à 42\xa0% du PIB entre 2022 et 2025. L’inflation explique cette baisse, pas le remboursement, et la Banque mondiale retient 67\xa0%.',
                'Le PIB par habitant reste 27\xa0% sous son niveau de 1990. Au Rwanda, il a triplé.',
            ],
            figs=[("fig1.png", 'Graphique 1. L’inflation au Burundi, 2022-2026'),
                  ("fig2.png", 'Graphique 2. Francs burundais pour un dollar, taux officiel et parallèle, 2021-2026'),
                  ("fig3.png", 'Graphique 3. Exportations de biens du Burundi, 2021-2026'),
                  ("fig4.png", 'Graphique 4. Déficit du compte courant et réserves officielles du Burundi, 2015-2027'),
                  ("fig5.png", 'Graphique 5. La dette publique du Burundi, 2015-2027'),
                  ("fig6.png", 'Graphique 6. PIB par habitant dans six pays de l’EAC, 1990-2025')],
        ),
    ),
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
               cite="Cite as: Ndenzako, J. ({y}). {t}. Policy Vector Policy Brief No. {no}. {url}",
               locale="en_CA"),
    "fr": dict(series="Note d’orientation", no="n°", by="Jean Ndenzako", km="Messages clés",
               dl="Télécharger la note (PDF, {n}" + NB + "pages)", other="Read in English", charts="Graphiques de la note",
               home="/fr/", homelab="Retour à Policy Vector", share="Partager" + NB + ":",
               cite="Référence" + NB + ": Ndenzako, J. ({y}). {t}. Policy Vector, note d’orientation n°" + NB + "{no}. {url}",
               locale="fr_CA"),
}

CSS = """
:root{color-scheme:light;--ink:#14212e;--mute:#51606f;--blue:#004C97;--org:#E87722;--soft:#eef4fa;--line:#d5dfe9}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--ink);font:17px/1.65 "Public Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
header{background:var(--blue);color:#fff;padding:0 max(5vw,16px)}header .w{display:flex;align-items:center;gap:16px;min-height:60px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;margin-right:auto}.logo img{display:block}@media(max-width:480px){header .logo img{height:30px;width:auto}header .w{gap:10px}}
header a.l{color:#fff;font-weight:600;font-size:15px;text-decoration:none;border:1px solid rgba(255,255,255,.55);border-radius:8px;padding:6px 12px}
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
    both = other in b  # False when the brief exists in one language only
    opath = (f"/briefs/{b['slug']}/" if other == "en" else f"/fr/notes/{b['slug_fr']}/") if both else UI[other]["home"]
    alternate = f'<link rel="alternate" hreflang="{other}" href="{SITE + opath}">\n' if both else ""
    olabel = UI[lang]["other"] if both else {"en": "English", "fr": "Français"}[other]
    obtn = f'\n  <a class="btn b" href="{opath}" hreflang="{other}">{olabel}</a>' if both else ""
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
    ld = {"@context": "https://schema.org", "@type": "Report", "headline": title_plain[:110], "name": title_plain,
          "description": desc, "url": url, "inLanguage": lang, "datePublished": b["iso"], "reportNumber": b["no"],
          "author": {"@type": "Person", "@id": SITE + "/#person", "name": "Jean Ndenzako", "url": SITE + "/", "sameAs": "https://orcid.org/0009-0002-3428-2635"},
          "publisher": {"@type": "Organization", "name": "The Policy Vector", "url": SITE + "/"},
          "image": f"{SITE}{imgdir}og-card.png",
          "encoding": {"@type": "MediaObject", "contentUrl": SITE + pdf, "encodingFormat": "application/pdf"}}
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title_plain)} | Policy Vector</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{lang}" href="{url}">
{alternate}<meta name="author" content="Jean Ndenzako">
<meta name="citation_title" content="{escape(title_plain)}">
<meta name="citation_author" content="Ndenzako, Jean">
<meta name="citation_publication_date" content="{b['iso'].replace('-', '/')}">
<meta name="citation_technical_report_institution" content="The Policy Vector">
<meta name="citation_technical_report_number" content="{b['no']}">
<meta name="citation_language" content="{lang}">
<meta name="citation_pdf_url" content="{SITE}{pdf}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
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
<link rel="icon" type="image/svg+xml" href="/assets/logo-mark.svg">
<link rel="icon" type="image/png" sizes="512x512" href="/assets/logo-mark.png">
<link rel="apple-touch-icon" href="/assets/logo-mark.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;700;800&display=swap">
<style>{CSS}</style>
</head>
<body>
<header><div class="w">
 <a class="logo" href="{u['home']}" aria-label="The Policy Vector"><img src="/assets/logo-on-blue.svg" alt="" width="229" height="40"></a>
 <a class="l" href="{opath}" hreflang="{other}">{olabel}</a>
</div></header>
<main><div class="w">
 <div class="k">{escape(u['series'])} {u['no']}{NB}{b['no']} · {escape(t['kicker'])}</div>
 <h1>{escape(title_plain)}</h1>
 <p class="lede">{escape(t['lede'])}</p>
 <div class="meta">{u['by']} · {date}</div>
 <div class="btns">
  <a class="btn o" href="{pdf}" target="_blank" rel="noopener">{escape(u['dl'].format(n=b['pages_' + lang]))}</a>{obtn}
 </div>
 <section class="km"><h2>{u['km']}</h2><ol>
{msgs}
 </ol></section>
 <h2 class="c">{u['charts']}</h2>
{figs}
 <div class="share">{u['share']} <a href="{share_li}" target="_blank" rel="noopener">LinkedIn</a> · <a href="{share_x}" target="_blank" rel="noopener">X</a></div>
 <p class="cite">{escape(u['cite'].format(t=title_plain, no=b['no'], url=url, y=b['iso'][:4]))}</p>
 <p><a href="{u['home']}">← {u['homelab']}</a></p>
</div></main>
<footer><div class="w">© {b['iso'][:4]} Jean Ndenzako · The Policy Vector</div></footer>
</body>
</html>
"""


for b in BRIEFS:
    for lang in ("en", "fr"):
        if lang not in b:
            continue
        out = ROOT / ("briefs/" + b["slug"] if lang == "en" else "fr/notes/" + b["slug_fr"]) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(b, lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
