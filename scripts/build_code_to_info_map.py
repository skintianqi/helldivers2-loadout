"""
扫描 images/equipment 目录下所有 *_Info.webp / *_Info.png 文件
提取型号前缀，生成 型号代码 -> 文件名的映射
例：GP-20_Ultimatum_Info.webp -> {"GP_20": "GP-20_Ultimatum_Info", "GP-20": "GP-20_Ultimatum_Info"}
然后在 loadout-visual.html 的 buildImgPaths 里用这个映射自动生成对应 *Info 路径候选
"""
import os, re, json
ROOT = r"d:\Trae work\超级地球真理部"
EQUIP = os.path.join(ROOT, "images", "equipment")

# 型号前缀正则：比如 CODE-NAME_Name_Info.webp → CODE-NAME 是前缀
# 更通用：匹配 "XXX(-|_YYY)"，前面的大写字母数字-组合
pattern = re.compile(r'^([A-Z]{1,4}(?:-[A-Z]?\d{1,4}(?:&\d{1,4})?)?)[-_ ]')
# 例如 SC-37_Infiltrator_Info.webp → 前缀 SC-37
#      GP-20_Ultimatum_Info.webp → 前缀 GP-20
#      AR-23_Liberator_Info.webp → 前缀 AR-23

maps = {}  # 型号（下划线版和连字符版都存） -> Info 基名（不含后缀）
for fn in os.listdir(EQUIP):
    if not (fn.endswith('_Info.webp') or fn.endswith('_Info.png')):
        continue
    base_no_ext = fn[:-5] if fn.endswith('.webp') else fn[:-4]  # 去掉 .webp / .png
    # base_no_ext 形如 GP-20_Ultimatum_Info
    m = pattern.match(fn)  # 在原文件名上匹配前缀
    if m:
        code = m.group(1)
        # 把 - 和 _ 互换的版本也存一下
        code_hyphen = code
        code_underscore = code.replace('-', '_')
        for k in [code_hyphen, code_underscore, code_hyphen.upper(), code_underscore.upper()]:
            if k not in maps:
                maps[k] = base_no_ext

# 输出 JS 常量
js_const = "// 由 scripts/build_code_to_info_map.py 自动生成：型号前缀→Info文件基名映射\n"
js_const += "const EQUIPMENT_CODE_TO_INFOFILE = " + json.dumps(maps, ensure_ascii=False, indent=2) + ";\n"
out_path = os.path.join(ROOT, "_tmp_equipment_code_map.js")
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(js_const)

print(f"Generated {len(maps)} code → infofile mappings")
print(f"Sample mappings (first 10): {dict(list(maps.items())[:10])}")
print(f"JS written to: {out_path}")
