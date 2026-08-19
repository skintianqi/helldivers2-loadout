"""
验证：按照 loadout-visual.html 的最新优先级，模拟所有武器/战备/护甲名字通过
  selName = toSelenestica(baseName) -> images/equipment/{selName}.webp 是否存在且>5KB（官方风格）
统计命中率，并输出失败案例。
"""
import os, re, json

BASE = r'd:\Trae work\超级地球真理部'
EQ_DIR = os.path.join(BASE, 'images', 'equipment')
ST_DIR = os.path.join(BASE, 'images', 'stratagems')
HTML_FILE = os.path.join(BASE, 'loadout-visual.html')

# 1. 收集 equipment 目录下的文件
eq_files = {}
for f in os.listdir(EQ_DIR):
    p = os.path.join(EQ_DIR, f)
    eq_files[f] = os.path.getsize(p)

def to_selenestica(base_name):
    s = str(base_name or '')
    s = re.sub(r'_Info$', '', s, flags=re.I)
    s = re.sub(r'[^A-Za-z0-9]', '', s)
    return s.lower()

def has_official(base_name):
    """
    模拟新的优先级:
    1) sel_equip_webp: images/equipment/{selName}.webp (>5KB = 官方风格命中)
    2) info_webp: images/{subDir}/{baseName}_Info.webp (如果>5KB也算官方命中)
    3) xdir_webp: images/equipment/{baseName}.webp (>5KB)
    返回: (命中等级, 文件, 大小)
    """
    sel = to_selenestica(base_name)
    # 1) Selenestica 规范化名
    fname1 = f'{sel}.webp'
    sz1 = eq_files.get(fname1, 0)
    if sz1 > 5000:
        return ('SEL_EQ', fname1, sz1)
    # 2) _Info 风格 (equipment 目录)
    fname2 = f'{base_name}_Info.webp'
    sz2 = eq_files.get(fname2, 0)
    if sz2 > 5000:
        return ('NAME_INFO', fname2, sz2)
    # 3) 原名直接在 equipment 目录
    fname3 = f'{base_name}.webp'
    sz3 = eq_files.get(fname3, 0)
    if sz3 > 5000:
        return ('EQ_DIR', fname3, sz3)
    # 命中失败：返回 best effort 的文件大小
    return ('NONE', fname1, max(sz1, sz2, sz3))

# 2. 从 HTML 解析映射表
txt = open(HTML_FILE, encoding='utf-8').read()
def parse_map(var_name):
    m = re.search(rf'const\s+{var_name}\s*=\s*\{{(.*?)\n\s*\}}\s*;', txt, re.DOTALL)
    if not m: return {}
    out = {}
    for line in m.group(1).splitlines():
        lm = re.match(r"^\s*'((?:[^'\\]|\\.)*)'\s*:\s*(null|'((?:[^'\\]|\\.)*)')\s*,?\s*$", line.strip())
        if lm:
            out[lm.group(1)] = None if lm.group(2)=='null' else lm.group(3)
    return out
wmap = parse_map('weaponImageMap')
smap = parse_map('stratagemImageMap')

# 3. 武器命中率
weap_hit = 0
weap_miss = []
for cn, en in wmap.items():
    if not en:
        weap_miss.append((cn, 'null映射'))
        continue
    level, f, sz = has_official(en)
    if level != 'NONE':
        weap_hit += 1
    else:
        weap_miss.append((cn, en, f, sz))

print('='*60)
print(f'武器映射命中率: {weap_hit}/{len(wmap)}')
print(f'  映射值不为null的: {len([x for x in wmap.values() if x])}')
print(f'  未命中官方风格: {len(weap_miss)}')
for m in weap_miss[:15]:
    print(f'    {m}')

# 4. 战备命中率
st_hit = 0
st_miss = []
for cn, en in smap.items():
    if not en:
        st_miss.append((cn, 'null映射'))
        continue
    level, f, sz = has_official(en)
    if level != 'NONE':
        st_hit += 1
    else:
        st_miss.append((cn, en, f, sz))
print()
print('='*60)
print(f'战备映射命中率: {st_hit}/{len(smap)}')
print(f'  映射值不为null的: {len([x for x in smap.values() if x])}')
print(f'  未命中官方风格: {len(st_miss)}')
for m in st_miss[:30]:
    print(f'    {m}')

# 5. 护甲代号命中率（从armor数据提取）
with open(os.path.join(BASE, 'zh-stats', 'armor-护甲.json'), encoding='utf-8-sig') as f:
    a = json.load(f)
import re as _re
armor_codes = set()
for k in ['light', 'medium', 'heavy']:
    it = a.get(k, {}).get('items', [])
    for x in it:
        name = x.get('name', '') if isinstance(x, dict) else x
        m = _re.match(r'^([A-Z]{1,3}-\d+)', str(name))
        if m:
            armor_codes.add(m.group(1))
arm_hit = 0
arm_miss = []
for code in sorted(armor_codes):
    # 护甲映射逻辑：先查 weaponNameToImage[cleanName] (多数护甲名不在wmap里)
    # 然后尝试 buildImgPaths(f"{code}_Info", equipment)
    # 所以规范化名是 f"{code}_Info" 去掉 _Info -> code 小写无分隔符
    level1, f1, sz1 = has_official(f'{code}_Info')
    if level1 != 'NONE':
        arm_hit += 1
    else:
        arm_miss.append((code, f1, sz1))
print()
print('='*60)
print(f'护甲代号命中率: {arm_hit}/{len(armor_codes)}')
print(f'  未命中官方风格: {len(arm_miss)}')
for m in arm_miss:
    print(f'    {m}')
