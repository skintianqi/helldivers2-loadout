"""
v4: 正确识别 weapon (nameEn), stratagem, armor 字段
并根据 nameEn 合成 XXX_Info 形式去测命中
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
    """返回 Selenestica 文件名（命中）或 None"""
    if not base_name: return None
    b = str(base_name)
    variants = [b, b.replace(' ','_'), b.replace('_',' '),
                b.replace(' ','_')+'_Info', b.replace('_',' ')+' Info']
    for v in variants:
        if v in MANUAL_SEL_ALIAS:
            tgt = MANUAL_SEL_ALIAS[v]
            if tgt in sel_raw: return tgt
    n = to_sel_name(b)
    if n and n in sel_raw:
        return n
    return None

# ================ 1. 武器 ================
weap_json = json.load(open(os.path.join(ZH_STATS, "weapon-武器.json"), encoding='utf-8-sig'))
weapon_entries = []  # (nameCn, nameEn, image_key_candidates...)
def walk_weapons(o):
    if isinstance(o, dict):
        nameCn = o.get('name','')
        nameEn = o.get('nameEn','')
        if nameEn and isinstance(nameEn,str) and re.search(r'[A-Za-z]',nameEn):
            # 武器 image_key 用 "AR-23_Liberator_Info" 这样的形式
            info = nameEn.strip().replace(' ','_') + '_Info'
            weapon_entries.append((nameCn, nameEn, info))
        for v in o.values(): walk_weapons(v)
    elif isinstance(o, list):
        for x in o: walk_weapons(x)
walk_weapons(weap_json)

weapon_hits = 0
weapon_misses = []
for cn, en, info in sorted(weapon_entries, key=lambda x: x[2]):
    h = sel_hit(info)
    if h:
        weapon_hits += 1
    else:
        weapon_misses.append((cn, en, info, to_sel_name(info)))
print(f"[武器] 总数={len(weapon_entries)}, Selenestica命中={weapon_hits}, 未命中={len(weapon_misses)}")
for cn,en,info,n in weapon_misses:
    print(f"  MISS: {cn!r} en={en!r} key={info!r} norm={n!r}")

# ================ 2. 战备 ================
strat_json = json.load(open(os.path.join(ZH_STATS, "stratagem-战备.json"), encoding='utf-8-sig'))
strat_entries = []  # (nameCn, nameEn/image_key)
def walk_strat(o):
    if isinstance(o, dict):
        nameCn = o.get('name','')
        for fld in ('image','en','en_name','image_en','icon'):
            v = o.get(fld)
            if isinstance(v,str) and v and re.search(r'[A-Za-z]',v) and '/' not in v and len(v) < 80:
                strat_entries.append((nameCn, v))
        for v in o.values(): walk_strat(v)
    elif isinstance(o, list):
        for x in o: walk_strat(x)
walk_strat(strat_json)
# 去重
strat_entries = list({(a,b) for a,b in strat_entries})

strat_hits = 0
strat_misses = []
for cn, key in sorted(strat_entries, key=lambda x: x[1]):
    h = sel_hit(key)
    if h: strat_hits += 1
    else: strat_misses.append((cn, key, to_sel_name(key)))

print(f"\n[战备] 候选={len(strat_entries)}, Selenestica命中={strat_hits}, 未命中={len(strat_misses)}")
for cn,key,n in strat_misses:
    print(f"  MISS: {cn!r} key={key!r} norm={n!r}")

# ================ 3. 护甲 ================
armor_json = json.load(open(os.path.join(ZH_STATS, "armor-护甲.json"), encoding='utf-8-sig'))
armor_entries = []  # (code, nameCn)
def walk_armor(o):
    if isinstance(o, dict):
        code = None
        for f in ('code','Code','model'):
            v = o.get(f)
            if isinstance(v,str) and re.match(r'^[A-Z]{1,3}\-?\d+[A-Z]*$', v):
                code = v; break
        if not code:
            for nm_f in ('name','en_name','title'):
                nm = o.get(nm_f)
                if isinstance(nm,str):
                    m = re.search(r'([A-Z]{1,3}\-?\d+[A-Z]*)', nm)
                    if m: code = m.group(1); break
        if code:
            armor_entries.append((code, o.get('name','')))
        for v in o.values(): walk_armor(v)
    elif isinstance(o, list):
        for x in o: walk_armor(x)
walk_armor(armor_json)
# 去重
armor_entries = list({(a,b) for a,b in armor_entries})

armor_hits = 0
armor_misses = []
for code, cn in sorted(armor_entries, key=lambda x: x[0]):
    # 护甲 key 的两种形式："AC-8" 和 "AC-8_Info" 都试
    h = sel_hit(code) or sel_hit(code+"_Info")
    if h: armor_hits += 1
    else: armor_misses.append((code, cn, to_sel_name(code)))

print(f"\n[护甲] 代码数={len(armor_entries)}, Selenestica命中={armor_hits}, 未命中={len(armor_misses)}")
for code,cn,n in armor_misses:
    print(f"  MISS: {code!r} cn={cn!r} norm={n!r}")

# ================ 4. 需要下载补充的别名（JS里写了别名但Selenestica没有对应文件）================
need_download = {}
for k, v in MANUAL_SEL_ALIAS.items():
    if v not in sel_raw:
        need_download[k] = v
print(f"\n[需要下载的别名项（别名指向的文件不在equipment中）] {len(need_download)} 个:")
for k,v in sorted(need_download.items()):
    print(f"  KEY={k!r} -> 目标文件名: images/equipment/{v}.webp")

# 护甲命中的参考
print("\n[护甲命中的文件参考（方便确认已存在的）]")
for code, cn in sorted(armor_entries):
    h = sel_hit(code) or sel_hit(code+"_Info")
    if h:
        for ext in ('.webp','.png'):
            fp = os.path.join(EQUIP_DIR, h+ext)
            if os.path.isfile(fp):
                print(f"  {code} ({cn}) -> {h}{ext}")
                break
