#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从 helldivers.wiki.gg 官方Wiki下载所有武器、战备、护甲的官方图片
- 武器: {Name} Primary Render.png / Secondary Render.png / Throwable Render.png
- 支援武器(战备): {Name} Support Render.png
- 战备(轨道/鹰爪/炮台/背包/载具): {Name} Stratagem Icon Background.svg
- 护甲: {Name} Armor Render.png
"""
import requests
import json
import re
import time
import sys
from pathlib import Path
from urllib.parse import quote

# 强制刷新输出
def print_flush(msg):
    print(msg)
    sys.stdout.flush()

ROOT = Path(r"d:\Trae work\超级地球真理部")
WIKI_BASE = "https://helldivers.wiki.gg"
EQUIP_DIR = ROOT / "images" / "equipment"
STRAT_DIR = ROOT / "images" / "stratagems"
ARMOR_DIR = ROOT / "images" / "equipment"  # 护甲也放equipment

EQUIP_DIR.mkdir(parents=True, exist_ok=True)
STRAT_DIR.mkdir(parents=True, exist_ok=True)

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) HelldiversWikiImageFetcher/1.0"
})

# ============================================================
# MediaWiki API 辅助函数
# ============================================================

def api_query(params):
    """调用 MediaWiki API"""
    api_url = f"{WIKI_BASE}/api.php"
    for attempt in range(3):
        try:
            r = SESSION.get(api_url, params=params, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))
    return None


def fetch_page_images(page_name):
    """获取页面上的所有图片文件名"""
    data = api_query({
        "action": "query",
        "prop": "images",
        "titles": page_name,
        "format": "json",
        "imlimit": "200",
    })
    if not data:
        return None
    pages = data.get("query", {}).get("pages", {})
    for pid, page in pages.items():
        if "missing" in page:
            return None
        return [img["title"] for img in page.get("images", [])]
    return []


def get_image_info(file_title):
    """获取图片的URL和元信息"""
    data = api_query({
        "action": "query",
        "titles": file_title,
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "format": "json",
    })
    if not data:
        return None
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


def download_file(url, dest_path, min_size=0):
    """下载文件到指定路径"""
    for attempt in range(3):
        try:
            r = SESSION.get(url, timeout=120)
            r.raise_for_status()
            content = r.content
            if len(content) < min_size:
                return False, f"Too small: {len(content)} bytes"
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            dest_path.write_bytes(content)
            return True, len(content)
        except Exception as e:
            if attempt == 2:
                return False, str(e)
            time.sleep(2 * (attempt + 1))
    return False, "Max retries"


def pick_best_render(images, page_name):
    """从图片列表中选出最佳渲染图"""
    # 标准化页面名用于匹配
    page_key = page_name.replace(" ", "_").replace("-", "_").lower()

    # 优先级：Primary Render > Support Render > Throwable Render > Armor Render > Secondary Render > Render
    priorities = [
        ("Primary_Render", 1),
        ("Support_Render", 2),
        ("Throwable_Render", 3),
        ("Armor_Render", 4),
        ("Secondary_Render", 5),
        ("Helmet_Render", 6),
        ("Weapon_Render", 7),
        ("Render", 8),
    ]

    scored = []
    for img in images:
        # 跳过明显无关的图片
        skip_keywords = ["Arrow", "Medal", "Requisition", "Common_Icon", "Rare_Icon",
                         "Epic_Icon", "Super_Icon", "Sample", "Warbond_Marketing",
                         "Passive_Icon", "Stratagem_Arrow", "Icon_Background",
                         "Armor_AP", "Armor_AV", "Damage_", "Armor_Set_Image"]
        if any(sk in img for sk in skip_keywords):
            continue
        # 检查是否包含页面名关键词
        img_key = img.replace(" ", "_").replace("-", "_").lower()
        # 必须包含页面名的一部分
        name_words = [w for w in page_name.replace("-", " ").split() if len(w) > 2]
        if not any(w.lower() in img_key for w in name_words):
            continue
        for keyword, score in priorities:
            if keyword in img:
                scored.append((score, img))
                break

    if not scored:
        return None
    scored.sort()
    return scored[0][1]


def pick_stratagem_icon(images, page_name):
    """从图片列表中选出战备图标"""
    # wiki API 返回的 File 标题用空格，不用下划线
    # 查找 "File:{page_name} Stratagem Icon Background.svg"
    target_space = f"File:{page_name} Stratagem Icon Background.svg"
    target_under = f"File:{page_name.replace(' ', '_')} Stratagem Icon Background.svg"
    for img in images:
        if img == target_space or img == target_under:
            return img
    # 模糊匹配：标准化比较（都去掉空格和下划线）
    page_norm = re.sub(r'[\s_]+', '', page_name).lower()
    for img in images:
        if "Stratagem Icon Background" not in img:
            continue
        # 提取 File: 后面的名字部分（去掉 "Stratagem Icon Background.svg"）
        m = re.match(r'File:(.+?)\s+Stratagem Icon Background\.svg', img, re.I)
        if m:
            img_name = m.group(1)
            img_norm = re.sub(r'[\s_]+', '', img_name).lower()
            if img_norm == page_norm:
                return img
    return None


# ============================================================
# 主下载逻辑
# ============================================================

def load_weapon_list():
    """从 wiki-data 加载所有武器名"""
    data = json.loads((ROOT / "wiki-data" / "weapons.json").read_text(encoding="utf-8"))
    weapons = []
    for category in ["primary", "secondary", "throwable"]:
        if category not in data:
            continue
        cat_data = data[category]
        for wtype, items in cat_data.items():
            for item in items:
                name = item.get("name", "")
                if name:
                    weapons.append({
                        "name": name,
                        "category": category,
                        "type": wtype,
                    })
    return weapons


def load_stratagem_list():
    """从 wiki-data 加载所有战备名"""
    data = json.loads((ROOT / "wiki-data" / "stratagems.json").read_text(encoding="utf-8"))
    stratagems = []
    for permit_type in ["offensive", "supply", "defensive", "mission"]:
        if permit_type not in data:
            continue
        permit_data = data[permit_type]
        if isinstance(permit_data, dict):
            for subtype, items in permit_data.items():
                if not isinstance(items, list):
                    continue
                for item in items:
                    if isinstance(item, dict):
                        name = item.get("name", "")
                        if name:
                            stratagems.append({
                                "name": name,
                                "permit_type": permit_type,
                                "subtype": subtype,
                            })
        elif isinstance(permit_data, list):
            for item in permit_data:
                if isinstance(item, dict):
                    name = item.get("name", "")
                    if name:
                        stratagems.append({
                            "name": name,
                            "permit_type": permit_type,
                            "subtype": "unknown",
                        })
    return stratagems


def load_armor_list():
    """从 wiki-data 加载所有护甲名"""
    data = json.loads((ROOT / "wiki-data" / "armor.json").read_text(encoding="utf-8-sig"))
    armors = []
    for armor_type in ["light", "medium", "heavy", "special"]:
        if armor_type not in data:
            continue
        for item in data[armor_type].get("items", []):
            name = item.get("name", "")
            if name:
                armors.append({
                    "name": name,
                    "armor_type": armor_type,
                })
    return armors


# 支援武器列表（需要用 Support Render）
SUPPORT_WEAPON_NAMES = set()
def identify_support_weapons(stratagems):
    """识别哪些战备是支援武器（有代码前缀的）"""
    support_keywords = [
        "APW-1", "GR-8", "EAT-17", "FLAM-40", "AC-8", "RS-422", "LAS-98",
        "LAS-99", "ARC-3", "MG-43", "M-105", "MLS-4X", "FAF-14", "GL-21",
        "RL-77", "StA-X3", "MG-206", "PLAS-45", "MGX-42", "S-11", "TX-41",
        "EAT-700", "EAT-411", "GL-52", "GL-28", "B/MD", "MS-11", "B/FLAM-80",
        "M-1000", "CQC-1", "CQC-9", "CQC-20",
    ]
    for s in stratagems:
        for kw in support_keywords:
            if s["name"].startswith(kw):
                SUPPORT_WEAPON_NAMES.add(s["name"])
                break


def download_weapon_image(weapon):
    """下载武器渲染图"""
    name = weapon["name"]
    category = weapon["category"]

    # 跳过已知不存在的页面
    skip = {"R-2 Amendment", "R-6 Deadeye", "M7S SMG", "CQC-2 Saber", "CQC-5 Combat Hatchet"}
    if name in skip:
        return None, "Skipped (known missing)"

    images = fetch_page_images(name)
    if images is None:
        return None, "Page not found"

    best = pick_best_render(images, name)
    if not best:
        return None, "No render image found"

    info = get_image_info(best)
    if not info or not info["url"]:
        return None, "No image URL"

    # 确定保存路径和文件名
    # 使用 wiki 原始文件名（去掉 File: 前缀）
    filename = best.replace("File:", "")
    dest = EQUIP_DIR / filename

    ok, msg = download_file(info["url"], dest, min_size=1000)
    if ok:
        return filename, f"OK ({info['width']}x{info['height']}, {msg} bytes)"
    return None, f"Download failed: {msg}"


def download_stratagem_image(stratagem):
    """下载战备图片（支援武器用 Support Render，其他用 Stratagem Icon SVG）"""
    name = stratagem["name"]

    images = fetch_page_images(name)
    if images is None:
        return None, "Page not found"

    # 如果是支援武器，优先找 Support Render
    if name in SUPPORT_WEAPON_NAMES:
        best = pick_best_render(images, name)
        if best:
            info = get_image_info(best)
            if info and info["url"]:
                filename = best.replace("File:", "")
                dest = STRAT_DIR / filename
                ok, msg = download_file(info["url"], dest, min_size=1000)
                if ok:
                    return filename, f"OK render ({info['width']}x{info['height']})"
        # 如果没找到 Render，继续找 SVG 图标

    # 查找战备图标 SVG
    icon = pick_stratagem_icon(images, name)
    if icon:
        info = get_image_info(icon)
        if info and info["url"]:
            filename = icon.replace("File:", "")
            dest = STRAT_DIR / filename
            ok, msg = download_file(info["url"], dest, min_size=500)
            if ok:
                return filename, f"OK svg ({info['width']}x{info['height']})"

    return None, "No suitable image found"


def download_armor_image(armor):
    """下载护甲渲染图"""
    name = armor["name"]

    # 尝试多种页面名变体
    name_variants = [name]
    if name.endswith(" Armor"):
        name_variants.append(name[:-6])  # 去掉 " Armor" 后缀
    else:
        name_variants.append(name + " Armor")  # 加上 " Armor" 后缀

    images = None
    used_name = name
    for variant in name_variants:
        images = fetch_page_images(variant)
        if images is not None:
            used_name = variant
            break
        time.sleep(0.2)

    if images is None:
        return None, f"Page not found (tried: {', '.join(name_variants)})"

    # 优先找 Armor Render
    best = pick_best_render(images, used_name)
    if not best:
        return None, "No render image found"

    info = get_image_info(best)
    if not info or not info["url"]:
        return None, "No image URL"

    filename = best.replace("File:", "")
    dest = EQUIP_DIR / filename

    ok, msg = download_file(info["url"], dest, min_size=1000)
    if ok:
        return filename, f"OK ({info['width']}x{info['height']}, {msg} bytes)"
    return None, f"Download failed: {msg}"


def main():
    print("=" * 70)
    print("从 helldivers.wiki.gg 下载所有官方图片")
    print("=" * 70)

    # 加载数据
    weapons = load_weapon_list()
    stratagems = load_stratagem_list()
    armors = load_armor_list()
    identify_support_weapons(stratagems)

    # 加载已有报告（支持断点续传）
    report_path = ROOT / "scripts" / "download_official_images_report.json"
    if report_path.exists():
        results = json.loads(report_path.read_text(encoding="utf-8"))
        print(f"已加载已有报告: 武器 {len(results.get('weapons', {}))}, 战备 {len(results.get('stratagems', {}))}, 护甲 {len(results.get('armor', {}))}")
    else:
        results = {"weapons": {}, "stratagems": {}, "armor": {}}

    print(f"\n武器数量: {len(weapons)}")
    print(f"战备数量: {len(stratagems)}")
    print(f"护甲数量: {len(armors)}")
    print(f"支援武器数量: {len(SUPPORT_WEAPON_NAMES)}")

    # 1. 下载武器图片
    print("\n" + "=" * 70)
    print("下载武器图片")
    print("=" * 70)
    for i, w in enumerate(weapons):
        if w["name"] in results.get("weapons", {}):
            continue  # 跳过已下载
        print(f"\n[{i+1}/{len(weapons)}] {w['name']} ({w['category']})")
        try:
            filename, msg = download_weapon_image(w)
            if filename:
                results["weapons"][w["name"]] = filename
                print(f"  ✓ {msg} → {filename}")
            else:
                print(f"  ✗ {msg}")
        except Exception as e:
            print(f"  ✗ ERROR: {e}")
        time.sleep(0.3)  # 礼貌延迟

    # 2. 下载战备图片
    print("\n" + "=" * 70)
    print("下载战备图片")
    print("=" * 70)
    for i, s in enumerate(stratagems):
        if s["name"] in results.get("stratagems", {}):
            continue  # 跳过已下载
        print(f"\n[{i+1}/{len(stratagems)}] {s['name']} ({s['permit_type']}/{s['subtype']})")
        try:
            filename, msg = download_stratagem_image(s)
            if filename:
                results["stratagems"][s["name"]] = filename
                print(f"  ✓ {msg} → {filename}")
            else:
                print(f"  ✗ {msg}")
        except Exception as e:
            print(f"  ✗ ERROR: {e}")
        time.sleep(0.3)

    # 3. 下载护甲图片
    print("\n" + "=" * 70)
    print("下载护甲图片")
    print("=" * 70)
    for i, a in enumerate(armors):
        if a["name"] in results.get("armor", {}):
            continue  # 跳过已下载
        print(f"\n[{i+1}/{len(armors)}] {a['name']} ({a['armor_type']})")
        try:
            filename, msg = download_armor_image(a)
            if filename:
                results["armor"][a["name"]] = filename
                print(f"  ✓ {msg} → {filename}")
            else:
                print(f"  ✗ {msg}")
        except Exception as e:
            print(f"  ✗ ERROR: {e}")
        time.sleep(0.3)

    # 保存结果
    report_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n{'='*70}")
    print(f"下载完成!")
    print(f"  武器: {len(results['weapons'])}/{len(weapons)}")
    print(f"  战备: {len(results['stratagems'])}/{len(stratagems)}")
    print(f"  护甲: {len(results['armor'])}/{len(armors)}")
    print(f"报告已保存: {report_path}")


if __name__ == "__main__":
    main()
