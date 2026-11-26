#!/usr/bin/env python3
"""
Descarga portadas reales al directorio assets/covers.
Requiere: python3 -m pip install requests beautifulsoup4
Ejecuta desde esta carpeta: python3 download_images.py
"""
from pathlib import Path
import json, re, time
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets" / "covers"
ASSETS.mkdir(parents=True, exist_ok=True)
ITEMS = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; CoverAssetDownloader/1.0)"}

def page_image(url, session):
    try:
        r = session.get(url, headers=HEADERS, timeout=25)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        for selector, attr in [
            ({"property":"og:image"}, "content"),
            ({"name":"twitter:image"}, "content"),
        ]:
            tag = soup.find("meta", selector)
            if tag and tag.get(attr):
                return tag[attr]
        # Fallback: first substantial image that looks like a cover.
        for im in soup.find_all("img"):
            src = im.get("src") or im.get("data-src")
            if src and any(k in src.lower() for k in ("cover", "844284", "siktc")):
                return requests.compat.urljoin(url, src)
    except Exception as e:
        print("  No se pudo leer la ficha:", e)
    return None

with requests.Session() as session:
    for item in ITEMS:
        dest = ASSETS / item["filename"]
        if dest.exists() and dest.stat().st_size > 4000:
            print("[OK]", item["title"], "(ya descargada)")
            continue
        candidates = list(item.get("download_candidates", []))
        if not candidates and item.get("source"):
            found = page_image(item["source"], session)
            if found:
                candidates.append(found)
        saved = False
        for url in candidates:
            try:
                r = session.get(url, headers=HEADERS, timeout=30)
                r.raise_for_status()
                ctype = r.headers.get("content-type", "")
                if not ctype.startswith("image/") or len(r.content) < 3000:
                    continue
                dest.write_bytes(r.content)
                print("[OK]", item["title"], "->", dest.relative_to(ROOT))
                saved = True
                break
            except Exception as e:
                print("[WARN]", item["title"], url, e)
        if not saved:
            print("[PENDIENTE]", item["title"], "- revisa source en manifest.json")
        time.sleep(.25)
print("\\nListo. Abre index.html. Las portadas descargadas se muestran desde assets/covers.")
