#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check support weapon and stratagem wiki pages for render images."""
import requests

WIKI_BASE = "https://helldivers.wiki.gg"
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "Mozilla/5.0 HelldiversWikiImageFetcher/1.0"})

def fetch_page_images(page_name):
    api_url = f"{WIKI_BASE}/api.php"
    params = {
        "action": "query",
        "prop": "images",
        "titles": page_name,
        "format": "json",
        "imlimit": "100",
    }
    r = SESSION.get(api_url, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    pages = data.get("query", {}).get("pages", {})
    images = []
    for pid, page in pages.items():
        if "missing" in page:
            return None  # Page doesn't exist
        for img in page.get("images", []):
            images.append(img["title"])
    return images

# Check support weapons with their full names
test_pages = [
    "APW-1 Anti-Materiel Rifle",
    "GR-8 Recoilless Rifle",
    "EAT-17 Expendable Anti-Tank",
    "FLAM-40 Flamethrower",
    "AC-8 Autocannon",
    "RS-422 Railgun",
    "LAS-98 Laser Cannon",
    "LAS-99 Quasar Cannon",
    "ARC-3 Arc Thrower",
    "MG-43 Machine Gun",
    "M-105 Stalwart",
    "MLS-4X Commander",
    "F-1 Spear",
    "GL-21 Grenade Launcher",
    "RX-9 Railgun",
    "Recoilless Rifle",
    "Flamethrower",
    "Autocannon",
    "Quasar Cannon",
    "Railgun",
    "Laser Cannon",
    "Arc Thrower",
    "Grenade Launcher",
    "Spear",
    "Machine Gun",
    "Stalwart",
    "Heavy Machine Gun",
    "Anti-Materiel Rifle",
]

for page in test_pages:
    images = fetch_page_images(page)
    if images is None:
        print(f"  [MISSING] {page}")
        continue
    renders = [img for img in images if "Render" in img and "Stratagem" not in img]
    if renders:
        print(f"  [OK] {page}: {len(renders)} render images")
        for r in renders[:3]:
            print(f"       - {r}")
    else:
        # Check for Stratagem Icon
        icons = [img for img in images if "Stratagem Icon" in img and page.replace(" ", "_") in img.replace(" ", "_")]
        if icons:
            print(f"  [ICON] {page}: {len(icons)} stratagem icons")
            for r in icons[:2]:
                print(f"       - {r}")
        else:
            print(f"  [NO IMG] {page}: {len(images)} total, no render/icon")
