"""
验证V2：Selenestica的官方战备图标大小通常是600B-3KB，不需>5KB门槛。
命中条件：规范化名的 webp 在 selenestica 130张列表中即算"官方风格命中"。

同时输出：规范化名与 Selenestica 实际名不一致的"有希望通过手动别名修正"的条目。
"""
import os, re, json

BASE = r'd:\Trae work\超级地球真理部'
EQ_DIR = os.path.join(BASE, 'images', 'equipment')
HTML_FILE = os.path.join(BASE, 'loadout-visual.html')

# Selenestica 130 张集合（不含扩展名）
with open(os.path.join(BASE, 'images', 'selenestica_full_download.json'), encoding='utf-8') as f:
    sel = json.load(f)
sel_basenames = set()
for x in sel['files']:
    if not x['success']: continue
    name = x['name']
    if name.endswith('.webp'):
        sel_basenames.add(name[:-5])
    else:
        sel_basenames.add(name)
sel_basenames_lower = {n.lower(): n for n in sel_basenames}
print(f'Selenestica基准名（不含扩展名）: {len(sel_basenames)} 个')

def to_selenestica(base_name):
    s = str(base_name or '')
    s = re.sub(r'_Info$', '', s, flags=re.I)
    s = re.sub(r'[^A-Za-z0-9]', '', s)
    return s.lower()

# 手动别名表：修正特殊不一致的映射
# 从映射英文名 -> Selenestica实际名（不含扩展名）
MANUAL_SEL_ALIAS = {
    # 重型武器战备（带型号前缀）
    'Heavy_Machine_Gun': 'mg206heavymachinegun',
    'Machine_Gun': 'mg43machinegun',
    'HMG_Emplacement': 'hmgemplacement',
    'M-105_Stalwart': 'm105stalwart',
    'Recoilless_Rifle': 'gr8recoillessrifle',
    'Anti-Materiel_Rifle': 'apw1antimaterielrifle',
    'Anti-Materiel Rifle': 'apw1antimaterielrifle',
    'Laser_Cannon': 'las98lasercannon',
    'Quasar_Cannon': 'las99quasarcannon',
    'Autocannon': 'ac8autocannon',
    'Grenade_Launcher': 'gl21grenadelauncher',
    'Airburst_Rocket_Launcher': 'rl77airburstrocketlauncher',
    'Airburst Rocket Launcher': 'rl77airburstrocketlauncher',
    'Flamethrower': 'flam40flamethrower',
    'Ballistic_Shield_Backpack': 'sh20ballisticshieldbackpack',
    'Shield_Generator_Pack': 'sh20shieldgeneratorpack',
    'Directional_Shield': 'sh51directionalshield',
    'Jump_Pack': 'lift850jumppack',
    'Maxigun': 'maxigun',  # 如果sel里没这个，就会自动跳过
    'TX-41_Sterilizer': 'tx41sterilizer',
    'ARC-3_Arc_Thrower': 'arc3arcthrower',
    'UAV_Recon': 'uavrecon',
    'Rocket_Sentry': 'rocketsentry',
    # 载具等
    'M-102_Fast_Recon_Vehicle': 'fastreconvehicle',
    'Expendable_Anti-Tank': 'eat17expendableantitank',
    'Anti-Tank_Emplacement': 'eat12antitankemplacement',
    'Guard_Dog': 'ad334guarddog',
    'Guard_Dog_Rover': 'axlas5guarddogrover',
    'Dog_Breath': 'axtx13guarddogdogbreath',
    'K-9': 'k9unit',
    # 补充：名字中带空格的映射到 Selenestica 不带空格版本
    'Machine Gun Sentry': 'machinegunsentry',
    'Mortar Sentry': 'mortarsentry',
    'Laser Sentry': 'lasersentry',  # sel里没有，但有备用
    'Tesla Tower': 'teslatower',
    'Flame Sentry': 'flamesentry',
    'EMS Mortar Sentry': 'emsmortarsentry',
    'Autocannon Sentry': 'autocannonsentry',
    'Gatling Sentry': 'gatlingsentry',
    'Orbital Precision Strike': 'orbitalprecisionstrike',
    'Orbital 120mm HE Barrage': 'orbital120mmhebarrage',
    'Orbital 380mm HE Barrage': 'orbital380mmhebarrage',
    'Orbital Walking Barrage': 'orbitalwalkingbarrage',
    'Orbital Gatling Barrage': 'orbitalgatlingbarrage',
    'Orbital Airburst Strike': 'orbitalairburststrike',
    'Orbital EMS Strike': 'orbitalemsstrike',
    'Orbital Gas Strike': 'orbitalgasstrike',
    'Orbital Smoke Strike': 'orbitalsmokestrike',
    'Orbital Napalm Barrage': 'orbitalnapalmbarrage',
    'Orbital Railcannon Strike': 'orbitalrailcannonstrike',
    'Orbital Laser': 'orbitallaser',
    'Eagle Airstrike': 'eagleairstrike',
    'Eagle Cluster Bomb': 'eagleclusterbomb',
    'Eagle Napalm Airstrike': 'eaglenapalmstrike',
    'Eagle Smoke Strike': 'eaglesmokestrike',
    'Eagle Strafing Run': 'eaglestrafingrun',
    'Eagle 500kg Bomb': 'eagle500kgbomb',
    'Eagle 110mm Rocket Pods': 'eagle110mmrocketpods',
    'Shield Generator Relay': 'shieldgeneratorrelay',
    'Incendiary Mines': 'incendiarymines',
    'Anti-Personnel Minefield': 'antipersonnelminefield',
    'Anti-Tank Mines': 'antitankmines',
}

def lookup_selenestica(en_name):
    """
    给定映射的英文名（如 Orbital_Precision_Strike），返回 Selenestica 基准名
    优先级：1) MANUAL_SEL_ALIAS 2) 规范化名直接命中 3) None
    """
    # 1. 手动别名（先查原名，去掉_的版本）
    if en_name in MANUAL_SEL_ALIAS:
        return MANUAL_SEL_ALIAS[en_name]
    # 再查下划线->空格的版本
    space_name = en_name.replace('_', ' ')
    if space_name in MANUAL_SEL_ALIAS:
        return MANUAL_SEL_ALIAS[space_name]
    # 2. 规范化名命中
    norm = to_selenestica(en_name)
    if norm in sel_basenames_lower:
        return sel_basenames_lower[norm]
    # 3. 规范化名含型号前缀时：尝试在 Selenestica 中用"后缀匹配"
    #    例: Heavy_Machine_Gun -> norm=heavymachinegun, 但Selenestica=mg206heavymachinegun 后缀匹配
    for sel_base, sel_orig in sel_basenames_lower.items():
        if norm and sel_base.endswith(norm) and len(sel_base) - len(norm) <= 6:  # 前缀不超过6字符
            return sel_orig
    return None

# 解析 HTML 映射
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

# 统计
def analyze(name, mapping, label):
    hit = 0
    miss_null = 0
    miss_map_no_sel = []
    for cn, en in mapping.items():
        if not en:
            miss_null += 1
            continue
        sel = lookup_selenestica(en)
        if sel and (sel in sel_basenames or sel.lower() in sel_basenames_lower):
            # 验证文件存在
            fp = os.path.join(EQ_DIR, f'{sel}.webp')
            if os.path.exists(fp):
                hit += 1
            else:
                miss_map_no_sel.append((cn, en, f'alias指向{sel}但文件不存在'))
        else:
            miss_map_no_sel.append((cn, en, f'规范化={to_selenestica(en)} 无匹配'))
    print()
    print('='*70)
    print(f'{label}: {name}')
    print(f'  总条目: {len(mapping)}, 官方风格命中: {hit}, null: {miss_null}, 未命中: {len(miss_map_no_sel)}')
    for m in miss_map_no_sel[:40]:
        print(f'    {m}')
    return hit, miss_null, miss_map_no_sel

analyze('weaponImageMap', wmap, '武器')
analyze('stratagemImageMap', smap, '战备')

# 护甲（从数据读）
with open(os.path.join(BASE, 'zh-stats', 'armor-护甲.json'), encoding='utf-8-sig') as f:
    a = json.load(f)
armor_codes = set()
for k in ['light', 'medium', 'heavy']:
    for x in a.get(k, {}).get('items', []):
        name = x.get('name', '') if isinstance(x, dict) else str(x)
        m = re.match(r'^([A-Z]{1,3}-\d+)', name)
        if m:
            armor_codes.add(m.group(1))
ahit = 0
amiss = []
for code in sorted(armor_codes):
    # 护甲是 f'{code}_Info' -> 规范化 -> code 去掉分隔符
    base = f'{code}_Info'
    sel = lookup_selenestica(base)
    if sel and os.path.exists(os.path.join(EQ_DIR, f'{sel}.webp')):
        ahit += 1
    else:
        # 也直接试 f'{code}_Info.webp'
        alt = os.path.join(EQ_DIR, f'{code}_Info.webp')
        if os.path.exists(alt) and os.path.getsize(alt) > 500:
            ahit += 1
        else:
            amiss.append(code)
print()
print('='*70)
print(f'护甲代号: 总{len(armor_codes)}, 命中{ahit}, 未命中{len(amiss)}')
for m in amiss:
    print(f'    {m}')
