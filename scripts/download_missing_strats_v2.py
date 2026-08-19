# -*- coding: utf-8 -*-
"""
下载缺失的战备图片（背包、载具、地雷等）。
这些战备在 wiki 上有页面，但之前的下载脚本可能遗漏了。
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

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) HelldiversWikiImageFetcher/3.0"
})


def log(msg):
    print(msg)
    sys.stdout.flush()


def api_query(params):
    for attempt in range(3):
        try:
            r = SESSION.get(f"{WIKI_BASE}/api.php", params=params, timeout=30)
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
            return {"url": ii[0].get("url", ""), "width": ii[0].get("width", 0), "height": ii[0].get("height", 0)}
    return None


def download_file(url, dest_path, min_size=500):
    for attempt in range(3):
        try:
            r = SESSION.get(url, timeout=120)
            r.raise_for_status()
            content = r.content
            if len(content) < min_size:
                return False, f"Too small: {len(content)}"
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            dest_path.write_bytes(content)
            return True, len(content)
        except Exception as e:
            if attempt == 2:
                return False, str(e)
            time.sleep(2 * (attempt + 1))
    return False, "Max retries"


def pick_best_image(images, page_name, prefer_svg=True):
    """选最佳图片：优先 Stratagem Icon SVG，其次 Support Render，再次任意 Render"""
    name_words = [w for w in page_name.replace("-", " ").split() if len(w) > 1]

    # 1. Stratagem Icon Background SVG
    page_norm = re.sub(r'[\s_/]+', '', page_name).lower()
    for img in images:
        if "Stratagem Icon Background" in img:
            m = re.match(r'File:(.+?)\s+Stratagem Icon Background\.svg', img, re.I)
            if m:
                img_norm = re.sub(r'[\s_]+', '', m.group(1)).lower()
                if img_norm == page_norm:
                    return img
    # 模糊匹配 SVG
    for img in images:
        if "Stratagem Icon Background" in img and ".svg" in img:
            img_key = img.replace(" ", "_").lower()
            if any(w.lower() in img_key for w in name_words):
                return img

    # 2. Support Render / Backpack Render
    for img in images:
        if ("Support_Render" in img or "Backpack_Render" in img) and ".png" in img:
            img_key = img.replace(" ", "_").lower()
            if any(w.lower() in img_key for w in name_words):
                return img

    # 3. 任意 Render
    skip_kw = ["Arrow", "Medal", "Requisition", "Icon", "Sample", "Warbond",
               "Passive", "Armor_AP", "Armor_AV", "Damage", "Helmet", "Cape",
               "Emote", "Flag", "Pattern", "Color", "Thumbnail", "Promo"]
    for img in images:
        if "Render" not in img or ".png" not in img:
            continue
        if any(sk.lower() in img.lower() for sk in skip_kw):
            continue
        img_key = img.replace(" ", "_").lower()
        if any(w.lower() in img_key for w in name_words):
            return img

    # 4. 任意含页面名的 PNG
    for img in images:
        if ".png" not in img:
            continue
        if any(sk.lower() in img.lower() for sk in skip_kw):
            continue
        img_key = img.replace(" ", "_").lower()
        if any(w.lower() in img_key for w in name_words):
            return img

    return None


def main():
    log("=" * 70)
    log("下载缺失的战备图片")
    log("=" * 70)

    # 缺失的战备列表（英文名）
    missing_strats = [
        ("B-1 Supply Pack", "补给背包"),
        ("LIFT-850 Jump Pack", "喷射背包"),
        ("SH-20 Ballistic Shield Backpack", "弹道护盾背包"),
        ("SH-32 Shield Generator Pack", "护盾生成背包"),
        ("SH-51 Directional Shield", "SH-51 定向护盾"),
        ("B-100 Portable Hellbomb", "便携式地狱火炸弹"),
        ("AX/ARC-3 K-9", "K-9"),
        ("LIFT-860 Hover Pack", "悬浮背包"),
        ("AX/TX-13 Dog Breath", "狗喘"),
        ("LIFT-182 Warp Pack", "传送背包"),
        ("M-103 Supply FRV", "补给FRV"),
        ("M-104 Incinerator FRV", "焚烧FRV"),
        ("EXO-49 Emancipator Exosuit", "EXO-49 解放者"),
        ("EXO-45 Patriot Exosuit", "EXO-45 爱国者"),
        ("M-102 Fast Recon Vehicle", "快速侦察载具"),
        ("TD-220 Bastion MK XVI", "堡垒MK XVI"),
        ("EXO-55 Breakthrough Exosuit", "EXO-55 突破"),
        ("EXO-51 Lumberer Exosuit", "EXO-51 伐木者"),
        ("MD-6 Anti-Personnel Minefield", "反步兵雷区"),
        ("MD-I4 Incendiary Mines", "燃烧地雷"),
        ("MD-17 Anti-Tank Mines", "反坦克地雷"),
        ("FX-12 Shield Generator Relay", "防护罩生成中继器"),
        ("MD-8 Gas Mines", "毒气地雷"),
        ("NUX-223 Hellbomb", "地狱火炸弹"),
        ("AX/AR-23 Guard Dog", "护卫犬"),
        ("AX/LAS-5 Rover", "漫游车"),
        ("AX/FLAM-75 Hot Dog", "热狗"),
        ("A/MG-43 Machine Gun Sentry", "哨戒机枪"),
        ("A/G-16 Gatling Sentry", "加特林哨戒炮"),
        ("A/AC-8 Autocannon Sentry", "自动哨戒炮"),
        ("A/M-12 Mortar Sentry", "迫击哨戒炮"),
        ("A/MLS-4X Rocket Sentry", "火箭哨戒炮"),
        ("A/ARC-3 Tesla Tower", "特斯拉塔"),
        ("A/M-23 EMS Mortar Sentry", "EMS迫击哨戒炮"),
        ("A/LAS-98 Laser Sentry", "激光哨戒炮"),
        ("A/FLAM-40 Flame Sentry", "火焰喷射哨戒炮"),
        ("A/GM-17 Gas Mortar Sentry", "瓦斯迫击哨戒炮"),
        ("E/MG-101 HMG Emplacement", "重机枪部署支架"),
        ("E/GL-21 Grenadier Battlement", "掷弹兵防卫墙"),
        ("E/AT-12 Anti-Tank Emplacement", "反坦克炮台"),
        ("Tectonic Drill", "地壳钻"),
        ("Hive Breaker Drill", "蜂巢破坏钻"),
        ("Prospecting Drill", "勘探钻"),
        ("SSSD Delivery", "运送超级固态硬盘"),
        ("Reinforcement Pods", "增援舱"),
        ("Reinforce", "增援"),
        ("Resupply", "重新补给"),
        ("SOS Beacon", "求救信标"),
        ("Eagle Rearm", '重新武装"飞鹰"'),
        ("SEAF Artillery", "超级地球武装部队大炮"),
        ("Super Earth Flag", "超级地球旗帜"),
        ("Upload Data", "上传数据"),
        ("Cargo Container", "货物集装箱"),
        ("Dark Fluid Vessel", "暗流体背包"),
        ("Call In Super Destroyer", "呼叫超级驱逐舰"),
        ("Orbital Illumination Flare", "轨道照明弹"),
        ("Orbital Railcannon Strike", "轨道炮攻击"),
    ]

    # 加载报告
    report_path = ROOT / "scripts" / "download_official_images_report.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))

    # 检查哪些已经在磁盘上
    equip_files = set(f.name for f in EQUIP_DIR.iterdir() if f.is_file())
    strat_files = set(f.name for f in STRAT_DIR.iterdir() if f.is_file())
    all_files = equip_files | strat_files

    success = 0
    skipped = 0
    for en, zh in missing_strats:
        # 检查报告里是否已有
        if en in report.get("stratagems", {}):
            img = report["stratagems"][en]
            if img in all_files:
                skipped += 1
                continue

        # 尝试页面名变体
        variants = [en]
        if " Exosuit" in en:
            variants.append(en.replace(" Exosuit", ""))
        if "/" in en:
            variants.append(en.split("/", 1)[1] if "/" in en else en)
            variants.append(en.replace("/", " "))
        # 去掉前缀如 A/ E/ MD- 等
        prefix_match = re.match(r'^[A-Z]/', en)
        if prefix_match:
            variants.append(en[2:])

        images = None
        used_name = en
        for v in variants:
            images = fetch_page_images(v)
            if images is not None:
                used_name = v
                break
            time.sleep(0.15)

        if images is None:
            log(f"  ✗ {zh} ({en}) - 页面不存在")
            continue

        best = pick_best_image(images, used_name)
        if not best:
            log(f"  ✗ {zh} ({en}) - 无合适图片")
            continue

        info = get_image_info(best)
        if not info or not info["url"]:
            log(f"  ✗ {zh} ({en}) - 无URL")
            continue

        filename = best.replace("File:", "")
        dest = STRAT_DIR / filename if ".svg" in filename else STRAT_DIR / filename
        ok, msg = download_file(info["url"], dest, min_size=500)
        if ok:
            report.setdefault("stratagems", {})[en] = filename
            success += 1
            log(f"  ✓ {zh} -> {filename}")
        else:
            log(f"  ✗ {zh} - 下载失败: {msg}")
        time.sleep(0.1)

    # 保存报告
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"\n完成: 成功 {success}, 跳过 {skipped}, 总计 {len(missing_strats)}")
    log(f"报告统计: 武器{len(report.get('weapons',{}))}, 战备{len(report.get('stratagems',{}))}, 护甲{len(report.get('armor',{}))}")


if __name__ == "__main__":
    main()
