# -*- coding: utf-8 -*-
"""
确保所有映射引用的图片文件都在正确的目录中
对于跨目录引用，复制文件到目标目录
"""
import os
import re
import shutil
from pathlib import Path

BASE_DIR = Path(r"d:\Trae work\超级地球真理部")
HTML_FILE = BASE_DIR / "loadout-visual.html"
EQUIP_DIR = BASE_DIR / "images" / "equipment"
STRAT_DIR = BASE_DIR / "images" / "stratagems"

def parse_map(text, var_name):
    pattern = rf"const\s+{var_name}\s*=\s*\{{(.*?)\n\s*\}}\s*;"
    m = re.search(pattern, text, re.DOTALL)
    if not m:
        return {}
    body = m.group(1)
    result = {}
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith('//'):
            continue
        lm = re.match(r"^'((?:[^'\\]|\\.)*)'\s*:\s*(null|'((?:[^'\\]|\\.)*)')\s*,?\s*$", line)
        if lm:
            key = lm.group(1)
            if lm.group(2) == "null":
                result[key] = None
            else:
                result[key] = lm.group(3)
    return result

html_text = HTML_FILE.read_text(encoding="utf-8")
weapon_map = parse_map(html_text, "weaponImageMap")
stratagem_map = parse_map(html_text, "stratagemImageMap")

equip_files = set(os.listdir(EQUIP_DIR))
strat_files = set(os.listdir(STRAT_DIR))

copies_made = 0

def copy_if_missing(base_name, src_dir, dst_dir, file_set):
    """如果目标目录缺少base_name的webp文件，从源目录复制"""
    global copies_made
    webp_name = f"{base_name}.webp"
    dst_path = dst_dir / webp_name
    if os.path.exists(dst_path) and os.path.getsize(dst_path) > 100:
        return False  # 已存在
    
    # 查找源文件
    src_path = src_dir / webp_name
    if not src_path.exists():
        # 查找其他格式
        for ext in ['png', 'jpg', 'svg']:
            alt = src_dir / f"{base_name}.{ext}"
            if alt.exists():
                # 转换为webp
                try:
                    from PIL import Image
                    img = Image.open(str(alt))
                    if img.mode in ('RGBA', 'LA', 'P'):
                        img = img.convert('RGBA')
                    elif img.mode != 'RGB':
                        img = img.convert('RGB')
                    img.save(str(dst_path), 'WEBP', quality=90)
                    print(f"  转换+复制: {alt.name} -> {webp_name}")
                    copies_made += 1
                    return True
                except Exception as e:
                    print(f"  转换失败: {e}")
                    return False
        return False
    
    # 直接复制
    shutil.copy2(src_path, dst_path)
    print(f"  复制: {webp_name} ({src_dir.name} -> {dst_dir.name})")
    copies_made += 1
    return True

# 1. 确保武器映射的所有文件在equipment/中
print("="*60)
print("步骤1: 确保武器图片在equipment/中")
print("="*60)
for cn, en_base in weapon_map.items():
    if en_base is None:
        continue
    webp_name = f"{en_base}.webp"
    if webp_name not in equip_files:
        # 检查stratagems目录
        if copy_if_missing(en_base, STRAT_DIR, EQUIP_DIR, equip_files):
            equip_files.add(webp_name)
        else:
            print(f"  [MISSING] 武器 [{cn}] -> {en_base} (两个目录都没有)")

# 2. 确保战备映射的所有文件在stratagems/中
print("\n" + "="*60)
print("步骤2: 确保战备图片在stratagems/中")
print("="*60)
for cn, en_base in stratagem_map.items():
    if en_base is None:
        continue
    webp_name = f"{en_base}.webp"
    if webp_name not in strat_files:
        # 检查equipment目录
        if copy_if_missing(en_base, EQUIP_DIR, STRAT_DIR, strat_files):
            strat_files.add(webp_name)
        else:
            print(f"  [MISSING] 战备 [{cn}] -> {en_base} (两个目录都没有)")

# 3. 最终验证
print("\n" + "="*60)
print("最终验证")
print("="*60)

# 重新扫描
equip_files = set(os.listdir(EQUIP_DIR))
strat_files = set(os.listdir(STRAT_DIR))

weapon_missing = []
for cn, en_base in weapon_map.items():
    if en_base is None:
        continue
    webp = f"{en_base}.webp"
    if webp not in equip_files:
        weapon_missing.append((cn, en_base))

strat_missing = []
for cn, en_base in stratagem_map.items():
    if en_base is None:
        continue
    webp = f"{en_base}.webp"
    if webp not in strat_files:
        # 检查equipment作为备选
        if webp not in equip_files:
            strat_missing.append((cn, en_base))

print(f"武器缺失: {len(weapon_missing)}")
if weapon_missing:
    for cn, en in weapon_missing:
        print(f"  [{cn}] -> {en}")

print(f"战备缺失: {len(strat_missing)}")
if strat_missing:
    for cn, en in strat_missing:
        print(f"  [{cn}] -> {en}")

print(f"\n总共复制/转换: {copies_made} 个文件")
print("完成!")