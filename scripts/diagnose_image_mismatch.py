# -*- coding: utf-8 -*-
"""
诊断图片映射错误：检查loadout-visual.html中所有引用的图片是否实际存在
"""
import os
import re
import json
from pathlib import Path

BASE_DIR = Path(r"d:\Trae work\超级地球真理部")
HTML_FILE = BASE_DIR / "loadout-visual.html"
EQUIP_DIR = BASE_DIR / "images" / "equipment"
STRAT_DIR = BASE_DIR / "images" / "stratagems"
EXTENSIONS = ['webp', 'png', 'jpg', 'svg']

# 收集所有实际存在的文件名（不含路径）
equip_files = set()
for f in os.listdir(EQUIP_DIR):
    equip_files.add(f)

strat_files = set()
for f in os.listdir(STRAT_DIR):
    strat_files.add(f)

print(f"装备目录文件数: {len(equip_files)}")
print(f"战备目录文件数: {len(strat_files)}")

# 从HTML解析映射表
html_text = HTML_FILE.read_text(encoding="utf-8")

def parse_map(text, var_name):
    """解析 JavaScript 映射表"""
    pattern = rf"const\s+{var_name}\s*=\s*\{{(.*?)\n\s*\}}\s*;"
    m = re.search(pattern, text, re.DOTALL)
    if not m:
        print(f"[WARN] 未找到 {var_name}")
        return {}
    body = m.group(1)
    result = {}
    # 逐行解析
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith('//'):
            continue
        # 匹配：'key': value,
        lm = re.match(r"^'((?:[^'\\]|\\.)*)'\s*:\s*(null|'((?:[^'\\]|\\.)*)')\s*,?\s*$", line)
        if lm:
            key = lm.group(1)
            if lm.group(2) == "null":
                result[key] = None
            else:
                result[key] = lm.group(3)
    return result

weapon_map = parse_map(html_text, "weaponImageMap")
stratagem_map = parse_map(html_text, "stratagemImageMap")

print(f"\n武器映射条目数: {len(weapon_map)}")
print(f"战备映射条目数: {len(stratagem_map)}")

def find_file(base_name, directory_files, extensions, preferred_only=False):
    """
    查找文件：返回第一个找到的扩展名
    如果 preferred_only=True，只检查 webp
    """
    # 先按优先级查找
    for ext in extensions:
        fname = f"{base_name}.{ext}"
        if fname in directory_files:
            return ext, fname
    return None, None

# ============ 检查武器映射 ============
print("\n" + "="*60)
print("武器映射检查")
print("="*60)

weapon_missing = []
weapon_wrong_ext = []
weapon_ok = []

for cn_name, en_base in weapon_map.items():
    if en_base is None:
        weapon_missing.append((cn_name, "null mapping"))
        continue
    
    # 检查 equipment 目录
    ext, fname = find_file(en_base, equip_files, EXTENSIONS)
    if ext is None:
        weapon_missing.append((cn_name, en_base))
    elif ext != 'webp':
        weapon_wrong_ext.append((cn_name, en_base, ext, fname))
    else:
        weapon_ok.append((cn_name, en_base, fname))

print(f"正常: {len(weapon_ok)}")
print(f"只有非webp格式: {len(weapon_wrong_ext)}")
print(f"完全缺失: {len(weapon_missing)}")

if weapon_wrong_ext:
    print("\n--- 只有非webp格式的武器（可能导致resolveImgPath返回不存在的路径）---")
    for cn, en, ext, fname in weapon_wrong_ext:
        print(f"  [{cn}] -> {en} (存在: {fname}, 格式: {ext})")

if weapon_missing:
    print("\n--- 完全缺失的武器图片 ---")
    for cn, en in weapon_missing:
        print(f"  [{cn}] -> {en}")

# ============ 检查战备映射 ============
print("\n" + "="*60)
print("战备映射检查")
print("="*60)

strat_missing = []
strat_wrong_ext = []
strat_fallback_needed = []
strat_ok = []

for cn_name, en_base in stratagem_map.items():
    if en_base is None:
        strat_missing.append((cn_name, "null mapping"))
        continue
    
    # 先检查 stratagems 目录
    ext_s, fname_s = find_file(en_base, strat_files, EXTENSIONS)
    
    # 再检查 equipment 目录（fallback）
    ext_e, fname_e = find_file(en_base, equip_files, EXTENSIONS)
    
    if ext_s:
        if ext_s == 'webp':
            strat_ok.append((cn_name, en_base, f"stratagems/{fname_s}"))
        else:
            strat_wrong_ext.append((cn_name, en_base, f"stratagems/{fname_s}", ext_s))
    elif ext_e:
        if ext_e == 'webp':
            strat_ok.append((cn_name, en_base, f"equipment/{fname_e}"))
        else:
            strat_fallback_needed.append((cn_name, en_base, f"equipment/{fname_e}", ext_e))
    else:
        strat_missing.append((cn_name, en_base))

print(f"正常: {len(strat_ok)}")
print(f"战备目录只有非webp: {len(strat_wrong_ext)}")
print(f"仅在equipment目录找到: {len(strat_fallback_needed)}")
print(f"完全缺失: {len(strat_missing)}")

if strat_wrong_ext:
    print("\n--- 战备目录只有非webp格式的条目 ---")
    for cn, en, path, ext in strat_wrong_ext:
        print(f"  [{cn}] -> {en} (存在: {path}, 格式: {ext})")

if strat_fallback_needed:
    print("\n--- 仅在equipment目录找到的战备条目 ---")
    for cn, en, path, ext in strat_fallback_needed:
        print(f"  [{cn}] -> {en} (存在: {path}, 格式: {ext})")

if strat_missing:
    print("\n--- 完全缺失的战备图片 ---")
    for cn, en in strat_missing:
        print(f"  [{cn}] -> {en}")

# ============ 检查护甲图片 ============
print("\n" + "="*60)
print("护甲图片检查")
print("="*60)

# 从 armor-护甲.json 获取护甲代号
armor_file = BASE_DIR / "armor-护甲.json"
if armor_file.exists():
    with open(armor_file, "r", encoding="utf-8-sig") as f:
        armor_data = json.load(f)
    
    armor_missing = []
    armor_ok = []
    
    for armor in armor_data:
        name = armor.get("name", "")
        codename = armor.get("codename", "")
        if codename:
            base = f"{codename}_Info"
            ext, fname = find_file(base, equip_files, EXTENSIONS)
            if ext:
                armor_ok.append((name, codename, fname))
            else:
                # 尝试不带_Info
                ext2, fname2 = find_file(codename, equip_files, EXTENSIONS)
                if ext2:
                    armor_ok.append((name, codename, fname2))
                else:
                    armor_missing.append((name, codename))
    
    print(f"护甲正常: {len(armor_ok)}")
    print(f"护甲缺失: {len(armor_missing)}")
    
    if armor_missing:
        print("\n--- 缺失的护甲图片 ---")
        for name, codename in armor_missing:
            print(f"  [{name}] 代号: {codename}")
else:
    print("护甲数据文件不存在")

# ============ 检查可能的命名不匹配 ============
print("\n" + "="*60)
print("潜在命名不匹配分析")
print("="*60)

# 检查Leveller/Cremator等特殊映射
special_cases = [
    ("Leveller", "equipment"),
    ("Cremator", "equipment"),
    ("Defensive", "equipment"),
    ("Offensive", "equipment"),
    ("Bastion", "equipment"),
    ("Breakthrough", "equipment"),
    ("Lumberer", "equipment"),
    ("Bullet_Storm", "equipment"),
    ("Dog_Breath", "equipment"),
    ("Guard_Dog", "equipment"),
    ("Maxigun", "equipment"),
    ("Hot_Dog", "equipment"),
    ("K-9", "equipment"),
    ("Rover", "equipment"),
    ("Speargun", "equipment"),
    ("Spear", "equipment"),
    ("Reinforce", "equipment"),
    ("Resupply", "equipment"),
    ("Hellpod", "equipment"),
    ("Supply_Drop", "equipment"),
    ("Supply_Pack", "equipment"),
    ("Warp_Pack", "equipment"),
    ("Jump_Pack", "equipment"),
    ("Hover_Pack", "equipment"),
]

for base_name, dir_type in special_cases:
    dir_files = equip_files if dir_type == "equipment" else strat_files
    ext, fname = find_file(base_name, dir_files, EXTENSIONS)
    if ext:
        print(f"  [OK] {base_name} -> {fname} (格式: {ext})")
    else:
        print(f"  [MISSING] {base_name} 在 {dir_type}/ 中不存在")
        # 检查其他目录
        other = strat_files if dir_type == "equipment" else equip_files
        ext2, fname2 = find_file(base_name, other, EXTENSIONS)
        if ext2:
            print(f"         但在另一个目录找到: {fname2}")

print("\n" + "="*60)
print("诊断完成")
print("="*60)