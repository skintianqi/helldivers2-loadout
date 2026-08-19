#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
综合图片审计脚本
1) 扫描 images/equipment 和 images/stratagems 目录，分类每种图片
2) 解析 loadout-visual.html 中的 weaponImageMap 和 stratagemImageMap
3) 验证每个映射对应什么类型的图片（官方/系统占位/SVG线条）
4) 标记可能不匹配游戏内的映射（同代码不同名等）
"""
import os
import re
import json
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
EQUIP_DIR = ROOT / "images" / "equipment"
STRAT_DIR = ROOT / "images" / "stratagems"
HTML = ROOT / "loadout-visual.html"


def categorize_file(file: Path):
    """分类图片文件"""
    name = file.name
    stem = file.stem
    ext = file.suffix.lower()
    size_kb = file.stat().st_size / 1024

    info = {
        "name": name,
        "stem": stem,
        "ext": ext,
        "size_kb": round(size_kb, 1),
    }

    # SVG 都是线条图，非官方
    if ext == ".svg":
        info["type"] = "svg_line"
        info["official"] = False
        return info

    # Info 卡面风格（wiki.gg 风格）
    if stem.endswith("_Info"):
        # 通过大小判断：>10KB 是真实卡面，<5KB 可能是占位
        if size_kb < 5:
            info["type"] = "info_placeholder"
            info["official"] = "uncertain"
        else:
            info["type"] = "info_card"
            info["official"] = True
        return info

    # Selenestica 风格（小写、无特殊字符）
    if re.fullmatch(r"[a-z0-9]+", stem):
        # Selenestica 命名风格
        if size_kb < 3:
            info["type"] = "sel_small_icon"
            info["official"] = "uncertain"
        else:
            info["type"] = "selenestica"
            info["official"] = True
        return info

    # 含空格/下划线/连字符的标准命名
    if size_kb < 5:
        info["type"] = "small_placeholder"
        info["official"] = False
    else:
        info["type"] = "named_image"
        info["official"] = "uncertain"
    return info


def scan_dir(d: Path):
    files = {}
    for f in d.iterdir():
        if f.is_file():
            files[f.name] = categorize_file(f)
    return files


def parse_image_map(html_text: str, map_name: str):
    """从 HTML 中提取 const xxxMap = { ... }; 字典"""
    # 找到 const weaponImageMap = {  ...  };
    pattern = rf"const\s+{map_name}\s*=\s*\{{(.*?)\}}\s*;"
    m = re.search(pattern, html_text, re.DOTALL)
    if not m:
        return {}
    body = m.group(1)
    result = {}
    # 匹配 'key': value,
    for line in re.finditer(r"'([^']+)':\s*([^,]+?)(?:,|$)", body, re.MULTILINE):
        key = line.group(1).strip()
        val = line.group(2).strip()
        if val == "null":
            result[key] = None
        else:
            # 去掉引号
            val = val.strip("'\"")
            result[key] = val
    return result


def find_files_for_mapping(map_value: str, equip_files: dict, strat_files: dict):
    """根据映射值，找出实际会命中的文件"""
    if not map_value:
        return {"official_hit": False, "files": [], "kinds": []}

    candidates = []
    # 1) Selenestica 风格（去特殊字符小写）
    sel_name = re.sub(r"[^A-Za-z0-9]", "", map_value).lower()
    for ext in [".webp", ".png"]:
        fname = f"{sel_name}{ext}"
        if fname in equip_files:
            candidates.append(("selenestica", fname, equip_files[fname]))

    # 2) 直接名称带 _Info 后缀
    if not map_value.endswith("_Info"):
        info_name = f"{map_value}_Info"
    else:
        info_name = map_value
    for ext in [".webp", ".png"]:
        fname = f"{info_name}{ext}"
        if fname in equip_files:
            candidates.append(("info_card", fname, equip_files[fname]))
        if fname in strat_files:
            candidates.append(("info_card_strat", fname, strat_files[fname]))

    # 3) 直接原名
    for ext in [".webp", ".png", ".jpg"]:
        fname = f"{map_value}{ext}"
        if fname in equip_files:
            candidates.append(("named_equip", fname, equip_files[fname]))
        if fname in strat_files:
            candidates.append(("named_strat", fname, strat_files[fname]))

    # 4) SVG 线条图
    for ext in [".svg"]:
        fname = f"{map_value}{ext}"
        if fname in strat_files:
            candidates.append(("svg_line", fname, strat_files[fname]))
        if fname in equip_files:
            candidates.append(("svg_line_equip", fname, equip_files[fname]))

    return {
        "official_hit": any(c[2].get("official") is True for c in candidates),
        "files": [(c[0], c[1], c[2]["type"]) for c in candidates],
        "kinds": list(set(c[2]["type"] for c in candidates)),
    }


def main():
    print("=" * 70)
    print("综合图片审计")
    print("=" * 70)

    equip_files = scan_dir(EQUIP_DIR)
    strat_files = scan_dir(STRAT_DIR)

    # 统计设备目录
    print(f"\n[设备目录] 总文件数: {len(equip_files)}")
    equip_kind_count = {}
    for f in equip_files.values():
        equip_kind_count[f["type"]] = equip_kind_count.get(f["type"], 0) + 1
    for k, v in sorted(equip_kind_count.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")

    print(f"\n[战备目录] 总文件数: {len(strat_files)}")
    strat_kind_count = {}
    for f in strat_files.values():
        strat_kind_count[f["type"]] = strat_kind_count.get(f["type"], 0) + 1
    for k, v in sorted(strat_kind_count.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")

    # 解析 HTML 映射
    html_text = HTML.read_text(encoding="utf-8")
    weapon_map = parse_image_map(html_text, "weaponImageMap")
    strat_map = parse_image_map(html_text, "stratagemImageMap")

    print(f"\n[映射表] weaponImageMap 条目数: {len(weapon_map)}")
    print(f"[映射表] stratagemImageMap 条目数: {len(strat_map)}")

    # 审计每个映射
    print("\n" + "=" * 70)
    print("武器映射审计 - 仅展示问题项")
    print("=" * 70)
    weapon_issues = []
    for cn, en in weapon_map.items():
        info = find_files_for_mapping(en, equip_files, strat_files)
        if not info["official_hit"]:
            weapon_issues.append((cn, en, info))

    print(f"\n武器映射问题总数: {len(weapon_issues)}/{len(weapon_map)}")
    for i, (cn, en, info) in enumerate(weapon_issues[:30]):
        print(f"\n  [{i+1}] CN: {cn}")
        print(f"      EN: {en}")
        if info["files"]:
            for kind, fname, ftype in info["files"]:
                print(f"      -> [{kind}] {fname} ({ftype})")
        else:
            print(f"      !! 无任何文件命中")

    print("\n" + "=" * 70)
    print("战备映射审计 - 仅展示问题项")
    print("=" * 70)
    strat_issues = []
    for cn, en in strat_map.items():
        info = find_files_for_mapping(en, equip_files, strat_files)
        if not info["official_hit"]:
            strat_issues.append((cn, en, info))

    print(f"\n战备映射问题总数: {len(strat_issues)}/{len(strat_map)}")
    for i, (cn, en, info) in enumerate(strat_issues[:50]):
        print(f"\n  [{i+1}] CN: {cn}")
        print(f"      EN: {en}")
        if info["files"]:
            for kind, fname, ftype in info["files"]:
                print(f"      -> [{kind}] {fname} ({ftype})")
        else:
            print(f"      !! 无任何文件命中")

    # 写入详细报告
    report = {
        "equipment_files": equip_files,
        "stratagem_files": strat_files,
        "weapon_issues": [
            {"cn": cn, "en": en, "info": {"files": info["files"], "kinds": info["kinds"]}}
            for cn, en, info in weapon_issues
        ],
        "stratagem_issues": [
            {"cn": cn, "en": en, "info": {"files": info["files"], "kinds": info["kinds"]}}
            for cn, en, info in strat_issues
        ],
    }
    out = ROOT / "scripts" / "audit_report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n详细报告已写入: {out}")


if __name__ == "__main__":
    main()
