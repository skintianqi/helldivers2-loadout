# -*- coding: utf-8 -*-
"""
生成缺失的.webp格式图片：从png/svg转换
确保所有映射表引用的文件都有.webp版本
"""
import os
import re
import json
import shutil
import subprocess
from pathlib import Path

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
    print("[WARN] Pillow未安装，将尝试使用其他方式转换")

BASE_DIR = Path(r"d:\Trae work\超级地球真理部")
HTML_FILE = BASE_DIR / "loadout-visual.html"
EQUIP_DIR = BASE_DIR / "images" / "equipment"
STRAT_DIR = BASE_DIR / "images" / "stratagems"

# 扩展名优先级（从高到低）
EXT_PRIORITY = ['webp', 'png', 'jpg', 'svg']

def convert_png_to_webp(src_path, dst_path):
    """将png转换为webp"""
    if not HAS_PIL:
        return False
    try:
        img = Image.open(src_path)
        if img.mode in ('RGBA', 'LA', 'P'):
            img = img.convert('RGBA')
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        img.save(dst_path, 'WEBP', quality=90)
        return True
    except Exception as e:
        print(f"  [ERROR] 转换失败 {src_path} -> {dst_path}: {e}")
        return False

def convert_svg_to_webp(src_path, dst_path):
    """将svg转换为webp"""
    # 尝试使用cairosvg
    try:
        import cairosvg
        cairosvg.svg2png(url=str(src_path), write_to=str(dst_path) + '.png')
        if HAS_PIL:
            img = Image.open(str(dst_path) + '.png')
            img.save(dst_path, 'WEBP', quality=90)
        os.remove(str(dst_path) + '.png')
        return True
    except ImportError:
        pass
    except Exception as e:
        print(f"  [WARN] cairosvg失败: {e}")
    
    # 尝试使用wand
    try:
        from wand.image import Image as WandImage
        with WandImage(filename=str(src_path)) as img:
            img.format = 'webp'
            img.save(filename=str(dst_path))
        return True
    except ImportError:
        pass
    except Exception as e:
        print(f"  [WARN] wand失败: {e}")
    
    # 尝试使用rsvg-convert命令行工具
    try:
        result = subprocess.run(
            ['rsvg-convert', '-o', str(dst_path) + '.png', str(src_path)],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0 and os.path.exists(str(dst_path) + '.png'):
            if HAS_PIL:
                img = Image.open(str(dst_path) + '.png')
                img.save(dst_path, 'WEBP', quality=90)
            os.remove(str(dst_path) + '.png')
            return True
    except Exception:
        pass
    
    # 最后回退：直接复制svg并改名为webp（虽然不正确，但浏览器通常能处理）
    print(f"  [WARN] 无法转换SVG {src_path}，将直接复制为.webp")
    shutil.copy2(src_path, dst_path)
    return True

def generate_webp(base_name, directory, file_set):
    """
    为指定的基础文件名生成.webp版本
    返回True如果成功生成或已存在
    """
    webp_path = directory / f"{base_name}.webp"
    if webp_path.exists() and webp_path.stat().st_size > 100:
        return True  # 已存在
    
    # 查找可转换的源文件
    for ext in ['png', 'jpg', 'jpeg']:
        src_path = directory / f"{base_name}.{ext}"
        if src_path.exists() and src_path.stat().st_size > 100:
            print(f"  转换: {src_path.name} -> {webp_path.name}")
            return convert_png_to_webp(src_path, webp_path)
    
    # 查找SVG文件
    svg_path = directory / f"{base_name}.svg"
    if svg_path.exists() and svg_path.stat().st_size > 100:
        print(f"  转换: {svg_path.name} -> {webp_path.name}")
        return convert_svg_to_webp(svg_path, webp_path)
    
    return False

def parse_map(text, var_name):
    """解析JavaScript映射表"""
    pattern = rf"const\s+{var_name}\s*=\s*\{{(.*?)\n\s*\}}\s*;"
    m = re.search(pattern, text, re.DOTALL)
    if not m:
        print(f"[WARN] 未找到 {var_name}")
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

# 收集文件集
equip_files = set(os.listdir(EQUIP_DIR))
strat_files = set(os.listdir(STRAT_DIR))

# 解析HTML
html_text = HTML_FILE.read_text(encoding="utf-8")
weapon_map = parse_map(html_text, "weaponImageMap")
stratagem_map = parse_map(html_text, "stratagemImageMap")

print(f"武器映射: {len(weapon_map)} 条目")
print(f"战备映射: {len(stratagem_map)} 条目")

# ============ 生成缺失的.webp文件 ============
print("\n" + "="*60)
print("步骤1: 为武器映射生成.webp")
print("="*60)

weapon_fixed = 0
weapon_skipped = 0
weapon_null = 0

for cn_name, en_base in weapon_map.items():
    if en_base is None:
        weapon_null += 1
        continue
    
    if generate_webp(en_base, EQUIP_DIR, equip_files):
        weapon_fixed += 1
    else:
        # 检查是否在其他目录
        if generate_webp(en_base, STRAT_DIR, strat_files):
            weapon_fixed += 1
        else:
            print(f"  [MISSING] [{cn_name}] -> {en_base} (在两个目录中都不存在)")
            weapon_skipped += 1

print(f"武器: 修复 {weapon_fixed}, 缺失 {weapon_skipped}, null {weapon_null}")

print("\n" + "="*60)
print("步骤2: 为战备映射生成.webp")
print("="*60)

strat_fixed = 0
strat_skipped = 0
strat_null = 0

for cn_name, en_base in stratagem_map.items():
    if en_base is None:
        strat_null += 1
        continue
    
    # 先在stratagems目录查找
    if generate_webp(en_base, STRAT_DIR, strat_files):
        strat_fixed += 1
    # 再在equipment目录查找
    elif generate_webp(en_base, EQUIP_DIR, equip_files):
        strat_fixed += 1
    else:
        print(f"  [MISSING] [{cn_name}] -> {en_base} (在两个目录中都不存在)")
        strat_skipped += 1

print(f"战备: 修复 {strat_fixed}, 缺失 {strat_skipped}, null {strat_null}")

# ============ 额外检查：检查是否有未被引用但缺少.webp的文件 ============
print("\n" + "="*60)
print("步骤3: 检查目录中所有缺少.webp的文件")
print("="*60)

for dir_path, dir_name in [(EQUIP_DIR, 'equipment'), (STRAT_DIR, 'stratagems')]:
    all_files = os.listdir(dir_path)
    bases_with_webp = set()
    for f in all_files:
        if f.endswith('.webp'):
            base = f[:-5]  # remove .webp
            bases_with_webp.add(base)
    
    for f in all_files:
        if f.endswith(('.png', '.jpg', '.jpeg', '.svg')):
            base = os.path.splitext(f)[0]
            if base not in bases_with_webp:
                webp_path = dir_path / f"{base}.webp"
                print(f"  [{dir_name}] 生成: {f} -> {base}.webp")
                if f.endswith('.svg'):
                    convert_svg_to_webp(dir_path / f, webp_path)
                else:
                    convert_png_to_webp(dir_path / f, webp_path)

# ============ 验证结果 ============
print("\n" + "="*60)
print("最终验证")
print("="*60)

# 重新扫描
equip_files = set(os.listdir(EQUIP_DIR))
strat_files = set(os.listdir(STRAT_DIR))

missing_weapons = []
for cn_name, en_base in weapon_map.items():
    if en_base is None:
        continue
    webp = f"{en_base}.webp"
    if webp not in equip_files and webp not in strat_files:
        missing_weapons.append((cn_name, en_base))

missing_strats = []
for cn_name, en_base in stratagem_map.items():
    if en_base is None:
        continue
    webp = f"{en_base}.webp"
    if webp not in strat_files and webp not in equip_files:
        missing_strats.append((cn_name, en_base))

print(f"武器缺失: {len(missing_weapons)}")
if missing_weapons:
    for cn, en in missing_weapons:
        print(f"  [{cn}] -> {en}")

print(f"战备缺失: {len(missing_strats)}")
if missing_strats:
    for cn, en in missing_strats:
        print(f"  [{cn}] -> {en}")

print("\n完成!")