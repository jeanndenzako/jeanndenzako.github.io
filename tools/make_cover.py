"""Make the green cover images of a working paper from tools/papers.json.

Writes into papers/<slug>/ : og.png (1200x630, link preview), cover-x.png (1200x675)
and cover-linkedin.png (1080x1350, full abstract). Only for entries with "style": "green".
Needs playwright + Chrome, and the Latin Modern fonts (Georgia is the fallback).
Run:  python3 tools/make_cover.py <slug>   then  python3 tools/build_papers.py
"""
import json, sys
from html import escape as e
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PAPERS = json.loads((ROOT / "tools" / "papers.json").read_text(encoding="utf-8"))
GREEN, NAVY, GREY = "#137B72", "#183B56", "#556471"
L = {"en": ("Macroeconomic research", "Working paper", "Abstract", "Keywords", "JEL classification"),
     "fr": ("Recherche macroéconomique", "Document de travail", "Résumé", "Mots-clés", "Classification JEL")}
MONTHS = {"en": "January February March April May June July August September October November December".split(),
          "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()}

CSS = f"""
*{{box-sizing:border-box;margin:0}}
body{{background:#fff;color:#111;font-family:'LM Roman 10','Latin Modern Roman',Georgia,serif;display:flex;flex-direction:column}}
.k{{font:700 var(--k)/1 'DejaVu Sans',Verdana,sans-serif;color:{GREEN};text-transform:uppercase;letter-spacing:.01em;
    padding-bottom:.95em;border-bottom:3px solid {GREEN}}}
.k i{{font-style:normal;margin:0 .8em}}
h1{{font:700 var(--t)/1.14 'LM Roman 12','Latin Modern Roman',Georgia,serif;color:{GREEN};text-wrap:balance}}
.s{{font:400 var(--s)/1.3 'LM Roman 17','Latin Modern Roman',Georgia,serif;color:{GREY};text-wrap:pretty}}
.a{{font-size:var(--b)}} .d{{font-size:calc(var(--b)*.88);color:{GREY};margin-top:.25em}}
h2{{font:700 calc(var(--b)*1.1)/1.2 'LM Roman 12','Latin Modern Roman',Georgia,serif;color:{NAVY};margin-bottom:.4em}}
p.t{{font-size:var(--b);line-height:1.36;text-wrap:pretty}}
.m{{font-size:calc(var(--b)*.92);line-height:1.35;margin-top:.7em}}
.f{{margin-top:auto;border-top:1.5px solid {NAVY};padding-top:.8em;font:400 var(--f)/1.3 'DejaVu Sans',Verdana,sans-serif;color:{GREY};
    display:flex;justify-content:space-between}}
.land{{padding:44px 56px 30px;--k:19px;--t:50px;--s:23px;--b:23px;--f:16px}}
.land .c{{display:grid;grid-template-columns:1fr 1fr;gap:52px;margin-top:30px}}
.land .s{{margin:18px 0 24px}}
.port{{padding:62px 70px 40px;--k:22px;--t:62px;--s:29px;--b:25.5px;--f:18px}}
.port h1{{margin-top:36px}} .port .s{{margin:20px 0 22px}} .port h2{{margin-top:26px}}
"""

# "cover": "site" -> same look as the paper page: blue band on top, sans type, green title
SITE_CSS = """
body{font-family:'Public Sans','Inter',system-ui,sans-serif;padding-top:0!important}
.band{background:#004C97;color:#fff;font-weight:700;font-size:26px;line-height:1;margin:0 -56px 34px;padding:26px 56px}
.port .band{margin:0 -70px 44px;padding:32px 70px;font-size:30px}
.k{border:0;padding:0;font-family:inherit;letter-spacing:.04em}
h1,.s,h2{font-family:inherit} h1{line-height:1.15} h2{color:#14212e}
.land{--t:46px;--s:22px;--b:20.5px;--k:18px} .land .c{margin-top:16px;grid-template-columns:1.02fr 1fr;gap:48px}
.land .s{margin:14px 0 20px} .port{--t:56px;--s:27px;--b:23.5px} .port h1{margin-top:18px}
.f{font-family:inherit;border-top-color:#c9d6e4}
"""

def html(p, w, h, portrait):
    site = p.get("cover") == "site"
    t = L[p["lang"]]
    y, m = p["date"].split("-")[:2]
    date = f'{MONTHS[p["lang"]][int(m) - 1]} {y}'
    k = f'<div class="k">{e(p.get("kicker", t[0]))}<i>|</i>{e(p.get("kind", t[1]))}</div>'
    head = f'<h1>{e(p["title"])}</h1><div class="s">{e(p.get("subtitle", ""))}</div><div class="a">Jean Ndenzako</div><div class="d">{date}</div>'
    text = p["abstract"] if portrait else p.get("cover_abstract", p["abstract"])
    body = f'<h2>{t[2]}</h2><p class="t">{e(text)}</p>'
    if portrait:
        sep = "\u00a0: " if p["lang"] == "fr" else ": "
        body += f'<p class="m"><b>{t[4]}{sep}</b>{e(p["jel"])}</p>' if p.get("jel") else ""
        inner = head + body
    else:
        inner = f'<div class="c"><div>{head}</div><div>{body}</div></div>'
    band = '<div class="band">Jean Ndenzako · The Policy Vector</div>' if site else ''
    foot = f'<div class="f"><span>The Policy Vector</span><span>jeanndenzako.github.io</span></div>'
    return (f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}{SITE_CSS if site else ""} body{{width:{w}px;height:{h}px}}</style>'
            f'<body class="{"port" if portrait else "land"}">{band}{k}{inner}{foot}')

slugs = sys.argv[1:]
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome")
    for p in PAPERS:
        if p.get("style") != "green" or (slugs and p["slug"] not in slugs):
            continue
        out = ROOT / "papers" / p["slug"]; out.mkdir(parents=True, exist_ok=True)
        for name, w, h, port in (("og", 1200, 630, 0), ("cover-x", 1200, 675, 0), ("cover-linkedin", 1080, 1350, 1)):
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.set_content(html(p, w, h, port))
            # shrink type until everything fits above the footer
            ok = pg.evaluate("""H=>{const B=document.body,f=document.querySelector('.f');
              const fits=()=>{const k=[...B.children].filter(x=>x!==f);const last=k[k.length-1].getBoundingClientRect().bottom;
                return B.scrollHeight<=H&&last<=f.getBoundingClientRect().top-12};
              let g=0;while(!fits()&&g++<40){for(const v of ['--t','--s','--b']){
                B.style.setProperty(v,parseFloat(getComputedStyle(B).getPropertyValue(v))*.98+'px')}}
              return [fits(),getComputedStyle(B).getPropertyValue('--b')]}""", h)
            assert ok[0], f"{name}: text does not fit; shorten cover_abstract"
            f = name + ("-site" if p.get("cover") == "site" else "") + ".png"
            pg.screenshot(path=str(out / f)); pg.close()
            print("wrote", (out / f).relative_to(ROOT), "body text", ok[1])
    b.close()
