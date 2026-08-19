#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新 loadout-visual.html:
1. 读取下载报告中的官方图片文件名
2. 更新 weaponImageMap 和 stratagemImageMap，将中文名映射到新的官方文件名
3. 更新 buildImgPaths 函数，支持新的文件命名格式
4. 调整 safeImg 的优先级，让官方 Render/SVG 图片优先加载
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
HTML = ROOT / "loadout-visual.html"
REPORT = ROOT / "scripts" / "download_official_images_report.json"
WEAPONS_JSON = ROOT / "wiki-data" / "weapons.json"
STRATAGEMS_JSON = ROOT / "wiki-data" / "stratagems.json"

# ============================================================
# 1. 加载数据
# ============================================================

def load_report():
    return json.loads(REPORT.read_text(encoding="utf-8"))

def load_name_zh_mapping():
    """从 wiki-data 加载英文→中文名映射"""
    mapping = {}
    # 武器
    wdata = json.loads(WEAPONS_JSON.read_text(encoding="utf-8"))
    for cat in ["primary", "secondary", "throwable"]:
        if cat not in wdata:
            continue
        for wtype, items in wdata[cat].items():
            if not isinstance(items, list):
                continue
            for item in items:
                if isinstance(item, dict):
                    en = item.get("name", "")
                    zh = item.get("nameZh", "")
                    if en and zh:
                        mapping[en] = zh
                        # 也存代码前缀版本
                        code_match = re.match(r'^([A-Z][A-Z0-9\-/\.]+)', en)
                        if code_match:
                            code = code_match.group(1)
                            mapping[code] = zh
    # 战备
    sdata = json.loads(STRATAGEMS_JSON.read_text(encoding="utf-8"))
    for permit_type in ["offensive", "supply", "defensive", "mission"]:
        if permit_type not in sdata:
            continue
        permit_data = sdata[permit_type]
        if isinstance(permit_data, dict):
            for subtype, items in permit_data.items():
                if not isinstance(items, list):
                    continue
                for item in items:
                    if isinstance(item, dict):
                        en = item.get("name", "")
                        zh = item.get("nameZh", "")
                        if en and zh:
                            mapping[en] = zh
    return mapping

# ============================================================
# 2. 构建新的映射表
# ============================================================

def build_new_weapon_map(report, name_zh):
    """构建 中文名→官方文件名 的武器映射"""
    new_map = {}
    for en_name, filename in report.get("weapons", {}).items():
        zh_name = name_zh.get(en_name)
        if zh_name:
            new_map[zh_name] = filename
        # 也用英文名作为key
        new_map[en_name] = filename
    return new_map

def build_new_stratagem_map(report, name_zh):
    """构建 中文名→官方文件名 的战备映射"""
    new_map = {}
    for en_name, filename in report.get("stratagems", {}).items():
        zh_name = name_zh.get(en_name)
        if zh_name:
            new_map[zh_name] = filename
        new_map[en_name] = filename
    return new_map

# ============================================================
# 3. 更新 HTML
# ============================================================

def update_html(html_text, new_weapon_map, new_stratagem_map):
    """更新 HTML 中的映射表和加载逻辑"""

    # --- 3.1 更新 weaponImageMap ---
    # 保留旧的映射中不在新映射中的条目，但更新已有条目
    pattern = r'(const\s+weaponImageMap\s*=\s*\{)(.*?)(\};)'
    m = re.search(pattern, html_text, re.DOTALL)
    if m:
        old_body = m.group(2)
        # 解析旧映射
        old_map = {}
        for line in re.finditer(r"'([^']+)':\s*([^,]+?)(?:,|$)", old_body, re.MULTILINE):
            key = line.group(1).strip()
            val = line.group(2).strip()
            if val == "null":
                old_map[key] = None
            else:
                old_map[key] = val.strip("'\"")

        # 合并：新映射优先
        merged = dict(old_map)  # 先复制旧的
        for k, v in new_weapon_map.items():
            merged[k] = v  # 新映射覆盖

        # 生成新文本
        lines = []
        for k, v in merged.items():
            if v is None:
                lines.append(f"    '{k}': null,")
            else:
                lines.append(f"    '{k}': '{v}',")
        new_body = "\n" + "\n".join(lines) + "\n  "
        html_text = html_text[:m.start()] + m.group(1) + new_body + m.group(3) + html_text[m.end():]
        print(f"weaponImageMap: {len(merged)} entries (was {len(old_map)})")

    # --- 3.2 更新 stratagemImageMap ---
    pattern = r'(const\s+stratagemImageMap\s*=\s*\{)(.*?)(\};)'
    m = re.search(pattern, html_text, re.DOTALL)
    if m:
        old_body = m.group(2)
        old_map = {}
        for line in re.finditer(r"'([^']+)':\s*([^,]+?)(?:,|$)", old_body, re.MULTILINE):
            key = line.group(1).strip()
            val = line.group(2).strip()
            if val == "null":
                old_map[key] = None
            else:
                old_map[key] = val.strip("'\"")

        merged = dict(old_map)
        for k, v in new_stratagem_map.items():
            merged[k] = v

        lines = []
        for k, v in merged.items():
            if v is None:
                lines.append(f"    '{k}': null,")
            else:
                lines.append(f"    '{k}': '{v}',")
        new_body = "\n" + "\n".join(lines) + "\n  "
        html_text = html_text[:m.start()] + m.group(1) + new_body + m.group(3) + html_text[m.end():]
        print(f"stratagemImageMap: {len(merged)} entries (was {len(old_map)})")

    # --- 3.3 更新 buildImgPaths 函数：添加新的官方文件名匹配 ---
    # 在 buildImgPaths 中，添加对 "Primary Render", "Support Render", "Stratagem Icon Background" 的支持

    # 添加 "official_render" 优先级 - 在 sel_equip 之后
    old_priority_section = """    // === 1) 最高优先级：Selenestica 官方游戏截图（equipment目录，规范化小写名） ===
    if (selName) {
      paths['sel_equip_webp'] = `${eqDir}${selName}.webp`;
      paths['sel_equip_png']  = `${eqDir}${selName}.png`;
    }"""

    new_priority_section = """    // === 0) 最高优先级：官方 Wiki 渲染图（Primary Render / Support Render / Armor Render / Throwable Render） ===
    // baseName 可能已经是官方文件名（如 "AR-23 Liberator Primary Render"）
    (function addOfficialRender(bn) {
      const officialExts = ['.webp', '.png', '.jpg'];
      // 直接用 baseName 作为文件名
      for (const ext of officialExts) {
        paths['official_equip_' + ext.slice(1)] = `${eqDir}${bn}${ext}`;
        if (subDir !== 'equipment') {
          paths['official_subdir_' + ext.slice(1)] = `${dir}${bn}${ext}`;
        }
      }
      // 也尝试带下划线版本
      const bnUnder = bn.replace(/ /g, '_');
      if (bnUnder !== bn) {
        for (const ext of officialExts) {
          paths['official_under_equip_' + ext.slice(1)] = `${eqDir}${bnUnder}${ext}`;
        }
      }
    })(String(baseName));

    // === 1) Selenestica 官方游戏截图（equipment目录，规范化小写名） ===
    if (selName) {
      paths['sel_equip_webp'] = `${eqDir}${selName}.webp`;
      paths['sel_equip_png']  = `${eqDir}${selName}.png`;
    }"""

    if old_priority_section in html_text:
        html_text = html_text.replace(old_priority_section, new_priority_section)
        print("buildImgPaths: 已添加官方渲染图优先级")
    else:
        print("WARNING: 未找到 buildImgPaths 的优先级代码段")

    # --- 3.4 更新 safeImg 的 priorityOrder ---
    old_order = """    const priorityOrder = [
      'sel_equip_webp',   // 1. Selenestica官方游戏截图（equipment目录，规范化小写名） - 最高优先级
      'sel_equip_png',
      'code_info_webp',   // 1.5. 型号前缀→实际*Info文件映射（如 GP-20→GP-20_Ultimatum_Info）
      'code_info_png',
      'code_info_subdir_webp',
      'code_info_subdir_png',
      'info_webp',        // 2. 官方wiki Info 卡面风格
      'info_png',
      'xinfo_webp',       // 2.5. 跨目录 equipment/ 下的 {baseName}_Info
      'xinfo_png',
      'webp',             // 3. 原名 webp（可能是系统生成占位图）
      'png',
      'jpg',
      'xdir_webp',        // 4. 跨目录原名 webp
      'xdir_png',
      'svg',              // 5. SVG 线条图 - 最后fallback
      'xdir_svg',
      // 保留旧字段兼容
      'equipment_webp',
      'equipment_png',
      'equipment_jpg',
      'equipment_svg'
    ];"""

    new_order = """    const priorityOrder = [
      // 0. 官方Wiki渲染图 - 最高优先级（Primary Render / Support Render / Armor Render）
      'official_equip_webp',
      'official_equip_png',
      'official_equip_jpg',
      'official_subdir_webp',
      'official_subdir_png',
      'official_subdir_jpg',
      'official_under_equip_webp',
      'official_under_equip_png',
      'official_under_equip_jpg',
      // 1. Selenestica官方游戏截图
      'sel_equip_webp',
      'sel_equip_png',
      // 1.5. 型号前缀→Info文件映射
      'code_info_webp',
      'code_info_png',
      'code_info_subdir_webp',
      'code_info_subdir_png',
      // 2. 官方wiki Info 卡面风格
      'info_webp',
      'info_png',
      'xinfo_webp',
      'xinfo_png',
      // 3. 原名 webp（可能是系统生成占位图）
      'webp',
      'png',
      'jpg',
      'xdir_webp',
      'xdir_png',
      // 4. SVG 图标 - 官方战备SVG图标也是有效图片
      'svg',
      'xdir_svg',
      // 保留旧字段兼容
      'equipment_webp',
      'equipment_png',
      'equipment_jpg',
      'equipment_svg'
    ];"""

    if old_order in html_text:
        html_text = html_text.replace(old_order, new_order)
        print("safeImg priorityOrder: 已更新")
    else:
        print("WARNING: 未找到 safeImg 的 priorityOrder")

    return html_text


def main():
    print("=" * 60)
    print("更新 loadout-visual.html 图片映射")
    print("=" * 60)

    report = load_report()
    name_zh = load_name_zh_mapping()

    print(f"\n报告中: 武器 {len(report.get('weapons', {}))}, 战备 {len(report.get('stratagems', {}))}, 护甲 {len(report.get('armor', {}))}")
    print(f"中文名映射: {len(name_zh)} 条")

    new_weapon_map = build_new_weapon_map(report, name_zh)
    new_stratagem_map = build_new_stratagem_map(report, name_zh)

    print(f"\n新武器映射: {len(new_weapon_map)} 条")
    print(f"新战备映射: {len(new_stratagem_map)} 条")

    # 打印样本
    print("\n武器映射样本:")
    for k, v in list(new_weapon_map.items())[:5]:
        print(f"  {k} → {v}")
    print("\n战备映射样本:")
    for k, v in list(new_stratagem_map.items())[:5]:
        print(f"  {k} → {v}")

    # 读取HTML
    html_text = HTML.read_text(encoding="utf-8")
    original_len = len(html_text)

    # 更新
    html_text = update_html(html_text, new_weapon_map, new_stratagem_map)

    # 写回
    HTML.write_text(html_text, encoding="utf-8")
    print(f"\nHTML 已更新: {original_len} → {len(html_text)} 字节")
    print(f"文件: {HTML}")


if __name__ == "__main__":
    main()
