#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test downloading official images from helldivers.wiki.gg"""
import requests
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(r"d:\Trae work\超级地球真理部")
WIKI_BASE = "https://helldivers.wiki.gg"
SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) HelldiversWikiImageFetcher/1.0"
})


def fetch_page_images(page_name):
    """Use MediaWiki API to get all images on a page."""
    api_url = f"{WIKI_BASE}/api.php"
    params = {
        "action": "query",
        "prop": "images",
        "titles": page_name,
        "format": "json",
        "imlimit": "50",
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


def get_image_url(file_title):
    """Get the actual URL of a file from its File: title."""
    api_url = f"{WIKI_BASE}/api.php"
    params = {
        "action": "query",
        "titles": file_title,
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "format": "json",
    }
    r = SESSION.get(api_url, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    pages = data.get("query", {}).get("pages", {})
    for pid, page in pages.items():
        ii = page.get("imageinfo", [])
        if ii:
            return {
                "url": ii[0].get("url", ""),
                "size": ii[0].get("size", 0),
                "width": ii[0].get("width", 0),
                "height": ii[0].get("height", 0),
                "mime": ii[0].get("mime", ""),
            }
    return None


def download_file(url, dest_path):
    """Download a file to dest_path."""
    r = SESSION.get(url, timeout=60)
    r.raise_for_status()
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    dest_path.write_bytes(r.content)
    return len(r.content)


def pick_best_image(images, page_name):
    """From a list of File: titles, pick the best render image."""
    # Priority: Primary_Render > Render > Info > other PNG/webp
    priorities = [
        ("Primary_Render", 1),
        ("Armor_Render", 2),
        ("Helmet_Render", 3),
        ("Render", 4),
        ("Info", 5),
        ("Icon", 6),
    ]

    scored = []
    for img in images:
        # Skip arrow icons and small UI elements
        if any(skip in img for skip in ["Arrow", "Medal", "Requisition", "Common", "Rare",
                                         "Epic", "Super", "Sample", "Warbond", "Marketing",
                                         "Icon_Background", "Stratagem_Icon"]):
            # Stratagem_Icon_Background is actually what we want for stratagems
            if "Stratagem_Icon_Background" in img:
                scored.append((10, img))
            continue
        for keyword, score in priorities:
            if keyword in img:
                scored.append((score, img))
                break
    if not scored:
        return None
    scored.sort()
    return scored[0][1]


# Test with a few items
test_items = [
    ("AR-23 Liberator", "AR-23_Liberator"),
    ("Eagle Airstrike", "Eagle_Airstrike"),
    ("SA-25 Steel Trooper", "SA-25_Steel_Trooper"),
    ("Orbital Precision Strike", "Orbital_Precision_Strike"),
]

for display, page in test_items:
    print(f"\n=== {display} ===")
    try:
        images = fetch_page_images(page)
        print(f"  Found {len(images)} images on page")
        for img in images[:10]:
            print(f"    - {img}")
        best = pick_best_image(images, page)
        if best:
            print(f"  Best: {best}")
            info = get_image_url(best)
            if info:
                print(f"  URL: {info['url']}")
                print(f"  Size: {info['width']}x{info['height']} ({info['size']} bytes, {info['mime']})")
        else:
            print(f"  No suitable image found")
    except Exception as e:
        print(f"  ERROR: {e}")
