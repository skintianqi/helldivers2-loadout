"""
v3-fix: 修正weapon/strat/armor JSON结构读取
"""
import os, json, re

ROOT = r"d:\Trae work\超级地球真理部"
ZH_STATS = os.path.join(ROOT, "zh-stats")
IMAGE_DIR = os.path.join(ROOT, "images")
EQUIP_DIR = os.path.join(IMAGE_DIR, "equipment")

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
    if not base_name: return None
    b = str(base_name)
    variants = [b, b.replace(' ','_'), b.replace('_',' ')]
    for v in variants:
        if v in MANUAL_SEL_ALIAS:
            tgt = MANUAL_SEL_ALIAS[v]
            return tgt if tgt in sel_raw else None
    n = to_sel_name(b)
    if n and n in sel_raw:
        return n
    return None

# ========== 1. 武器 ==========
weap_json = json.load(open(os.path.join(ZH_STATS, "weapon-武器.json"), encoding='utf-8-sig'))
weapon_en_keys = set()
def walk_weapons(o):
    if isinstance(o, dict):
        for f in ('image_en','en_name','image','en'):
            if f in o and isinstance(o[f],str) and o[f]: weapon_en_keys.add(o[f])
        for v in o.values(): walk_weapons(v)
    elif isinstance(o, list):
        for x in o: walk_weapons(x)
walk_weapons(weap_json)

weapon_hits = 0
weapon_misses = []
for w in sorted(weapon_en_keys):
    h = sel_hit(w)
    if h: weapon_hits += 1
    else: weapon_misses.append((w, to_sel_name(w)))

print(f"[武器] 总数={len(weapon_en_keys)}, Selenestica命中={weapon_hits}, 未命中={len(weapon_misses)}")
for w,n in weapon_misses:
    print(f"  MISS: {w!r}  norm={n!r}")

# ========== 2. 战备 ==========
strat_json = json.load(open(os.path.join(ZH_STATS, "stratagem-战备.json"), encoding='utf-8-sig'))
strat_en_keys = set()
def walk_strat(o):
    if isinstance(o, dict):
        for f in ('image','en','en_name','image_en','icon'):
            if f in o and isinstance(o[f],str) and o[f] and re.search(r'[A-Za-z]',o[f]):
                strat_en_keys.add(o[f])
        for v in o.values(): walk_strat(v)
    elif isinstance(o, list):
        for x in o: walk_strat(x)
walk_strat(strat_json)
# 也加 JS 里 stratagem-战备.json values
for fld in ('image','en','icon','en_name','image_en'):
    def grab(o):
        found = set()
        if isinstance(o, dict):
            if fld in o and isinstance(o[fld],str) and re.search(r'[A-Za-z]',o[fld]):
                found.add(o[fld])
            for v in o.values(): found |= grab(v)
        elif isinstance(o, list):
            for x in o: found |= grab(x)
        return found
    strat_en_keys |= grab(strat_json)

strat_hits = 0
strat_misses = []
for s in sorted(strat_en_keys):
    h = sel_hit(s)
    if h: strat_hits += 1
    else: strat_misses.append((s, to_sel_name(s)))
# 过滤纯中文/含特殊标记的
strat_misses = [(s,n) for s,n in strat_misses if re.search(r'[A-Za-z]', s)]

print(f"\n[战备] 候选英文名={len(strat_en_keys)}, Selenestica命中={strat_hits}, 未命中={len(strat_misses)}")
for s,n in strat_misses:
    print(f"  MISS: {s!r}  norm={n!r}")

# ========== 3. 护甲 ==========
armor_json = json.load(open(os.path.join(ZH_STATS, "armor-护甲.json"), encoding='utf-8-sig'))
armor_codes = set()
def walk_armor(o):
    if isinstance(o, dict):
        for f in ('code','Code','model'):
            v = o.get(f)
            if isinstance(v,str) and re.match(r'^[A-Z]+\-?\d+[A-Z]*$', v):
                armor_codes.add(v)
        for nm_f in ('name','en_name','title'):
            nm = o.get(nm_f)
            if isinstance(nm,str):
                for m in re.finditer(r'([A-Z]{1,3}\-?\d+[A-Z]*)', nm):
                    armor_codes.add(m.group(1))
        for v in o.values(): walk_armor(v)
    elif isinstance(o, list):
        for x in o: walk_armor(x)
walk_armor(armor_json)

armor_hits = 0
armor_misses = []
for c in sorted(armor_codes):
    h = sel_hit(c)
    if h: armor_hits += 1
    else: armor_misses.append((c, to_sel_name(c)))

print(f"\n[护甲] 代码数={len(armor_codes)}, Selenestica命中={armor_hits}, 未命中={len(armor_misses)}")
for c,n in armor_misses:
    print(f"  MISS: {c!r}  norm={n!r}")

# ========== 4. 需要下载的别名（JS里写了别名但Selenestica没有对应文件）==========
need_download = {}
for k, v in MANUAL_SEL_ALIAS.items():
    if v not in sel_raw:
        need_download[k] = v
print(f"\n[需要下载的别名项: MANUAL_ALIAS键存在但equipment里无对应Selenestica规范化文件] {len(need_download)} 个:")
for k,v in sorted(need_download.items()):
    print(f"  {k!r} -> {v!r}  (目标: images/equipment/{v}.webp)")

# 同时输出护甲已有的对应文件名（方便定位实际路径）
print("\n[护甲命中的对应文件名参考]")
for c in sorted(armor_codes):
    h = sel_hit(c)
    if h:
        # 找出实际文件
        for ext in ('.webp','.png'):
            fp = os.path.join(EQUIP_DIR, h+ext)
            if os.path.isfile(fp):
                print(f"  {c} -> {h}{ext}")
                break
