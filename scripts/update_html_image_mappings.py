#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
根据下载报告更新 loadout-visual.html 中的图片映射
1. 读取 download_official_images_report.json
2. 生成新的 weaponImageMap, stratagemImageMap, armorImageMap
3. 替换 HTML 中的旧映射
4. 调整 buildImgPaths 的优先级
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
HTML = ROOT / "loadout-visual.html"
REPORT = ROOT / "scripts" / "download_official_images_report.json"

# 中文名→英文名的映射（从现有的 weaponImageMap 和 stratagemImageMap 中提取）
# 我们需要保留中文键，只更新英文值

def load_report():
    if not REPORT.exists():
        print("ERROR: 下载报告不存在，请先运行 download_all_official_images.py")
        return None
    return json.loads(REPORT.read_text(encoding="utf-8"))


def build_filename_map(report):
    """构建 name→filename 的映射"""
    mapping = {}
    for category in ["weapons", "stratagems", "armor"]:
        for name, filename in report.get(category, {}).items():
            # 去掉文件扩展名，作为映射值
            base = re.sub(r'\.(png|svg|webp|jpg)$', '', filename, flags=re.I)
            mapping[name] = base
    return mapping


def update_weapon_map(html_text, filename_map):
    """更新 weaponImageMap"""
    # 找到 weaponImageMap 块
    pattern = r'(const\s+weaponImageMap\s*=\s*\{)(.*?)(\};)'
    m = re.search(pattern, html_text, re.DOTALL)
    if not m:
        print("WARNING: weaponImageMap not found")
        return html_text

    # 构建新的映射
    # 我们保留原有的中文名键，但更新值为新的文件名（如果有的话）
    old_body = m.group(2)
    new_entries = []
    updated = 0
    kept = 0

    # 解析旧的键值对
    for line in re.finditer(r"'([^']+)':\s*([^,]+?)(?:,|$)", old_body, re.MULTILINE):
        cn_name = line.group(1).strip()
        old_val = line.group(2).strip()
        if old_val == "null":
            new_entries.append((cn_name, None))
            continue

        # 尝试从映射中找到对应的英文名
        # 中文名格式如 "AR-23 解放者" → 需要找到 "AR-23 Liberator"
        # 我们通过代码前缀匹配
        code_match = re.match(r'^([A-Z][A-Z0-9\-/]+)', cn_name)
        if code_match:
            code = code_match.group(1)
            # 在 filename_map 中查找以该代码开头的项
            for en_name, base_name in filename_map.items():
                if en_name.startswith(code):
                    new_entries.append((cn_name, base_name))
                    updated += 1
                    break
            else:
                new_entries.append((cn_name, old_val.strip("'\"")))
                kept += 1
        else:
            new_entries.append((cn_name, old_val.strip("'\"")))
            kept += 1

    # 生成新的映射文本
    lines = []
    for cn, en in new_entries:
        if en is None:
            lines.append(f"    '{cn}': null,")
        else:
            lines.append(f"    '{cn}': '{en}',")

    new_body = "\n" + "\n".join(lines) + "\n  "
    new_block = m.group(1) + new_body + m.group(3)
    html_text = html_text[:m.start()] + new_block + html_text[m.end():]
    print(f"weaponImageMap: updated {updated}, kept {kept}")
    return html_text


def main():
    report = load_report()
    if not report:
        return

    filename_map = build_filename_map(report)
    print(f"Total items in report: {len(filename_map)}")
    print(f"  Weapons: {len(report.get('weapons', {}))}")
    print(f"  Stratagems: {len(report.get('stratagems', {}))}")
    print(f"  Armor: {len(report.get('armor', {}))}")

    # 打印一些样本
    print("\nSample mappings:")
    for name, base in list(filename_map.items())[:10]:
        print(f"  {name} → {base}")

    html_text = HTML.read_text(encoding="utf-8")
    html_text = update_weapon_map(html_text, filename_map)

    # 写回
    HTML.write_text(html_text, encoding="utf-8")
    print(f"\nHTML updated: {HTML}")


if __name__ == "__main__":
    main()
