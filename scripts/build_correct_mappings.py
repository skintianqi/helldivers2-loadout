# -*- coding: utf-8 -*-
"""
构建正确的 中文名 -> 官方图片文件名 映射，并检查覆盖率。
数据源：
  stats/weapon-武器.json  -> nameZh / name (英文)
  stats/stratagem-战备.json
  stats/armor-护甲.json
  scripts/download_official_images_report.json -> 英文名 -> 已下载的官方图片文件名
  实际磁盘文件检查
"""
import json
import os
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
STATS = ROOT / "stats"
REPORT = ROOT / "scripts" / "download_official_images_report.json"
EQUIP_DIR = ROOT / "images" / "equipment"
STRAT_DIR = ROOT / "images" / "stratagems"


def load_json(path, encoding="utf-8-sig"):
    with open(path, encoding=encoding) as f:
        return json.load(f)


def walk_collect(obj, category_filter=None):
    """收集所有带 name/nameZh 的条目"""
    out = []
    if isinstance(obj, dict):
        if "name" in obj and "nameZh" in obj:
            out.append({"name": obj["name"], "nameZh": obj["nameZh"]})
        for v in obj.values():
            out.extend(walk_collect(v))
    elif isinstance(obj, list):
        for x in obj:
            out.extend(walk_collect(x))
    return out


def normalize(s):
    """标准化：去空格/标点/大小写"""
    return re.sub(r'[\s_\-\—\-\'"]+', '', s).lower()


def file_exists(filename, dirs):
    """检查文件是否存在于任一目录"""
    for d in dirs:
        if (d / filename).exists():
            return True
    return False


def main():
    # 1. 加载stats
    weapons = walk_collect(load_json(STATS / "weapon-武器.json"))
    strats = walk_collect(load_json(STATS / "stratagem-战备.json"))
    armors = walk_collect(load_json(STATS / "armor-护甲.json"))

    # 过滤掉非武器条目（stratagem文件里有很多弹药/状态条目）
    # 真正的武器：primary/secondary/throwable/support
    real_weapons = [w for w in weapons]
    print(f"武器条目: {len(real_weapons)}")
    print(f"战备条目(含子弹等): {len(strats)}")
    print(f"护甲条目: {len(armors)}")

    # 2. 加载下载报告
    report = load_json(REPORT, encoding="utf-8")
    rpt_weapons = report.get("weapons", {})
    rpt_strats = report.get("stratagems", {})
    rpt_armor = report.get("armor", {})
    print(f"\n下载报告: 武器{len(rpt_weapons)}, 战备{len(rpt_strats)}, 护甲{len(rpt_armor)}")

    # 3. 构建正确映射并检查
    print("\n" + "=" * 70)
    print("武器映射检查 (nameZh -> 官方图片)")
    print("=" * 70)
    weapon_map = {}
    weapon_missing = []
    for w in real_weapons:
        en = w["name"]
        zh = w["nameZh"]
        img = rpt_weapons.get(en)
        if img and file_exists(img, [EQUIP_DIR]):
            weapon_map[zh] = img
        else:
            # 尝试模糊匹配
            found = None
            en_norm = normalize(en)
            for k, v in rpt_weapons.items():
                if normalize(k) == en_norm:
                    if file_exists(v, [EQUIP_DIR]):
                        found = v
                        break
            if found:
                weapon_map[zh] = found
            else:
                weapon_missing.append((zh, en, img))

    print(f"已映射: {len(weapon_map)}, 缺失: {len(weapon_missing)}")
    if weapon_missing:
        print("\n--- 缺失图片的武器 ---")
        for zh, en, img in weapon_missing:
            print(f"  {zh} ({en}) -> report says: {img}")

    print("\n" + "=" * 70)
    print("战备映射检查 (nameZh -> 官方图片)")
    print("=" * 70)
    strat_map = {}
    strat_missing = []
    for s in strats:
        en = s["name"]
        zh = s["nameZh"]
        img = rpt_strats.get(en)
        if img and file_exists(img, [STRAT_DIR, EQUIP_DIR]):
            strat_map[zh] = img
        else:
            # 模糊匹配
            found = None
            en_norm = normalize(en)
            for k, v in rpt_strats.items():
                if normalize(k) == en_norm:
                    if file_exists(v, [STRAT_DIR, EQUIP_DIR]):
                        found = v
                        break
            if found:
                strat_map[zh] = found
            else:
                strat_missing.append((zh, en, img))

    print(f"已映射: {len(strat_map)}, 缺失: {len(strat_missing)}")
    if strat_missing:
        print("\n--- 缺失图片的战备 ---")
        for zh, en, img in strat_missing:
            print(f"  {zh} ({en}) -> report says: {img}")

    print("\n" + "=" * 70)
    print("护甲映射检查 (nameZh -> 官方图片)")
    print("=" * 70)
    armor_map = {}
    armor_missing = []
    for a in armors:
        en = a["name"]
        zh = a["nameZh"]
        img = rpt_armor.get(en) or rpt_weapons.get(en)
        if img and file_exists(img, [EQUIP_DIR]):
            armor_map[zh] = img
        else:
            found = None
            en_norm = normalize(en)
            for k, v in list(rpt_armor.items()) + list(rpt_weapons.items()):
                if normalize(k) == en_norm:
                    if file_exists(v, [EQUIP_DIR]):
                        found = v
                        break
            if found:
                armor_map[zh] = found
            else:
                armor_missing.append((zh, en, img))

    print(f"已映射: {len(armor_map)}, 缺失: {len(armor_missing)}")
    if armor_missing:
        print("\n--- 缺失图片的护甲 ---")
        for zh, en, img in armor_missing[:20]:
            print(f"  {zh} ({en}) -> report says: {img}")

    # 4. 保存正确映射
    out = {
        "weapons": weapon_map,
        "stratagems": strat_map,
        "armor": armor_map,
        "missing": {
            "weapons": [(zh, en) for zh, en, _ in weapon_missing],
            "stratagems": [(zh, en) for zh, en, _ in strat_missing],
            "armor": [(zh, en) for zh, en, _ in armor_missing],
        }
    }
    out_path = ROOT / "scripts" / "correct_image_mappings.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\n已保存正确映射到: {out_path}")


if __name__ == "__main__":
    main()
