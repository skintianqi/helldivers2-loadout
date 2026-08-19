#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check all images on stratagem pages to find the best ones."""
import requests
import json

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
        for img in page.get("images", []):
            images.append(img["title"])
    return images

# Check Eagle Airstrike - all images
for page in ["Eagle Airstrike", "Anti-Materiel Rifle", "Recoilless Rifle", "G-6 Frag", "StA-52 Assault Rifle"]:
    print(f"\n=== {page} ===")
    try:
        images = fetch_page_images(page)
        print(f"  Total: {len(images)}")
        # Filter for ones that contain the page name
        page_words = page.replace("-", " ").split()
        matching = [img for img in images if any(w.lower() in img.lower() for w in page_words)]
        print(f"  Matching page name: {len(matching)}")
        for img in matching:
            print(f"    - {img}")
        # Also show any Render images
        renders = [img for img in images if "Render" in img or "Info" in img]
        print(f"  Render/Info images: {len(renders)}")
        for img in renders:
            print(f"    - {img}")
    except Exception as e:
        print(f"  ERROR: {e}")
