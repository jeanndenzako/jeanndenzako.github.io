"""Write the Policy Vector logo files in assets/ (letters are outlines, so they look the same on every device).
Usage: python3 tools/make_logo.py <gelasio-400.woff2> <gelasio-700.woff2>   (npm package @fontsource/gelasio, SIL OFL)
Needs fonttools, brotli and playwright with Chrome for the PNG copies."""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

BLUE, GREEN, MINT = "#004C97", "#137B72", "#5CC4B8"   # site blue, site green, light green for blue backgrounds
OUT = Path(__file__).resolve().parent.parent / "assets"
REG, BOLD = TTFont(sys.argv[1]), TTFont(sys.argv[2])

def outline(font, text, size, x, y, track=0.0):
    """Path data for each letter, starting at x on baseline y; returns ([paths], end x)."""
    gs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    paths = []
    for ch in text:
        g = gs[cmap[ord(ch)]]; pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); paths.append(pen.getCommands())
        x += g.width * k + track * size
    return paths, x - track * size

def mark(p_col, v_col, box):
    """PV centred in a 40 x 40 square."""
    _, w = outline(BOLD, "PV", 22, 0, 0)
    (p, v), _ = outline(BOLD, "PV", 22, (40 - w) / 2, 27.6)
    return f'<rect width="40" height="40" fill="{box}"/><path fill="{p_col}" d="{p}"/><path fill="{v_col}" d="{v}"/>'

def svg(body, w, h=40):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h}" width="{w:g}" height="{h}" role="img">'
            f'<title>Policy Vector</title>{body}</svg>\n')

def lockup(p_col, v_col, box, rule, word):
    paths, end = outline(REG, "POLICY VECTOR", 17, 62, 26, 0.16)
    return svg(mark(p_col, v_col, box) + f'<rect x="50" y="5" width="2" height="30" fill="{rule}"/>'
               f'<path fill="{word}" d="{"".join(paths)}"/>', round(end + 1))

FILES = {
    "logo-on-blue": lockup(BLUE, GREEN, "#fff", MINT, "#fff"),      # website headers
    "logo-on-white": lockup("#fff", MINT, BLUE, GREEN, BLUE),       # documents, light pages
    "logo-mark": svg(mark("#fff", MINT, BLUE), 40),                 # favicon, profile picture
}
OUT.mkdir(exist_ok=True)
for name, s in FILES.items():
    (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome")
    for name, h in (("logo-on-blue", 240), ("logo-on-white", 240), ("logo-mark", 512)):
        s = FILES[name]; w = round(float(s.split('width="')[1].split('"')[0]) * h / 40)
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>{s}')
        pg.screenshot(path=str(OUT / f"{name}.png"), omit_background=True); pg.close()
    b.close()
print("wrote", ", ".join(FILES))
