"""
v3: 在v2基础上，同步更新 MANUAL_SEL_ALIAS（和JS里保持一致）
计算命中，并完整列出所有未命中项，方便下一步从wiki下载补齐
"""
import os, json, re

ROOT = r"d:\Trae work\超级地球真理部"
ZH_STATS = os.path.join(ROOT, "zh-stats")
IMAGE_DIR = os.path.join(ROOT, "images")
EQUIP_DIR = os.path.join(IMAGE_DIR, "equipment")

# --------- Selenestica 130 个官方图（规范化名集合）----------
# 用 equipment 目录实际存在的 webp/png 作为参考 Selenestica 集
sel_raw = set()
for f in os.listdir(EQUIP_DIR):
    p = os.path.join(EQUIP_DIR, f)
    if os.path.isfile(p) and f.lower().endswith(('.webp','.png')):
        stem = f.rsplit('.',1)[0].lower()
        sel_raw.add(stem)

def to_sel_name(s):
    if not s: return ''
    s = re.sub(r'_Info$', '', str(s), flags=re.IGNORECASE)
    s = re.sub(r'[^A-Za-z0-9]','',s)
    return s.lower()

# --------- MANUAL_SEL_ALIAS（和JS loadout-visual.html 保持一致）----------
MANUAL_SEL_ALIAS = {
    'SG-225SP_Breaker_Spray&Pray_Info': 'sg225spbreakerspraynpray',
    'SG-225SP Breaker Spray&Pray Info': 'sg225spbreakerspraynpray',
    'SG-225SP_Breaker_Spray_Pray_Info': 'sg225spbreakerspraynpray',
    'ARC-12_Thunderbolt_Info': 'arc12blitzer',
    'P-19_Justice_Info': 'p19redeemer',
    'MG-43_Crusher_Info': 'mg43machinegun',
    'R-36_Blast_Gun_Info': 'r36eruptor',
    'SMG-203_Gallant_Info': 'smg32reprimand',
    'F-1_FA-14_Spear_Info': 'faf14spear',
    'G_SH-39_Shield_Info': 'gsh39shield',
    'B-1_Supply_Pack_Info': 'b1supplypack',
    'G-123_Thermite_Info': 'g123thermitegrenade',
    'Leveller': 'leveller', 'Cremator': 'cremator',
    'Defensive': 'defensive', 'Offensive': 'offensive',
    'Heavy_Machine_Gun': 'mg206heavymachinegun',
    'Heavy Machine Gun': 'mg206heavymachinegun',
    'Machine_Gun': 'mg43machinegun',
    'Machine Gun': 'mg43machinegun',
    'HMG_Emplacement': 'hmgemplacement',
    'HMG Emplacement': 'hmgemplacement',
    'M-105_Stalwart': 'm105stalwart',
    'M-105 Stalwart': 'm105stalwart',
    'Recoilless_Rifle': 'gr8recoillessrifle',
    'Recoilless Rifle': 'gr8recoillessrifle',
    'Anti-Materiel_Rifle': 'apw1antimaterielrifle',
    'Anti-Materiel Rifle': 'apw1antimaterielrifle',
    'Laser_Cannon': 'las98lasercannon',
    'Laser Cannon': 'las98lasercannon',
    'Quasar_Cannon': 'las99quasarcannon',
    'Quasar Cannon': 'las99quasarcannon',
    'Autocannon': 'ac8autocannon',
    'Grenade_Launcher': 'gl21grenadelauncher',
    'Grenade Launcher': 'gl21grenadelauncher',
    'Airburst_Rocket_Launcher': 'rl77airburstrocketlauncher',
    'Airburst Rocket Launcher': 'rl77airburstrocketlauncher',
    'Flamethrower': 'flam40flamethrower',
    'Ballistic_Shield_Backpack': 'sh20ballisticshieldbackpack',
    'Ballistic Shield Backpack': 'sh20ballisticshieldbackpack',
    'Shield_Generator_Pack': 'sh20shieldgeneratorpack',
    'Shield Generator Pack': 'sh20shieldgeneratorpack',
    'Directional_Shield': 'sh51directionalshield',
    'Directional Shield': 'sh51directionalshield',
    'Jump_Pack': 'lift850jumppack',
    'Jump Pack': 'lift850jumppack',
    'TX-41_Sterilizer': 'tx41sterilizer',
    'TX-41 Sterilizer': 'tx41sterilizer',
    'ARC-3_Arc_Thrower': 'arc3arcthrower',
    'ARC-3 Arc Thrower': 'arc3arcthrower',
    'UAV_Recon': 'uavrecon',
    'Rocket_Sentry': 'rocketsentry',
    'Rocket Sentry': 'rocketsentry',
    'M-102_Fast_Recon_Vehicle': 'fastreconvehicle',
    'M-102 Fast Recon Vehicle': 'fastreconvehicle',
    'Expendable_Anti-Tank': 'eat17expendableantitank',
    'Expendable Anti-Tank': 'eat17expendableantitank',
    'Anti-Tank_Emplacement': 'eat12antitankemplacement',
    'Anti-Tank Emplacement': 'eat12antitankemplacement',
    'Guard_Dog': 'ad334guarddog',
    'Guard Dog': 'ad334guarddog',
    'Guard_Dog_Rover': 'axlas5guarddogrover',
    'Guard Dog Rover': 'axlas5guarddogrover',
    'Dog_Breath': 'axtx13guarddogdogbreath',
    'Dog Breath': 'axtx13guarddogdogbreath',
    'Maxigun': 'maxigun',
    'Laser_Sentry': 'lasersentry', 'Laser Sentry': 'lasersentry',
    'Warp_Pack': 'warppack', 'Warp Pack': 'warppack',
    'Hover_Pack': 'hoverpack', 'Hover Pack': 'hoverpack',
    'C-4_Pack': 'c4pack', 'C-4 Pack': 'c4pack',
    'Reinforce': 'reinforce',
    'Resupply': 'resupply',
    'Supply_Pack': 'supplypack', 'Supply Pack': 'supplypack',
    'K-9': 'k9unit',
    'Patriot_Exosuit': 'exo45patriotexosuit',
    'Patriot Exosuit': 'exo45patriotexosuit',
    'Emancipator_Exosuit': 'exo49emancipatorexosuit',
    'Emancipator Exosuit': 'exo49emancipatorexosuit',
    'Bastion': 'bastion',
    'Breakthrough': 'breakthrough',
    'Lumberer': 'lumberer',
    'Bullet_Storm': 'bulletstorm', 'Bullet Storm': 'bulletstorm',
    'Hot_Dog': 'hotdog', 'Hot Dog': 'hotdog',
    'Rover': 'rover',
    'MS-11_Solo_Silo': 'ms11solosilo',
    'MS-11 Solo Silo': 'ms11solosilo',
    'TD-220_Bastion_MK_XVI': 'td220bastionmk16',
    'HAS_Barrage': 'hasbarrage',
    'Close_Air_Support': 'closeairsupport',
    'Armed_Resupply_Pods': 'armedresupplypods',
    'Dead_Sprint': 'deadsprint',
    'Experimental_Infusion': 'experimentalinfusion',
    'Expert_Extraction_Pilot': 'expertextractionpilot',
    'Firebomb_Hellpods': 'firebombhellpods',
    'Flexible_Reinforcement_Budget': 'flexiblereinforcementbudget',
    'Hellpod_Space_Optimization': 'hellpodspaceoptimization',
    'Increased_Reinforcement_Budget': 'increasedreinforcementbudget',
    'Localization_Confusion': 'localizationconfusion',
    'Motivational_Shocks': 'motivationalshocks',
    'Muscle_Enhancement': 'muscleenhancement',
    'Stamina_Enhancement': 'staminaenhancement',
    'Vitality_Enhancement': 'vitalityenhancement'
}

def sel_hit(base_name):
    """返回 (命中时 Selenestica 文件名 / None)"""
    if not base_name: return None
    b = str(base_name)
    # 1) 精确别名
    if b in MANUAL_SEL_ALIAS:
        return MANUAL_SEL_ALIAS[b] if MANUAL_SEL_ALIAS[b] in sel_raw else None
    # 空格/下划线互换查别名
    for variant in (b.replace(' ','_'), b.replace('_',' ')):
        if variant in MANUAL_SEL_ALIAS:
            return MANUAL_SEL_ALIAS[variant] if MANUAL_SEL_ALIAS[variant] in sel_raw else None
    # 2) 直接 to_sel_name 命中
    n = to_sel_name(b)
    if n and n in sel_raw:
        return n
    return None

# ======== 1. 武器（weapons 映射集合）========
weap_json = json.load(open(os.path.join(ZH_STATS, "weapon-武器.json"), encoding='utf-8-sig'))
weapon_en_keys = set()
for category, item_map in weap_json.items():
    if isinstance(item_map, dict):
        for key, item in item_map.items():
            en = item.get('image_en') or item.get('en_name') or ''
            if en:
                weapon_en_keys.add(en)

weapon_hits = 0
weapon_misses = []
for w in sorted(weapon_en_keys):
    h = sel_hit(w)
    if h:
        weapon_hits += 1
    else:
        weapon_misses.append((w, to_sel_name(w)))

print(f"[武器] 总数={len(weapon_en_keys)}, Selenestica命中={weapon_hits}, 未命中={len(weapon_misses)}")
if weapon_misses:
    for w,n in weapon_misses:
        print(f"  MISS: {w!r}  规范化名={n!r}")

# ======== 2. 战备（stratagem 映射集合）========
strat_map = json.load(open(os.path.join(ZH_STATS, "stratagem-战备.json"), encoding='utf-8-sig'))
# 把所有 en 值取出来
strat_en_keys = set()
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for x in o: walk(x)
    elif isinstance(o, str):
        if o and not o.startswith('#') and len(o) <= 80:
            if any(c in o for c in ['_',' ']) or o.isalpha():
                strat_en_keys.add(o)
walk(strat_map)

# 另外用 JS 侧的 stratagemImageMap: 所有 values 是标准 key
# 这里直接从 stratagem-战备.json 里拿 "image" / "en" 字段
try:
    with open(os.path.join(ZH_STATS, "stratagem-战备.json"), encoding='utf-8-sig') as f:
        raw = json.load(f)
    def grab_fields(o):
        found = set()
        if isinstance(o, dict):
            for k,v in o.items():
                if k in ('image','en','en_name','image_en') and isinstance(v,str):
                    found.add(v)
                else:
                    found |= grab_fields(v)
        elif isinstance(o, list):
            for x in o:
                found |= grab_fields(x)
        return found
    strat_en_keys |= grab_fields(raw)
except Exception as e:
    print('warn', e)

strat_hits = 0
strat_misses = []
for s in sorted(strat_en_keys):
    h = sel_hit(s)
    if h:
        strat_hits += 1
    else:
        strat_misses.append((s, to_sel_name(s)))

# 过滤掉中文的（不会是英文名）
strat_misses = [(s,n) for s,n in strat_misses if re.search(r'[A-Za-z]', s)]
print(f"\n[战备] 候选英文名={len(strat_en_keys)}, Selenestica命中={strat_hits}, 未命中={len(strat_misses)}")
if strat_misses:
    for s,n in strat_misses:
        print(f"  MISS: {s!r}  规范化名={n!r}")

# ======== 3. 护甲 codes（armor 里提取 code）========
armor_json = json.load(open(os.path.join(ZH_STATS, "armor-护甲.json"), encoding='utf-8-sig'))
armor_codes = set()
def walk_armor(o):
    if isinstance(o, dict):
        v = o.get('code') or o.get('Code') or o.get('model')
        if isinstance(v,str) and re.match(r'^[A-Z]+\-?\d+[A-Z]*$', v):
            armor_codes.add(v)
        # 也可能在 name 里
        nm = o.get('name') or o.get('en_name')
        if isinstance(nm,str):
            m = re.search(r'([A-Z]+\-?\d+[A-Z]*)', nm)
            if m: armor_codes.add(m.group(1))
        for v in o.values(): walk_armor(v)
    elif isinstance(o, list):
        for x in o: walk_armor(x)
for section in ['light','medium','heavy']:
    obj = armor_json.get(section, {})
    if isinstance(obj, dict):
        walk_armor(obj.get('items', []))

armor_hits = 0
armor_misses = []
for c in sorted(armor_codes):
    h = sel_hit(c)
    if h:
        armor_hits += 1
    else:
        armor_misses.append((c, to_sel_name(c)))

print(f"\n[护甲] 代码数={len(armor_codes)}, Selenestica命中={armor_hits}, 未命中={len(armor_misses)}")
if armor_misses:
    for c,n in armor_misses:
        print(f"  MISS: {c!r}  规范化名={n!r}")

# ======== 4. 输出 Selenestica 实际没有的别名键（有别名但Selenestica文件不存在，需要下载）========
need_download = {}
for k, v in MANUAL_SEL_ALIAS.items():
    if v not in sel_raw:
        need_download[k] = v
print(f"\n[需要下载补充的别名项] {len(need_download)} 个（这些在JS里写了别名但Selenestica没有对应文件）:")
for k,v in sorted(need_download.items()):
    print(f"  KEY={k!r} -> {v!r}  目标文件名: images/equipment/{v}.webp")
