# -*- coding: utf-8 -*-
"""
下载缺失的护甲图片和战备图片。
护甲：从 stats/armor-护甲.json 读取，下载 {Name} Armor Render.png
战备：从 scripts/missing_for_download.json 读取缺失列表
支持断点续传：已存在的文件会跳过。
"""
import requests
import json
import re
import time
import sys
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
WIKI_BASE = "https://helldivers.wiki.gg"
EQUIP_DIR = ROOT / "images" / "equipment"
STRAT_DIR = ROOT / "images" / "stratagems"
EQUIP_DIR.mkdir(parents=True, exist_ok=True)
STRAT_DIR.mkdir(parents=True, exist_ok=True)

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) HelldiversWikiImageFetcher/2.0"
})


def log(msg):
    print(msg)
    sys.stdout.flush()


def api_query(params):
    api_url = f"{WIKI_BASE}/api.php"
    for attempt in range(3):
        try:
            r = SESSION.get(api_url, params=params, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            if attempt == 2:
                log(f"  API错误: {e}")
                return None
            time.sleep(2 * (attempt + 1))
    return None


def fetch_page_images(page_name):
    data = api_query({
        "action": "query", "prop": "images",
        "titles": page_name, "format": "json", "imlimit": "200",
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
    data = api_query({
        "action": "query", "titles": file_title,
        "prop": "imageinfo", "iiprop": "url|size|mime", "format": "json",
    })
    if not data:
        return None
    pages = data.get("query", {}).get("pages", {})
    for pid, page in pages.items():
        ii = page.get("imageinfo", [])
        if ii:
            return {
                "url": ii[0].get("url", ""),
                "width": ii[0].get("width", 0),
                "height": ii[0].get("height", 0),
            }
    return None


def download_file(url, dest_path, min_size=500):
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


def pick_armor_render(images, page_name):
    """选护甲渲染图：Armor Render > Render"""
    page_key = page_name.replace(" ", "_").lower()
    name_words = [w for w in page_name.replace("-", " ").split() if len(w) > 1]

    skip_kw = ["Arrow", "Medal", "Requisition", "Icon", "Sample", "Warbond",
               "Passive", "Armor_AP", "Armor_AV", "Damage", "Armor_Set",
               "Helmet", "Cape", "Emote", "Flag", "Pattern", "Color",
               "Thumbnail", "Promo", "Key", "Map", "Symbol", "Border"]
    scored = []
    for img in images:
        if any(sk.lower() in img.lower() for sk in skip_kw):
            continue
        img_key = img.replace(" ", "_").lower()
        # 必须包含页面名关键词
        if not any(w.lower() in img_key for w in name_words):
            continue
        if "Armor_Render" in img:
            scored.append((1, img))
        elif "Render" in img:
            scored.append((2, img))
        elif "Armor" in img and ".png" in img:
            scored.append((3, img))
    if scored:
        scored.sort()
        return scored[0][1]
    return None


def pick_stratagem_image(images, page_name):
    """选战备图片：Stratagem Icon Background.svg > Support Render > Render"""
    # 1. 精确匹配 SVG
    target_space = f"File:{page_name} Stratagem Icon Background.svg"
    target_under = f"File:{page_name.replace(' ', '_')} Stratagem Icon Background.svg"
    for img in images:
        if img == target_space or img == target_under:
            return img
    # 模糊匹配 SVG
    page_norm = re.sub(r'[\s_/]+', '', page_name).lower()
    for img in images:
        if "Stratagem Icon Background" not in img:
            continue
        m = re.match(r'File:(.+?)\s+Stratagem Icon Background\.svg', img, re.I)
        if m:
            img_norm = re.sub(r'[\s_]+', '', m.group(1)).lower()
            if img_norm == page_norm:
                return img
    # 2. Support Render
    name_words = [w for w in page_name.replace("-", " ").split() if len(w) > 1]
    for img in images:
        if "Support_Render" in img:
            img_key = img.replace(" ", "_").lower()
            if any(w.lower() in img_key for w in name_words):
                return img
    # 3. 任意 Render
    for img in images:
        if "Render" in img and ".png" in img:
            img_key = img.replace(" ", "_").lower()
            if any(w.lower() in img_key for w in name_words):
                return img
    return None


def download_armor(armors, report):
    """下载护甲图片"""
    log("\n" + "=" * 70)
    log(f"下载护甲图片 ({len(armors)} 个)")
    log("=" * 70)
    success = 0
    for i, a in enumerate(armors):
        en = a["name"]
        zh = a["nameZh"]
        # 跳过已下载
        if en in report.get("armor", {}):
            existing = report["armor"][en]
            if (EQUIP_DIR / existing).exists():
                continue
        # 尝试多种页面名变体
        variants = [en]
        if en.endswith(" Armor"):
            variants.append(en[:-6])
        else:
            variants.append(en + " Armor")
        # 也尝试去掉引号
        variants.append(en.replace('"', ''))

        images = None
        used_name = en
        for v in variants:
            images = fetch_page_images(v)
            if images is not None:
                used_name = v
                break
            time.sleep(0.15)

        if images is None:
            log(f"  [{i+1}/{len(armors)}] ✗ {zh} ({en}) - 页面不存在")
            continue

        best = pick_armor_render(images, used_name)
        if not best:
            log(f"  [{i+1}/{len(armors)}] ✗ {zh} ({en}) - 无渲染图")
            continue

        info = get_image_info(best)
        if not info or not info["url"]:
            log(f"  [{i+1}/{len(armors)}] ✗ {zh} ({en}) - 无URL")
            continue

        filename = best.replace("File:", "")
        dest = EQUIP_DIR / filename
        ok, msg = download_file(info["url"], dest, min_size=1000)
        if ok:
            report.setdefault("armor", {})[en] = filename
            success += 1
            log(f"  [{i+1}/{len(armors)}] ✓ {zh} -> {filename} ({info['width']}x{info['height']})")
        else:
            log(f"  [{i+1}/{len(armors)}] ✗ {zh} - 下载失败: {msg}")
        time.sleep(0.1)
    log(f"\n护甲下载完成: {success}/{len(armors)}")


def download_stratagems(strat_list, report):
    """下载缺失的战备图片"""
    log("\n" + "=" * 70)
    log(f"下载缺失战备图片 ({len(strat_list)} 个)")
    log("=" * 70)
    success = 0
    for i, s in enumerate(strat_list):
        en = s["name"]
        zh = s["nameZh"]
        if en in report.get("stratagems", {}):
            existing = report["stratagems"][en]
            if (STRAT_DIR / existing).exists() or (EQUIP_DIR / existing).exists():
                continue

        # 尝试页面名变体
        variants = [en]
        if " Exosuit" in en:
            variants.append(en.replace(" Exosuit", ""))
        if "/" in en:
            parts = en.split("/", 1)
            variants.append(parts[1] if len(parts) > 1 else en)
            variants.append(en.replace("/", " "))

        images = None
        used_name = en
        for v in variants:
            images = fetch_page_images(v)
            if images is not None:
                used_name = v
                break
            time.sleep(0.15)

        if images is None:
            log(f"  [{i+1}/{len(strat_list)}] ✗ {zh} ({en}) - 页面不存在")
            continue

        best = pick_stratagem_image(images, used_name)
        if not best:
            log(f"  [{i+1}/{len(strat_list)}] ✗ {zh} ({en}) - 无合适图片")
            continue

        info = get_image_info(best)
        if not info or not info["url"]:
            log(f"  [{i+1}/{len(strat_list)}] ✗ {zh} ({en}) - 无URL")
            continue

        filename = best.replace("File:", "")
        # SVG 放 stratagems，PNG 放 stratagems
        dest = STRAT_DIR / filename
        ok, msg = download_file(info["url"], dest, min_size=500)
        if ok:
            report.setdefault("stratagems", {})[en] = filename
            success += 1
            log(f"  [{i+1}/{len(strat_list)}] ✓ {zh} -> {filename}")
        else:
            log(f"  [{i+1}/{len(strat_list)}] ✗ {zh} - 下载失败: {msg}")
        time.sleep(0.1)
    log(f"\n战备下载完成: {success}/{len(strat_list)}")


def main():
    log("=" * 70)
    log("下载缺失的护甲和战备图片")
    log("=" * 70)

    # 加载数据
    armor_data = json.loads((ROOT / "stats" / "armor-护甲.json").read_text(encoding="utf-8-sig"))
    armors = []
    for atype in ["light", "medium", "heavy"]:
        if atype in armor_data:
            for item in armor_data[atype].get("items", []):
                armors.append({"name": item["name"], "nameZh": item["nameZh"]})

    missing = json.loads((ROOT / "scripts" / "missing_for_download.json").read_text(encoding="utf-8"))
    strat_list = missing["missing_stratagems"]

    # 加载报告
    report_path = ROOT / "scripts" / "download_official_images_report.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))

    log(f"护甲总数: {len(armors)}")
    log(f"缺失战备: {len(strat_list)}")

    # 下载护甲
    download_armor(armors, report)

    # 下载战备
    download_stratagems(strat_list, report)

    # 保存报告
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"\n报告已保存: {report_path}")
    log(f"报告统计: 武器{len(report.get('weapons',{}))}, 战备{len(report.get('stratagems',{}))}, 护甲{len(report.get('armor',{}))}")


if __name__ == "__main__":
    main()
