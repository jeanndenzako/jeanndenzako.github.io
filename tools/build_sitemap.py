"""Write sitemap.xml from the pages that exist, with the date each one last changed.

Run last, after the other build scripts:  python3 tools/build_sitemap.py
"""
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jeanndenzako.github.io"


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout.strip()


pages = [ROOT / "index.html", ROOT / "fr" / "index.html"]
for folder in ("briefs", "fr/notes", "papers"):
    pages += sorted((ROOT / folder).glob("*/index.html"))

xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for f in pages:
    html = f.read_text(encoding="utf-8")
    rel = f.relative_to(ROOT).as_posix()
    loc = f"{SITE}/{rel.removesuffix('index.html')}"
    # changed since the last commit: today; otherwise the date of the last commit that touched the page
    last = date.today().isoformat() if git("status", "--porcelain", "--", rel) else git("log", "-1", "--format=%cs", "--", rel)
    xml.append(f" <url><loc>{loc}</loc><lastmod>{last}</lastmod>")
    for tag in re.findall(r'<link [^>]*rel="alternate"[^>]*>', html):
        lang, href = re.search(r'hreflang="([^"]+)"', tag), re.search(r'href="([^"]+)"', tag)
        if lang and href:
            xml.append(f'  <xhtml:link rel="alternate" hreflang="{lang[1]}" href="{href[1]}"/>')
    xml.append(" </url>")
xml.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
print("wrote sitemap.xml with", len(pages), "pages")
