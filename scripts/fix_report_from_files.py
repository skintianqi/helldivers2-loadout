#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""扫描已下载的文件，更新下载报告"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
EQUIP_DIR = ROOT / "images" / "equipment"
STRAT_DIR = ROOT / "images" / "stratagems"
REPORT = ROOT / "scripts" / "download_official_images_report.json"

# 加载已有报告
report = json.loads(REPORT.read_text(encoding="utf-8"))
print(f"原报告: 武器 {len(report.get('weapons', {}))}, 战备 {len(report.get('stratagems', {}))}, 护甲 {len(report.get('armor', {}))}")

# 1. 扫描 equipment 目录中的 Render 文件（武器和护甲）
for f in EQUIP_DIR.iterdir():
    if not f.is_file():
        continue
    name = f.name
    # 武器 Primary Render
    if "Primary Render" in name:
        # 提取武器名（去掉 " Primary Render.png"）
        weapon_name = re.sub(r'\s+Primary Render\.(png|webp|jpg)$', '', name)
        if weapon_name and weapon_name not in report.get("weapons", {}):
            report["weapons"][weapon_name] = name
            print(f"  + 武器: {weapon_name} → {name}")
    # 武器 Secondary Render
    elif "Secondary Render" in name:
        weapon_name = re.sub(r'\s+Secondary Render\.(png|webp|jpg)$', '', name)
        if weapon_name and weapon_name not in report.get("weapons", {}):
            report["weapons"][weapon_name] = name
            print(f"  + 武器(副): {weapon_name} → {name}")
    # 武器 Throwable Render
    elif "Throwable Render" in name:
        weapon_name = re.sub(r'\s+Throwable Render\.(png|webp|jpg)$', '', name)
        if weapon_name and weapon_name not in report.get("weapons", {}):
            report["weapons"][weapon_name] = name
            print(f"  + 武器(投): {weapon_name} → {name}")
    # 支援武器 Support Render
    elif "Support Render" in name:
        weapon_name = re.sub(r'\s+(Backpack\s+)?Support Render\.(png|webp|jpg)$', '', name)
        if weapon_name and weapon_name not in report.get("stratagems", {}):
            report["stratagems"][weapon_name] = name
            print(f"  + 战备(支援): {weapon_name} → {name}")
    # 武器 Render（通用）
    elif "Render" in name and "Stratagem" not in name:
        weapon_name = re.sub(r'\s+Render\.(png|webp|jpg)$', '', name)
        if weapon_name and weapon_name not in report.get("weapons", {}):
            report["weapons"][weapon_name] = name
            print(f"  + 武器(其他): {weapon_name} → {name}")
    # 护甲 Armor Render
    elif "Armor Render" in name:
        armor_name = re.sub(r'\s+Armor Render\.(png|webp|jpg)$', '', name)
        if armor_name and armor_name not in report.get("armor", {}):
            report["armor"][armor_name] = name
            print(f"  + 护甲: {armor_name} → {name}")

# 2. 扫描 stratagems 目录中的 SVG 文件
for f in STRAT_DIR.iterdir():
    if not f.is_file() or f.suffix != ".svg":
        continue
    name = f.name
    # 战备图标 SVG: "{Name} Stratagem Icon Background.svg"
    m = re.match(r'(.+?)\s+Stratagem Icon Background\.svg$', name)
    if m:
        strat_name = m.group(1)
        if strat_name not in report.get("stratagems", {}):
            report["stratagems"][strat_name] = name
            print(f"  + 战备(SVG): {strat_name} → {name}")

# 3. 扫描 stratagems 目录中的 Support Render 文件
for f in STRAT_DIR.iterdir():
    if not f.is_file():
        continue
    name = f.name
    if "Support Render" in name:
        weapon_name = re.sub(r'\s+(Backpack\s+)?Support Render\.(png|webp|jpg)$', '', name)
        if weapon_name and weapon_name not in report.get("stratagems", {}):
            report["stratagems"][weapon_name] = name
            print(f"  + 战备(支援): {weapon_name} → {name}")

# 保存更新后的报告
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"\n更新后报告: 武器 {len(report.get('weapons', {}))}, 战备 {len(report.get('stratagems', {}))}, 护甲 {len(report.get('armor', {}))}")
