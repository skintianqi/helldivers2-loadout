# -*- coding: utf-8 -*-
"""
清理战备报告中错误的图片映射，并用严格匹配重新下载。
验证规则：图片文件名（去掉后缀）必须与战备名高度匹配。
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
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) HelldiversWikiImageFetcher/3.1"
})


def log(msg):
    print(msg)
    sys.stdout.flush()


def normalize(s):
    """标准化：去空格/标点/下划线/连字符/斜杠/点，转小写"""
    return re.sub(r'[\s_\-\—\-\'"/\.()]', '', s).lower()


def validate_match(strat_name, img_filename):
    """验证战备名与图片文件名是否匹配"""
    # 去掉扩展名
    base = re.sub(r'\.(png|svg|jpg|webp)$', '', img_filename, flags=re.I)
    # 去掉后缀关键词
    base = re.sub(r'\s*(Stratagem Icon Background|Support Render|Primary Render|Secondary Render|Throwable Render|Armor Render|Backpack Support Render|Render)$', '', base, flags=re.I)
    # 标准化比较
    name_norm = normalize(strat_name)
    base_norm = normalize(base)

    if not name_norm or not base_norm:
        return False

    # 完全匹配
    if name_norm == base_norm:
        return True

    # 战备名包含在文件名中（或反之）
    if name_norm in base_norm or base_norm in name_norm:
        return True

    # 提取型号前缀比较（如 EXO-49, MD-6, B-1 等）
    name_prefix = re.match(r'^([A-Z]+[\-/]?[A-Z]*\d+)', strat_name)
    base_prefix = re.match(r'^([A-Z]+[\-/]?[A-Z]*\d+)', base)
    if name_prefix and base_prefix:
        if normalize(name_prefix.group(1)) == normalize(base_prefix.group(1)):
            return True

    return False


def cleanup_report():
    """清理报告中的错误映射"""
    report_path = ROOT / "scripts" / "download_official_images_report.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))

    # 清理战备
    strats = report.get("stratagems", {})
    removed = []
    kept = {}
    for name, img in strats.items():
        if validate_match(name, img):
            kept[name] = img
        else:
            removed.append((name, img))
    report["stratagems"] = kept

    # 清理武器（也检查）
    weapons = report.get("weapons", {})
    w_removed = []
    w_kept = {}
    for name, img in weapons.items():
        if validate_match(name, img):
            w_kept[name] = img
        else:
            w_removed.append((name, img))
    report["weapons"] = w_kept

    # 清理护甲
    armors = report.get("armor", {})
    a_removed = []
    a_kept = {}
    for name, img in armors.items():
        if validate_match(name, img):
            a_kept[name] = img
        else:
            a_removed.append((name, img))
    report["armor"] = a_kept

    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    log("=" * 70)
    log("清理报告结果")
    log("=" * 70)
    log(f"战备: 保留 {len(kept)}, 移除 {len(removed)}")
    for name, img in removed:
        log(f"  ✗ {name} -> {img}")
    log(f"\n武器: 保留 {len(w_kept)}, 移除 {len(w_removed)}")
    for name, img in w_removed:
        log(f"  ✗ {name} -> {img}")
    log(f"\n护甲: 保留 {len(a_kept)}, 移除 {len(a_removed)}")
    for name, img in a_removed:
        log(f"  ✗ {name} -> {img}")

    return report


def api_query(params):
    for attempt in range(3):
        try:
            r = SESSION.get(f"{WIKI_BASE}/api.php", params=params, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            if attempt == 2:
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


def pick_strict_image(images, strat_name):
    """严格匹配：只接受与战备名高度匹配的图片"""
    name_norm = normalize(strat_name)

    # 1. 精确匹配 Stratagem Icon Background SVG
    for img in images:
        if "Stratagem Icon Background" not in img:
            continue
        m = re.match(r'File:(.+?)\s+Stratagem Icon Background\.svg', img, re.I)
        if m:
            img_name = m.group(1)
            if normalize(img_name) == name_norm:
                return img
    # 2. 模糊但严格的 SVG 匹配（文件名包含战备名或战备名包含文件名）
    for img in images:
        if "Stratagem Icon Background" not in img:
            continue
        m = re.match(r'File:(.+?)\s+Stratagem Icon Background\.svg', img, re.I)
        if m:
            img_name = m.group(1)
            img_norm = normalize(img_name)
            if name_norm in img_norm or img_norm in name_norm:
                # 额外检查：至少匹配大部分字符
                if len(min(name_norm, img_norm)) / len(max(name_norm, img_norm)) > 0.5:
                    return img

    # 3. Support Render 严格匹配
    for img in images:
        if "Support_Render" not in img:
            continue
        m = re.match(r'File:(.+?)\s+Support Render\.png', img, re.I)
        if m:
            img_name = m.group(1)
            if normalize(img_name) == name_norm:
                return img
            img_norm = normalize(img_name)
            if name_norm in img_norm or img_norm in name_norm:
                if len(min(name_norm, img_norm)) / len(max(name_norm, img_norm)) > 0.5:
                    return img

    # 4. 任意 Render 严格匹配
    for img in images:
        if "Render" not in img or ".png" not in img:
            continue
        base = re.sub(r'\s*(Support|Primary|Secondary|Throwable|Armor|Backpack)?\s*Render\.png$', '', img.replace('File:', ''), flags=re.I)
        base_norm = normalize(base)
        if base_norm == name_norm:
            return img
        if name_norm in base_norm or base_norm in name_norm:
            if len(min(name_norm, base_norm)) / len(max(name_norm, base_norm)) > 0.5:
                return img

    return None


def redownload_missing(report):
    """重新下载缺失的战备（用严格匹配）"""
    # 需要下载的战备列表
    missing_list = [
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

    log("\n" + "=" * 70)
    log("严格匹配重新下载")
    log("=" * 70)

    success = 0
    for en, zh in missing_list:
        if en in report.get("stratagems", {}):
            continue  # 已有正确映射

        # 尝试页面名变体
        variants = [en]
        if " Exosuit" in en:
            variants.append(en.replace(" Exosuit", ""))
        # 去掉 A/ E/ MD- 等前缀，用后面的名字
        if "/" in en:
            variants.append(en.split("/", 1)[1] if "/" in en else en)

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

        best = pick_strict_image(images, used_name)
        if not best:
            log(f"  ✗ {zh} ({en}) - 无严格匹配图片")
            continue

        info = get_image_info(best)
        if not info or not info["url"]:
            continue

        filename = best.replace("File:", "")
        dest = STRAT_DIR / filename
        ok, msg = download_file(info["url"], dest, min_size=500)
        if ok:
            report.setdefault("stratagems", {})[en] = filename
            success += 1
            log(f"  ✓ {zh} -> {filename}")
        else:
            log(f"  ✗ {zh} - 下载失败: {msg}")
        time.sleep(0.1)

    log(f"\n严格匹配下载完成: {success} 个")
    return report


def main():
    # 1. 清理错误映射
    report = cleanup_report()

    # 2. 重新下载缺失的
    report = redownload_missing(report)

    # 3. 保存报告
    report_path = ROOT / "scripts" / "download_official_images_report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    log(f"\n报告已保存: 武器{len(report.get('weapons',{}))}, 战备{len(report.get('stratagems',{}))}, 护甲{len(report.get('armor',{}))}")


if __name__ == "__main__":
    main()
