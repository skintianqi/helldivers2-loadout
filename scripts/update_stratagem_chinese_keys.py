#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新 stratagemImageMap 中中文键的值：
通过标准化旧英文名→新英文名匹配，更新中文键指向新的官方文件名
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
HTML = ROOT / "loadout-visual.html"
REPORT = ROOT / "scripts" / "download_official_images_report.json"

def load_report():
    return json.loads(REPORT.read_text(encoding="utf-8"))

def normalize_name(name):
    """标准化名称：去掉空格、下划线、连字符，转小写"""
    return re.sub(r'[\s_\-]', '', name).lower()

def build_normalized_to_filename(report):
    """构建 标准化名→官方文件名 的映射"""
    mapping = {}
    for en_name, filename in report.get("stratagems", {}).items():
        norm = normalize_name(en_name)
        mapping[norm] = filename
    return mapping

def update_stratagem_map(html_text, norm_to_filename):
    """更新 stratagemImageMap"""
    pattern = r'(const\s+stratagemImageMap\s*=\s*\{)(.*?)(\};)'
    m = re.search(pattern, html_text, re.DOTALL)
    if not m:
        print("WARNING: stratagemImageMap not found")
        return html_text, 0

    old_body = m.group(2)
    updated_count = 0
    unchanged_count = 0
    null_count = 0
    lines = []

    for line in re.finditer(r"'([^']+)':\s*([^,]+?)(?:,|$)", old_body, re.MULTILINE):
        key = line.group(1).strip()
        val = line.group(2).strip()

        if val == "null":
            lines.append(f"    '{key}': null,")
            null_count += 1
            continue

        old_val = val.strip("'\"")

        # 标准化旧的英文文件名，尝试匹配新的官方文件名
        norm = normalize_name(old_val)

        if norm in norm_to_filename:
            new_val = norm_to_filename[norm]
            if new_val != old_val:
                lines.append(f"    '{key}': '{new_val}',")
                updated_count += 1
                continue

        lines.append(f"    '{key}': '{old_val}',")
        unchanged_count += 1

    new_body = "\n" + "\n".join(lines) + "\n  "
    html_text = html_text[:m.start()] + m.group(1) + new_body + m.group(3) + html_text[m.end():]
    print(f"  更新: {updated_count}, 未变: {unchanged_count}, null: {null_count}")
    return html_text, updated_count


def main():
    print("=" * 60)
    print("更新战备映射：通过标准化名匹配")
    print("=" * 60)

    report = load_report()
    norm_to_filename = build_normalized_to_filename(report)
    print(f"标准化→文件名映射: {len(norm_to_filename)} 条")

    # 打印样本
    for k, v in list(norm_to_filename.items())[:10]:
        print(f"  {k} → {v}")

    html_text = HTML.read_text(encoding="utf-8")
    html_text, count = update_stratagem_map(html_text, norm_to_filename)
    print(f"\nstratagemImageMap: 更新了 {count} 条中文键")

    HTML.write_text(html_text, encoding="utf-8")
    print(f"HTML 已更新: {HTML}")


if __name__ == "__main__":
    main()
