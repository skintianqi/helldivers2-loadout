#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""下载缺失的战备图标 - 检查各种wiki页面名变体"""
import requests
import json
import re
import time
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
WIKI_BASE = "https://helldivers.wiki.gg"
STRAT_DIR = ROOT / "images" / "stratagems"
EQUIP_DIR = ROOT / "images" / "equipment"
REPORT = ROOT / "scripts" / "download_official_images_report.json"

SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "Mozilla/5.0 HelldiversWikiImageFetcher/1.0"})

def api_query(params):
    api_url = f"{WIKI_BASE}/api.php"
    for attempt in range(3):
        try:
            r = SESSION.get(api_url, params=params, timeout=30)
            r.raise_for_status()
            return r.json()
        except:
            if attempt == 2: raise
            time.sleep(2)
    return None

def fetch_page_images(page_name):
    data = api_query({
        "action": "query", "prop": "images",
        "titles": page_name, "format": "json", "imlimit": "200",
    })
    if not data: return None
    pages = data.get("query", {}).get("pages", {})
    for pid, page in pages.items():
        if "missing" in page: return None
        return [img["title"] for img in page.get("images", [])]
    return []

def get_image_url(file_title):
    data = api_query({
        "action": "query", "titles": file_title,
        "prop": "imageinfo", "iiprop": "url|size|mime", "format": "json",
    })
    if not data: return None
    pages = data.get("query", {}).get("pages", {})
    for pid, page in pages.items():
        ii = page.get("imageinfo", [])
        if ii: return ii[0].get("url", "")
    return None

def download_file(url, dest_path, min_size=500):
    r = SESSION.get(url, timeout=120)
    r.raise_for_status()
    if len(r.content) < min_size:
        return False
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    dest_path.write_bytes(r.content)
    return True

def find_stratagem_icon(images, name):
    """查找战备图标，更宽松的匹配"""
    page_norm = re.sub(r'[\s_]+', '', name).lower()
    # 1. 精确匹配
    for img in images:
        if "Stratagem Icon Background" not in img:
            continue
        m = re.match(r'File:(.+?)\s+Stratagem Icon Background\.svg', img, re.I)
        if m:
            img_norm = re.sub(r'[\s_]+', '', m.group(1)).lower()
            if img_norm == page_norm:
                return img
    # 2. 部分匹配（名称包含关系）
    for img in images:
        if "Stratagem Icon Background" not in img:
            continue
        m = re.match(r'File:(.+?)\s+Stratagem Icon Background\.svg', img, re.I)
        if m:
            img_name = m.group(1)
            img_norm = re.sub(r'[\s_]+', '', img_name).lower()
            # 检查是否有有意义的部分匹配
            name_parts = [p for p in re.split(r'[\s_/]', name) if len(p) > 2]
            for part in name_parts:
                part_norm = re.sub(r'[\s_]+', '', part).lower()
                if part_norm in img_norm and len(part_norm) > 3:
                    return img
    return None

def find_render_image(images, name):
    """查找渲染图"""
    name_words = [w for w in name.replace("-", " ").split() if len(w) > 2]
    for img in images:
        if any(sk in img for sk in ["Arrow", "Medal", "Requisition", "Icon",
                                     "Warbond_Marketing", "Passive", "Sample",
                                     "Stratagem_Arrow"]):
            continue
        if "Render" not in img and "Info" not in img:
            continue
        img_key = img.replace(" ", "_").replace("-", "_").lower()
        if any(w.lower() in img_key for w in name_words):
            # 优先级
            if "Support Render" in img: return img
            if "Primary Render" in img: return img
            if "Armor Render" in img: return img
            if "Render" in img: return img
    return None

# 加载已有报告
report = json.loads(REPORT.read_text(encoding="utf-8"))
existing_strats = set(report.get("stratagems", {}).keys())

# 加载所有战备名
sdata = json.loads((ROOT / "wiki-data" / "stratagems.json").read_text(encoding="utf-8"))
all_strats = []
for permit_type in ["offensive", "supply", "defensive", "mission"]:
    if permit_type not in sdata: continue
    permit_data = sdata[permit_type]
    if isinstance(permit_data, dict):
        for subtype, items in permit_data.items():
            if not isinstance(items, list): continue
            for item in items:
                if isinstance(item, dict) and item.get("name"):
                    all_strats.append(item["name"])
    elif isinstance(permit_data, list):
        for item in permit_data:
            if isinstance(item, dict) and item.get("name"):
                all_strats.append(item["name"])

# 找出缺失的
missing = [s for s in all_strats if s not in existing_strats]
print(f"已有: {len(existing_strats)}, 总计: {len(all_strats)}, 缺失: {len(missing)}")

# 尝试下载缺失的
for i, name in enumerate(missing):
    print(f"\n[{i+1}/{len(missing)}] {name}")
    # 尝试多种页面名变体
    variants = [name]
    # 去掉 A/ E/ FX/ MD- 等前缀
    if "/" in name:
        parts = name.split("/", 1)
        variants.append(parts[1] if len(parts) > 1 else name)
    # 去掉 " Exosuit" 后缀
    if " Exosuit" in name:
        variants.append(name.replace(" Exosuit", ""))

    images = None
    used_name = name
    for v in variants:
        try:
            images = fetch_page_images(v)
            if images is not None:
                used_name = v
                break
        except:
            pass
        time.sleep(0.3)

    if images is None:
        print(f"  ✗ Page not found (tried: {', '.join(variants[:3])})")
        continue

    # 尝试找渲染图
    render = find_render_image(images, used_name)
    if render:
        url = get_image_url(render)
        if url:
            filename = render.replace("File:", "")
            dest = STRAT_DIR / filename
            if download_file(url, dest, min_size=1000):
                report["stratagems"][name] = filename
                print(f"  ✓ Render → {filename}")
                continue

    # 尝试找战备图标 SVG
    icon = find_stratagem_icon(images, used_name)
    if icon:
        url = get_image_url(icon)
        if url:
            filename = icon.replace("File:", "")
            dest = STRAT_DIR / filename
            if download_file(url, dest, min_size=500):
                report["stratagems"][name] = filename
                print(f"  ✓ SVG → {filename}")
                continue

    print(f"  ✗ No image found ({len(images)} images on page)")

    time.sleep(0.3)

# 保存报告
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\n完成! 报告中战备: {len(report['stratagems'])}/{len(all_strats)}")
