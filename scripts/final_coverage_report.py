"""最终覆盖率验证：模拟前端buildImgPaths优先级，量化武器/战备/护甲用官方图（Selenestica/Info卡）的比例。"""
import json
import os
import re

BASE = r"d:\Trae work\超级地球真理部"

# 读取Selenestica文件库
EQ_DIR = os.path.join(BASE, "images", "equipment")
sel_files = set()
info_files = set()
for f in os.listdir(EQ_DIR):
    lname = f.lower()
    if f.endswith((".webp", ".png")):
        base_no_ext = os.path.splitext(f)[0]
        base_lname_no_ext = os.path.splitext(lname)[0]
        # Selenestica: 纯文件名无特殊字符（无下划线、连字符、空格、Info后缀），且是 webp/png（不是_Info）
        if "_info" not in lname and "-" not in base_lname_no_ext and "_" not in base_lname_no_ext and " " not in base_no_ext:
            sel_files.add(base_lname_no_ext)
        if "_info" in lname:
            info_files.add(base_no_ext)

# 读取JS中的别名和Code→Info映射
HTML = os.path.join(BASE, "loadout-visual.html")
html_content = open(HTML, encoding="utf-8").read()

aliases_match = re.search(r"SELENESTICA_MANUAL_ALIASES\s*=\s*\{([\s\S]*?)\n\s*\};", html_content)
alias_map = {}
if aliases_match:
    for m in re.finditer(r"'([^']+)'\s*:\s*'([^']+)'", aliases_match.group(1)):
        alias_map[m.group(1)] = m.group(2)

code_info_match = re.search(r"EQUIPMENT_CODE_TO_INFOFILE\s*=\s*\{([\s\S]*?)\n\s*\};", html_content)
code_to_info = {}
if code_info_match:
    for m in re.finditer(r"'([^']+)'\s*:\s*'([^']+)'", code_info_match.group(1)):
        code_to_info[m.group(1)] = m.group(2)

def to_sel_name(base):
    if not base: return ''
    s = re.sub(r'_Info$', '', str(base), flags=re.I)
    s = re.sub(r'[^A-Za-z0-9]', '', s)
    return s.lower()

def lookup_official(baseName):
    sel = to_sel_name(baseName)
    # 1. Selenestica (含别名)
    alias_keys = [
        baseName, baseName.replace('_',' '), baseName.replace('-',' '),
        baseName.replace(' ','_'), baseName.replace('-','_'),
        baseName.replace('_','-'),
    ]
    sel_final = sel
    for k in alias_keys:
        if k in alias_map:
            sel_final = alias_map[k]
            break
    if sel_final in sel_files:
        return ('sel_equip', sel_final)
    # 1.5 型号→Info卡
    bn = re.sub(r'_Info$', '', baseName, flags=re.I)
    lookups = [bn, bn.replace(' ','_'), bn.replace('_','-'), bn.replace('-','_')]
    for k in lookups:
        if k in code_to_info and code_to_info[k] in info_files:
            return ('code_info', code_to_info[k])
    # 2 官方 Info 卡
    if not baseName.endswith('_Info'):
        info_base = baseName + '_Info'
        if info_base in info_files:
            return ('info', info_base)
    return (None, None)

stats = {}
for cat_json, cat_key in [
    (os.path.join(BASE, "zh-stats", "weapon-武器.json"), "武器"),
    (os.path.join(BASE, "zh-stats", "stratagem-战备.json"), "战备"),
    (os.path.join(BASE, "zh-stats", "armor-护甲.json"), "护甲"),
]:
    data = json.load(open(cat_json, encoding="utf-8-sig"))
    # flatten: 所有含 img / wiki_name / image key 的 dict 叶子
    def flatten(node, acc):
        if isinstance(node, dict):
            if any(k in node for k in ('img','wiki_name','image')):
                acc.append(node)
            else:
                for v in node.values():
                    flatten(v, acc)
        elif isinstance(node, list):
            for it in node:
                flatten(it, acc)
    items = []
    flatten(data, items)
    uniq = {}
    for it in items:
        name = (it.get('img') or it.get('wiki_name') or it.get('image') or '')
        if name:
            uniq[name] = it
    total = len(uniq)
    hit_sel = hit_code_info = hit_info = miss = 0
    miss_list = []
    for bn in uniq:
        t, r = lookup_official(bn)
        if t == 'sel_equip': hit_sel += 1
        elif t == 'code_info': hit_code_info += 1
        elif t == 'info': hit_info += 1
        else:
            miss += 1
            if len(miss_list) < 20: miss_list.append(bn)
    off = hit_sel + hit_code_info + hit_info
    stats[cat_key] = {
        'total': total, 'sel_equip': hit_sel, 'code_info': hit_code_info,
        'info': hit_info, 'official_total': off, 'miss': miss,
        'miss_list': miss_list,
        'miss_pct': round(miss/total*100,1) if total else 0,
        'coverage_pct': round(off/total*100,1) if total else 0,
    }

print("=" * 70)
print("📊 最终官方图片覆盖率报告")
print("=" * 70)
for cat, s in stats.items():
    print(f"\n[{cat}] 总计 {s['total']} 个唯一条目")
    print(f"  ✅ Selenestica官方游戏截图:  {s['sel_equip']}")
    print(f"  ✅ 型号→Info卡映射(新):      {s['code_info']}")
    print(f"  ✅ 官方Wiki Info卡:           {s['info']}")
    print(f"  📈 官方图合计:                {s['official_total']}  ({s['coverage_pct']}%)")
    print(f"  ❌ 缺失(用系统占位/SVG):      {s['miss']}  ({s['miss_pct']}%)")
    if s['miss_list']:
        print(f"  缺失举例: {s['miss_list']}")

T = sum(s['total'] for s in stats.values())
O = sum(s['official_total'] for s in stats.values())
M = sum(s['miss'] for s in stats.values())
print("\n" + "=" * 70)
if T:
    print(f"📋 总体: {O}/{T} 官方图覆盖率 = {round(O/T*100,1)}%，缺失 {M} 个")
else:
    print("📋 总条目为 0")
print("=" * 70)
