# -*- coding: utf-8 -*-
"""
全面修复 loadout-visual.html 的图片映射。

数据流分析:
  - HTML 从 zh-stats/ 加载数据
  - zh-stats/weapon-武器.json: name=中文, nameEn=英文
  - zh-stats/stratagem-战备.json: name=中文, nameZh=中文(同name)
  - zh-stats/armor-护甲.json: name=中文, nameEn=英文
  - 武器图片查找收到: w.name (中文)
  - 战备图片查找收到: item.nameZh || item.name (中文)
  - 护甲图片查找收到: armor.name (中文)

修复内容:
  1. 用 zh-stats 的中文 name 作为 key，下载报告的官方图片作为 value
  2. 同时保留英文 name 作为 key（兼容）
  3. 修正所有错误映射
  4. 修复护甲数据加载（从 light/medium/heavy 构建 armors 数组）
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
ZH_STATS = ROOT / "zh-stats"
STATS = ROOT / "stats"
REPORT = ROOT / "scripts" / "download_official_images_report.json"
EQUIP_DIR = ROOT / "images" / "equipment"
STRAT_DIR = ROOT / "images" / "stratagems"
HTML = ROOT / "loadout-visual.html"


def load_json(path, encoding="utf-8-sig"):
    with open(path, encoding=encoding) as f:
        return json.load(f)


def file_exists(filename, dirs):
    for d in dirs:
        if (d / filename).exists():
            return True
    return False


def normalize(s):
    return re.sub(r'[\s_\-\—\-\'"/"]+', '', s).lower()


def walk_collect(obj, name_field="name", name_en_field="nameEn"):
    """收集所有带 name 的条目，返回 [{zh, en}] 列表"""
    out = []
    if isinstance(obj, dict):
        if name_field in obj:
            zh = obj.get(name_field, "")
            en = obj.get(name_en_field, "") or obj.get("nameZh", "") or obj.get("name", "")
            out.append({"zh": zh, "en": en, "obj": obj})
        for v in obj.values():
            out.extend(walk_collect(v, name_field, name_en_field))
    elif isinstance(obj, list):
        for x in obj:
            out.extend(walk_collect(x, name_field, name_en_field))
    return out


def main():
    # 1. 加载下载报告
    report = load_json(REPORT, "utf-8")
    rpt_weapons = report.get("weapons", {})
    rpt_strats = report.get("stratagems", {})
    rpt_armor = report.get("armor", {})

    # 构建标准化查找：normalize(en_name) -> image_file
    rpt_w_norm = {}
    for k, v in rpt_weapons.items():
        rpt_w_norm[normalize(k)] = v
    rpt_s_norm = {}
    for k, v in rpt_strats.items():
        rpt_s_norm[normalize(k)] = v
    rpt_a_norm = {}
    for k, v in rpt_armor.items():
        rpt_a_norm[normalize(k)] = v

    # 2. 加载 zh-stats 数据（HTML实际使用的）
    zh_weapons = load_json(ZH_STATS / "weapon-武器.json")
    zh_strats = load_json(ZH_STATS / "stratagem-战备.json")
    zh_armor = load_json(ZH_STATS / "armor-护甲.json")

    # 3. 加载 stats 数据（用于战备的英文映射，因为zh-stats战备没有nameEn）
    stats_strats = load_json(STATS / "stratagem-战备.json")

    # 构建战备 中文->英文 映射（从stats文件）
    strat_zh2en = {}
    def collect_strat_zh2en(obj):
        if isinstance(obj, dict):
            if "name" in obj and "nameZh" in obj:
                strat_zh2en[obj["nameZh"]] = obj["name"]
            for v in obj.values():
                collect_strat_zh2en(v)
        elif isinstance(obj, list):
            for x in obj:
                collect_strat_zh2en(x)
    collect_strat_zh2en(stats_strats)

    # 4. 构建武器映射
    weapon_map = {}  # 中文name -> image_file
    weapon_map_en = {}  # 英文nameEn -> image_file

    w_items = walk_collect(zh_weapons)
    print(f"zh-stats 武器条目: {len(w_items)}")
    w_found = 0
    w_missing = []
    for item in w_items:
        zh = item["zh"]
        en = item["en"]
        # 通过英文名查下载报告
        img = rpt_weapons.get(en) or rpt_w_norm.get(normalize(en))
        if img and file_exists(img, [EQUIP_DIR]):
            weapon_map[zh] = img
            weapon_map_en[en] = img
            w_found += 1
        else:
            w_missing.append((zh, en))

    print(f"武器映射成功: {w_found}/{len(w_items)}, 缺失: {len(w_missing)}")
    for zh, en in w_missing:
        print(f"  缺失: {zh} ({en})")

    # 5. 构建战备映射
    strat_map = {}  # 中文name -> image_file
    strat_map_en = {}  # 英文name -> image_file

    # 子条目过滤
    SUB_KW = ['Round', 'Explosion', 'Shrapnel', 'Status', 'Burning', 'Fire Status',
              'carpet Run', 'Bomb Body', 'Bomblet', 'Salvo', 'Direct Impact',
              'Main Explosion', 'Impact Explosion', 'Selector', 'APHET', 'Flak',
              'Chain Lightning', 'Charge-and-Release', 'Safe Mode', 'Unsafe Mode',
              'DPS', 'Cannon', 'P1', 'P4']

    def is_real_stratagem(en_name):
        for kw in SUB_KW:
            if kw in en_name:
                return False
        if '(' in en_name and ')' in en_name:
            return False
        return True

    s_items = walk_collect(zh_strats)
    print(f"\nzh-stats 战备条目: {len(s_items)}")
    s_found = 0
    s_missing = []
    for item in s_items:
        zh = item["zh"]
        # 从 stats 文件获取英文名
        en = strat_zh2en.get(zh, "")
        if not en:
            # 尝试在obj中找
            en = item.get("en", "")
        if not is_real_stratagem(en or zh):
            continue
        img = rpt_strats.get(en) or rpt_s_norm.get(normalize(en)) if en else None
        if not img:
            # 尝试用中文名的标准化形式查找
            img = rpt_s_norm.get(normalize(zh))
        if img and file_exists(img, [STRAT_DIR, EQUIP_DIR]):
            strat_map[zh] = img
            if en:
                strat_map_en[en] = img
            s_found += 1
        else:
            s_missing.append((zh, en))

    print(f"战备映射成功: {s_found}, 缺失: {len(s_missing)}")
    for zh, en in s_missing:
        print(f"  缺失: {zh} ({en})")

    # 6. 构建护甲映射
    armor_map = {}  # 中文name -> image_file
    armor_map_en = {}  # 英文nameEn -> image_file

    a_items = []
    for atype in ["light", "medium", "heavy"]:
        if atype in zh_armor:
            for item in zh_armor[atype].get("items", []):
                a_items.append(item)
    print(f"\nzh-stats 护甲条目: {len(a_items)}")
    a_found = 0
    a_missing = []
    for item in a_items:
        zh = item.get("name", "")
        en = item.get("nameEn", "")
        img = rpt_armor.get(en) or rpt_a_norm.get(normalize(en))
        if not img:
            img = rpt_weapons.get(en) or rpt_w_norm.get(normalize(en))
        if img and file_exists(img, [EQUIP_DIR]):
            armor_map[zh] = img
            armor_map_en[en] = img
            a_found += 1
        else:
            a_missing.append((zh, en))
    print(f"护甲映射成功: {a_found}/{len(a_items)}, 缺失: {len(a_missing)}")
    for zh, en in a_missing[:15]:
        print(f"  缺失: {zh} ({en})")
    if len(a_missing) > 15:
        print(f"  ... 还有 {len(a_missing)-15} 个")

    # 7. 生成 JavaScript 代码
    def gen_js_map(map_dict, indent="    "):
        lines = []
        for k, v in sorted(map_dict.items()):
            # 转义引号
            k_esc = k.replace("'", "\\'").replace('"', '\\"')
            if v is None:
                lines.append(f"{indent}'{k_esc}': null,")
            else:
                v_esc = v.replace("'", "\\'").replace('"', '\\"')
                lines.append(f"{indent}'{k_esc}': '{v_esc}',")
        return "\n".join(lines)

    # 合并武器和护甲到 weaponImageMap（因为getArmorImagePath使用weaponNameToImage）
    combined_weapon = {}
    combined_weapon.update(weapon_map)
    combined_weapon.update(weapon_map_en)
    combined_weapon.update(armor_map)
    combined_weapon.update(armor_map_en)

    # 战备映射
    combined_strat = {}
    combined_strat.update(strat_map)
    combined_strat.update(strat_map_en)

    weapon_js = gen_js_map(combined_weapon)
    strat_js = gen_js_map(combined_strat)

    # 8. 保存生成的映射
    out = {
        "weaponImageMap_js": weapon_js,
        "stratagemImageMap_js": strat_js,
        "stats": {
            "weapons": len(weapon_map),
            "weapons_en": len(weapon_map_en),
            "stratagems": len(strat_map),
            "stratagems_en": len(strat_map_en),
            "armor": len(armor_map),
            "armor_en": len(armor_map_en),
            "total_weapon_map": len(combined_weapon),
            "total_strat_map": len(combined_strat),
        },
        "missing": {
            "weapons": [(zh, en) for zh, en in w_missing],
            "stratagems": [(zh, en) for zh, en in s_missing],
            "armor": [(zh, en) for zh, en in a_missing],
        }
    }
    out_path = ROOT / "scripts" / "html_image_maps_generated.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\n已生成映射到: {out_path}")
    print(f"统计: {out['stats']}")


if __name__ == "__main__":
    main()
