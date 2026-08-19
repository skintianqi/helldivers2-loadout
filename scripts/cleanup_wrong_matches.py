#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""清理错误的战备图标匹配 - 验证名称是否真的匹配"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
REPORT = ROOT / "scripts" / "download_official_images_report.json"

def normalize(name):
    """标准化名称：去掉空格、下划线、连字符、斜杠，转小写"""
    return re.sub(r'[\s_\-/]', '', name).lower()

def validate_match(strat_name, filename):
    """验证战备名和文件名是否匹配"""
    # 如果是 Render 图片，更宽松地验证
    if "Render" in filename:
        # Render 图片：检查文件名中是否包含战备名的关键部分
        clean_name = re.sub(r'^[A-Z]/', '', strat_name)
        clean_name = re.sub(r'^(MD|FX|E|A)/', '', clean_name)
        name_parts = [p for p in clean_name.replace('-', ' ').split() if len(p) > 2]
        file_norm = normalize(filename)
        for part in name_parts:
            part_norm = normalize(part)
            if len(part_norm) > 3 and part_norm in file_norm:
                return True
        return False

    # 如果是 SVG 图标，验证名称匹配
    m = re.match(r'(.+?)\s+Stratagem Icon Background\.svg$', filename)
    if m:
        icon_name = m.group(1)
        icon_norm = normalize(icon_name)
        strat_norm = normalize(strat_name)

        # 1. 完全匹配
        if strat_norm == icon_norm:
            return True

        # 2. 去掉各种前缀后匹配
        prefixes_to_strip = [
            r'^[A-Z]/',           # A/ E/ F/ 等
            r'^(MD|FX|E|A)/',     # MD/ FX/ E/ A/
            r'^[A-Z]+-\d+\s',     # M-104, B-100, NUX-223 等
            r'^[A-Z]+-\d+[A-Z]\s', # MD-I4 等
            r'^[A-Z]+/\w+-\d+\s', # A/MG-43 等
            r'^[A-Z]{2,}/',       # EX/ AX/ SH/ 等
        ]
        strat_clean = strat_name
        for pat in prefixes_to_strip:
            strat_clean = re.sub(pat, '', strat_clean).strip()
        strat_clean_norm = normalize(strat_clean)
        if strat_clean_norm == icon_norm:
            return True

        # 3. 去掉后缀
        for suffix in [' Exosuit', ' Armor', ' Pack', ' Backpack']:
            strat_no_suffix = strat_name.replace(suffix, '')
            strat_no_suffix_norm = normalize(strat_no_suffix)
            # 也去掉前缀
            for pat in prefixes_to_strip:
                strat_no_suffix = re.sub(pat, '', strat_no_suffix).strip()
            if normalize(strat_no_suffix) == icon_norm:
                return True

        # 4. 检查 icon_norm 是否是 strat_norm 的后缀（去掉代码前缀后）
        # 例如 "m104incineratorfrv" ends with "incineratorfrv"
        if strat_norm.endswith(icon_norm) and len(icon_norm) > 5:
            return True
        # 反向也检查
        if icon_norm.endswith(strat_norm) and len(strat_norm) > 5:
            return True

        return False

    return True  # 其他类型，保留

# 加载报告
report = json.loads(REPORT.read_text(encoding="utf-8"))
stratagems = report.get("stratagems", {})

print(f"清理前: {len(stratagems)} 条战备")

# 验证每条
cleaned = {}
removed = []
for name, filename in stratagems.items():
    if validate_match(name, filename):
        cleaned[name] = filename
    else:
        removed.append((name, filename))
        print(f"  移除: {name} → {filename}")

report["stratagems"] = cleaned
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"\n清理后: {len(cleaned)} 条战备")
print(f"移除: {len(removed)} 条错误匹配")
