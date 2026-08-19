"""
Helldivers 2 Wiki图片批量下载脚本
源1: Selenestica/image-helldivers2 (jsDelivr CDN)
源2: Fandom Wiki CDN (static.wikia.nocookie.net)
"""
import json
import os
import time
import urllib.request
import urllib.error
from pathlib import Path

# === 配置 ===
PROJECT_ROOT = Path(r"d:\Trae work\超级地球真理部")
ZH_STATS_DIR = PROJECT_ROOT / "zh-stats"
IMAGES_DIR = PROJECT_ROOT / "images"
EQUIPMENT_DIR = IMAGES_DIR / "equipment"
STRATAGEMS_DIR = IMAGES_DIR / "stratagems"
REPORT_PATH = IMAGES_DIR / "wiki_download_report.json"

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
TIMEOUT = 15
SLEEP_BETWEEN_REQUESTS = 0.3  # 避免被限流

# 确保目录存在
for d in [EQUIPMENT_DIR, STRATAGEMS_DIR]:
    d.mkdir(parents=True, exist_ok=True)


def load_json(path: Path):
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def name_to_filename_variants(en_name: str, suffix: str = "_Info") -> list[str]:
    """
    根据英文名生成可能的图片文件名变体列表（不含扩展名）
    suffix: _Info 用于武器/手雷等武器卡面图；_Armor_Body用于护甲；无后缀用于战备图标
    """
    base = en_name.strip()
    variants = set()

    # 基础名，空格换下划线
    v1 = base.replace(" ", "_")
    variants.add(v1 + suffix)
    variants.add(v1)  # 不带后缀

    # 特殊字符处理：/ → _，& → _and_，" → 去掉，连字符保留
    cleaned = base.replace("/", "_").replace("&", "_and_").replace('"', "").replace("'", "")
    v2 = cleaned.replace(" ", "_")
    variants.add(v2 + suffix)
    variants.add(v2)

    # 去掉引号版本（例如带引号的解放者）
    v3 = base.replace('"', "").replace("'", "").replace(" ", "_")
    variants.add(v3 + suffix)
    variants.add(v3)

    # 变体：处理武器前缀中的特殊组合
    # 例: AR/GL-21 → AR_GL-21
    if "/" in base:
        v4 = base.replace("/", "_").replace(" ", "_")
        variants.add(v4 + suffix)
        variants.add(v4)

    return list(variants)


def build_download_urls(filename_no_ext: str, prefer_webp: bool = True) -> list[tuple[str, str]]:
    """
    为给定文件名（不含扩展名）构建所有可能的下载源URL
    返回: [(url, 期望的扩展名)]
    优先级: Selenestica webp > Fandom webp > Selenestica png > Fandom png
    """
    urls = []
    extensions = ["webp", "png"] if prefer_webp else ["png", "webp"]

    # === 源1: Selenestica/image-helldivers2 (GitHub via jsDelivr) ===
    # 路径格式1: public/images/xxx.webp
    selenestica_patterns = [
        f"https://cdn.jsdelivr.net/gh/Selenestica/image-helldivers2@main/public/images/{filename_no_ext.lower()}",
        f"https://cdn.jsdelivr.net/gh/Selenestica/image-helldivers2@main/public/images/{filename_no_ext}",
        f"https://cdn.jsdelivr.net/gh/Selenestica/image-helldivers2@main/{filename_no_ext.lower()}",
        f"https://cdn.jsdelivr.net/gh/Selenestica/image-helldivers2@main/{filename_no_ext}",
    ]
    for pat in selenestica_patterns:
        for ext in extensions:
            urls.append((f"{pat}.{ext}", ext))

    # === 源2: Fandom Wiki CDN (static.wikia.nocookie.net) ===
    # 格式: https://static.wikia.nocookie.net/helldivers_gamepedia/images/X/XX/<filename>.png/revision/latest
    # 由于不知道hash路径(X/XX)，先尝试直接 Special:FilePath 直链，再尝试几种常见hash
    fandom_special = f"https://helldivers.fandom.com/wiki/Special:FilePath/{filename_no_ext}"
    for ext in extensions:
        urls.append((f"{fandom_special}.{ext}", ext))

    # Fandom CDN 常见路径 hash 猜测 (根据fandom规则，文件名取前两位字符做路径hash)
    # 例如: AR-23_Liberator_Info.png → a/r/ (不区分大小写的MD5前两位的另一种格式是文件路径的首字母折叠)
    # 实际上 fandom 的路径是：images/{first}/{first+second}/{filename}
    # 我们尝试几种常见的文件名首字母路径
    first = filename_no_ext[0].lower() if filename_no_ext else "a"
    first_two = filename_no_ext[:2].lower() if len(filename_no_ext) >= 2 else first + first
    fandom_cdn_base = "https://static.wikia.nocookie.net/helldivers_gamepedia/images"
    fandom_hash_guesses = [
        f"{first}/{first_two}",
        # 兜底：也可能是 MD5 前两位，但我们无法猜测，放弃
    ]
    for h in fandom_hash_guesses:
        for ext in extensions:
            urls.append((f"{fandom_cdn_base}/{h}/{filename_no_ext}.{ext}/revision/latest", ext))
            # 不带 revision
            urls.append((f"{fandom_cdn_base}/{h}/{filename_no_ext}.{ext}", ext))

    return urls


def download_file(url: str, save_path: Path) -> tuple[bool, str]:
    """下载单个文件，返回 (成功, 消息)"""
    headers = {"User-Agent": USER_AGENT}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            content_type = resp.headers.get("Content-Type", "")
            # 过滤掉HTML页面（Cloudflare验证或404页面返回的html）
            if "html" in content_type.lower():
                return False, f"返回HTML页面 ({content_type})"
            data = resp.read()
            if len(data) < 200:  # 太小的文件通常是错误页
                return False, f"文件过小 ({len(data)} bytes)"
            with open(save_path, "wb") as f:
                f.write(data)
            return True, f"OK ({len(data)} bytes)"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except urllib.error.URLError as e:
        return False, f"URL Error: {e.reason}"
    except Exception as e:
        return False, f"Exception: {e}"


def already_exists(base_name: str, save_dir: Path) -> bool:
    """检查是否已存在该名称的图片（任意格式）"""
    for ext in ["webp", "png", "jpg", "svg", "jpeg"]:
        if (save_dir / f"{base_name}.{ext}").exists():
            return True
    return False


def collect_all_items() -> list[dict]:
    """
    从所有JSON文件中收集所有需要图片的物品
    返回: [{name, nameEn, category, save_dir}]
        category: 'weapon' | 'grenade' | 'stratagem' | 'armor'
    """
    items = []

    # === 1. 武器 ===
    weapons_data = load_json(ZH_STATS_DIR / "weapon-武器.json")
    weapon_categories = [
        ("primary", ["assaultRifle", "marksmanRifle", "submachineGun", "shotgun",
                     "explosiveWeapon", "energyWeapon", "flamethrower",
                     "heavyWeapon", "machineGun"]),
        ("secondary", ["pistol", "machinePistol"]),
        ("grenade", ["grenade"]),
        ("melee", ["melee"]),
    ]
    for cat_type, subcats in weapon_categories:
        group = weapons_data.get(cat_type, {})
        for subcat in subcats:
            for item in group.get(subcat, []):
                name_en = item.get("nameEn") or item.get("name")
                if not name_en:
                    continue
                save_dir = STRATAGEMS_DIR if cat_type == "stratagem" else EQUIPMENT_DIR
                items.append({
                    "name": item.get("name"),
                    "nameEn": name_en,
                    "category": "weapon" if cat_type in ["primary", "secondary"] else cat_type,
                    "save_dir": EQUIPMENT_DIR,
                })

    # === 2. 战备 ===
    strat_data = load_json(ZH_STATS_DIR / "stratagem-战备.json")
    for top_cat, top_val in strat_data.items():
        # top_cat: offensive | defensive | supply | vehicles | exos | boosters?
        if isinstance(top_val, dict):
            for sub_cat, items_list in top_val.items():
                if isinstance(items_list, list):
                    for item in items_list:
                        name_en = item.get("nameEn") or item.get("name")
                        if not name_en:
                            continue
                        # 战备特殊命名：有特定后缀需求
                        items.append({
                            "name": item.get("name") or item.get("nameZh"),
                            "nameEn": name_en,
                            "category": "stratagem",
                            "save_dir": STRATAGEMS_DIR,
                        })

    # === 3. 护甲 ===
    armor_data = load_json(ZH_STATS_DIR / "armor-护甲.json")
    for weight_class, wc_data in armor_data.items():
        if isinstance(wc_data, dict):
            armor_list = wc_data.get("items", [])
            for item in armor_list:
                name_en = item.get("nameEn")
                if not name_en:
                    continue
                items.append({
                    "name": item.get("name"),
                    "nameEn": name_en,
                    "category": "armor",
                    "save_dir": EQUIPMENT_DIR,
                })

    return items


def determine_suffixes(item: dict) -> list[str]:
    """根据物品类型确定要尝试的文件名后缀"""
    cat = item["category"]
    if cat == "armor":
        return ["_Armor_Body", "_Body", "_Armor", ""]
    elif cat == "stratagem":
        return ["", "_Stratagem"]
    else:  # weapon, grenade, melee
        return ["_Info", ""]


def main():
    print("=" * 60)
    print("Helldivers 2 Wiki图片批量下载脚本")
    print("=" * 60)

    all_items = collect_all_items()
    print(f"\n共收集到 {len(all_items)} 个物品需要检查")

    # 统计分类
    cat_count = {}
    for it in all_items:
        cat_count[it["category"]] = cat_count.get(it["category"], 0) + 1
    for k, v in cat_count.items():
        print(f"  - {k}: {v}")

    results = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "summary": {"total": 0, "success": 0, "failed": 0, "skipped": 0},
        "by_category": {},
        "success_items": [],
        "failed_items": [],
        "skipped_items": [],
    }

    success_count = 0
    failed_count = 0
    skipped_count = 0

    for idx, item in enumerate(all_items, 1):
        name = item["name"]
        name_en = item["nameEn"]
        save_dir = item["save_dir"]
        cat = item["category"]

        print(f"\n[{idx}/{len(all_items)}] {cat.upper()}: {name} ({name_en})")

        # 生成可能的文件名变体（带不同后缀）
        suffixes = determine_suffixes(item)
        tried_variants = set()
        downloaded = False
        download_log = []

        for suffix in suffixes:
            filename_variants = name_to_filename_variants(name_en, suffix)
            for fnv in filename_variants:
                if fnv in tried_variants:
                    continue
                tried_variants.add(fnv)

                # 检查是否已有任意扩展名
                if already_exists(fnv, save_dir):
                    print(f"  ↳ 已存在: {fnv} (跳过)")
                    skipped_count += 1
                    results["skipped_items"].append({
                        "name": name, "nameEn": name_en, "category": cat,
                        "filename": fnv, "reason": "Already exists"
                    })
                    downloaded = True  # 算作已处理
                    break

                # 尝试下载
                urls_to_try = build_download_urls(fnv)
                for url, ext in urls_to_try:
                    save_path = save_dir / f"{fnv}.{ext}"
                    ok, msg = download_file(url, save_path)
                    download_log.append({"url": url, "ok": ok, "msg": msg})
                    if ok:
                        print(f"  ✓ 成功: {fnv}.{ext} [{msg}]")
                        success_count += 1
                        results["success_items"].append({
                            "name": name, "nameEn": name_en, "category": cat,
                            "filename": f"{fnv}.{ext}", "url": url, "message": msg
                        })
                        downloaded = True
                        break
                    time.sleep(SLEEP_BETWEEN_REQUESTS)
                if downloaded:
                    break
            if downloaded:
                break

        if not downloaded:
            # 检查是否真的没有跳过（可能因为上面的变体逻辑问题）
            # 再做一次完整检查：任何可能的文件名是否已经存在
            for suffix in suffixes:
                if downloaded:
                    break
                for fnv in name_to_filename_variants(name_en, suffix):
                    if already_exists(fnv, save_dir):
                        skipped_count += 1
                        results["skipped_items"].append({
                            "name": name, "nameEn": name_en, "category": cat,
                            "filename": fnv, "reason": "Already exists (catch-up check)"
                        })
                        downloaded = True
                        break

        if not downloaded:
            print(f"  ✗ 失败: 所有URL均无法下载")
            failed_count += 1
            results["failed_items"].append({
                "name": name, "nameEn": name_en, "category": cat,
                "attempted_variants": list(tried_variants)[:10],
                "last_attempts": download_log[-5:] if download_log else []
            })

        time.sleep(SLEEP_BETWEEN_REQUESTS)

    # 汇总
    results["summary"]["total"] = len(all_items)
    results["summary"]["success"] = success_count
    results["summary"]["failed"] = failed_count
    results["summary"]["skipped"] = skipped_count

    # 分类统计
    for it in results["success_items"]:
        c = it["category"]
        results["by_category"].setdefault(c, {"success": 0, "failed": 0, "skipped": 0})
        results["by_category"][c]["success"] += 1
    for it in results["failed_items"]:
        c = it["category"]
        results["by_category"].setdefault(c, {"success": 0, "failed": 0, "skipped": 0})
        results["by_category"][c]["failed"] += 1
    for it in results["skipped_items"]:
        c = it["category"]
        results["by_category"].setdefault(c, {"success": 0, "failed": 0, "skipped": 0})
        results["by_category"][c]["skipped"] += 1

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print("\n" + "=" * 60)
    print("下载完成!")
    print(f"  总数:    {results['summary']['total']}")
    print(f"  成功:    {results['summary']['success']}")
    print(f"  失败:    {results['summary']['failed']}")
    print(f"  跳过:    {results['summary']['skipped']}")
    print(f"\n报告已保存: {REPORT_PATH}")
    print("=" * 60)


if __name__ == "__main__":
    main()
