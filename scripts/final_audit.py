# -*- coding: utf-8 -*-
"""
最终图片覆盖率审计：统计已下载的官方图片数量和映射覆盖率。
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
EQUIP_DIR = ROOT / "images" / "equipment"
STRAT_DIR = ROOT / "images" / "stratagems"
REPORT = ROOT / "scripts" / "download_official_images_report.json"


def load_json(path, encoding="utf-8-sig"):
    with open(path, encoding=encoding) as f:
        return json.load(f)


def file_exists(filename, dirs):
    for d in dirs:
        if (d / filename).exists():
            return True
    return False


def main():
    # 加载报告
    report = load_json(REPORT, "utf-8")
    rpt_weapons = report.get("weapons", {})
    rpt_strats = report.get("stratagems", {})
    rpt_armor = report.get("armor", {})

    # 验证文件存在
    w_ok = sum(1 for v in rpt_weapons.values() if file_exists(v, [EQUIP_DIR]))
    s_ok = sum(1 for v in rpt_strats.values() if file_exists(v, [STRAT_DIR, EQUIP_DIR]))
    a_ok = sum(1 for v in rpt_armor.values() if file_exists(v, [EQUIP_DIR]))

    print("=" * 60)
    print("官方图片下载覆盖率")
    print("=" * 60)
    print(f"武器: {w_ok}/{len(rpt_weapons)} 图片存在")
    print(f"战备: {s_ok}/{len(rpt_strats)} 图片存在")
    print(f"护甲: {a_ok}/{len(rpt_armor)} 图片存在")
    print(f"总计: {w_ok + s_ok + a_ok} 张官方图片")

    # 统计磁盘文件
    equip_files = [f for f in EQUIP_DIR.iterdir() if f.is_file()]
    strat_files = [f for f in STRAT_DIR.iterdir() if f.is_file()]

    # 按类型统计
    render_files = [f for f in equip_files if "Render" in f.name and f.suffix == ".png"]
    armor_files = [f for f in equip_files if "Armor" in f.name and f.suffix == ".png"]
    svg_strat_files = [f for f in strat_files if "Stratagem Icon Background" in f.name and f.suffix == ".svg"]
    svg_line_files = [f for f in strat_files if "Stratagem Icon Background" not in f.name and f.suffix == ".svg"]

    print(f"\n--- 磁盘文件统计 ---")
    print(f"equipment/ 总文件: {len(equip_files)}")
    print(f"  武器渲染图 (Render.png): {len(render_files)}")
    print(f"  护甲图 (Armor*.png): {len(armor_files)}")
    print(f"stratagems/ 总文件: {len(strat_files)}")
    print(f"  官方战备SVG图标: {len(svg_strat_files)}")
    print(f"  非官方SVG线条图: {len(svg_line_files)}")

    # HTML映射统计
    html = (ROOT / "loadout-visual.html").read_text(encoding="utf-8")
    # 统计weaponImageMap条目数
    w_map = re.search(r"const weaponImageMap = \{(.+?)\n  \};", html, re.DOTALL)
    s_map = re.search(r"const stratagemImageMap = \{(.+?)\n  \};", html, re.DOTALL)
    w_entries = len(re.findall(r"':\s*'", w_map.group(1) if w_map else ""))
    s_entries = len(re.findall(r"':\s*'", s_map.group(1) if s_map else ""))

    print(f"\n--- HTML映射统计 ---")
    print(f"weaponImageMap: {w_entries} 条映射（含武器+护甲+别名）")
    print(f"stratagemImageMap: {s_entries} 条映射（含中英文+别名）")

    # 检查是否还有非官方SVG线条图被引用
    # 统计HTML中引用SVG的数量
    svg_refs = re.findall(r"'[^']+':\s*'([^']+\.svg)'", html)
    official_svg = [s for s in svg_refs if "Stratagem Icon Background" in s]
    non_official_svg = [s for s in svg_refs if "Stratagem Icon Background" not in s]

    print(f"\n--- HTML中SVG引用 ---")
    print(f"官方战备SVG: {len(official_svg)}")
    print(f"非官方SVG: {len(non_official_svg)}")
    if non_official_svg:
        print("  非官方SVG文件:")
        for s in non_official_svg:
            print(f"    {s}")

    print("\n" + "=" * 60)
    print("审计完成")
    print("=" * 60)


if __name__ == "__main__":
    main()
