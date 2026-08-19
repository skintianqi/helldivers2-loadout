#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新 loadout-visual.html 中已有映射表的值：
通过武器/战备代码前缀匹配中文名→更新为官方文件名
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
HTML = ROOT / "loadout-visual.html"
REPORT = ROOT / "scripts" / "download_official_images_report.json"

def load_report():
    return json.loads(REPORT.read_text(encoding="utf-8"))

def extract_code(name):
    """从名称中提取代码前缀，如 'AR-23 Liberator' → 'AR-23'"""
    m = re.match(r'^([A-Z][A-Z0-9\-/\.]+\d?)', name)
    if m:
        return m.group(1)
    return None

def normalize_code(code):
    """标准化代码：去掉 - 和 _ 的差异"""
    return code.replace('-', '').replace('_', '').replace('/', '').replace('.', '').upper()

def build_code_to_filename(report):
    """构建 代码标准化→官方文件名 的映射"""
    mapping = {}
    for category in ["weapons", "stratagems", "armor"]:
        for en_name, filename in report.get(category, {}).items():
            code = extract_code(en_name)
            if code:
                norm = normalize_code(code)
                mapping[norm] = filename
    return mapping

def update_map_values(html_text, map_name, code_to_filename):
    """更新映射表中已有条目的值"""
    pattern = rf'(const\s+{map_name}\s*=\s*\{{)(.*?)(\}};)'
    m = re.search(pattern, html_text, re.DOTALL)
    if not m:
        print(f"WARNING: {map_name} not found")
        return html_text, 0

    old_body = m.group(2)
    updated_count = 0
    lines = []

    for line in re.finditer(r"'([^']+)':\s*([^,]+?)(?:,|$)", old_body, re.MULTILINE):
        key = line.group(1).strip()
        val = line.group(2).strip()

        if val == "null":
            # 尝试用代码匹配来填充 null 条目
            code = extract_code(key)
            if code:
                norm = normalize_code(code)
                if norm in code_to_filename:
                    new_val = code_to_filename[norm]
                    lines.append(f"    '{key}': '{new_val}',")
                    updated_count += 1
                    continue
            lines.append(f"    '{key}': null,")
        else:
            old_val = val.strip("'\"")
            # 尝试用代码匹配来更新已有条目
            code = extract_code(key)
            if code:
                norm = normalize_code(code)
                if norm in code_to_filename:
                    new_val = code_to_filename[norm]
                    if new_val != old_val:
                        lines.append(f"    '{key}': '{new_val}',")
                        updated_count += 1
                        continue
            lines.append(f"    '{key}': '{old_val}',")

    new_body = "\n" + "\n".join(lines) + "\n  "
    html_text = html_text[:m.start()] + m.group(1) + new_body + m.group(3) + html_text[m.end():]
    return html_text, updated_count


def main():
    print("=" * 60)
    print("更新映射表值：通过代码前缀匹配")
    print("=" * 60)

    report = load_report()
    code_to_filename = build_code_to_filename(report)
    print(f"代码→文件名映射: {len(code_to_filename)} 条")

    # 打印样本
    for k, v in list(code_to_filename.items())[:10]:
        print(f"  {k} → {v}")

    html_text = HTML.read_text(encoding="utf-8")

    html_text, w_count = update_map_values(html_text, "weaponImageMap", code_to_filename)
    print(f"\nweaponImageMap: 更新了 {w_count} 条")

    html_text, s_count = update_map_values(html_text, "stratagemImageMap", code_to_filename)
    print(f"stratagemImageMap: 更新了 {s_count} 条")

    HTML.write_text(html_text, encoding="utf-8")
    print(f"\nHTML 已更新: {HTML}")


if __name__ == "__main__":
    main()
