"""
v5: 正确提取三类资产+综合命中率
- 武器: nameEn -> _Info key
- 战备: wiki-data/stratagems.json 里 name （英文名）
- 护甲: code -> code_Info 直接查文件，或 to_sel 查 Selenestica
"""
import os, json, re

ROOT = r"d:\Trae work\超级地球真理部"
ZH_STATS = os.path.join(ROOT, "zh-stats")
WIKI = os.path.join(ROOT, "wiki-data")
IMAGE_DIR = os.path.join(ROOT, "images")
EQUIP_DIR = os.path.join(IMAGE_DIR, "equipment")

sel_raw = set()
equip_files = {}  # lowercase_stem -> real filename
for f in os.listdir(EQUIP_DIR):
    p = os.path.join(EQUIP_DIR, f)
    if os.path.isfile(p) and f.lower().endswith(('.webp','.png','.jpg')):
        stem = f.rsplit('.',1)[0]
        sel_raw.add(stem.lower())
        equip_files.setdefault(stem.lower(), f)

def to_sel_name(s):
    if not s: return ''
    s = re.sub(r'_Info$', '', str(s), flags=re.IGNORECASE)
    s = re.sub(r'[^A-Za-z0-9]','',s)
    return s.lower()

MANUAL_SEL_ALIAS = {
    # 武器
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
    # 战备
    'Heavy_Machine_Gun': 'mg206heavymachinegun', 'Heavy Machine Gun': 'mg206heavymachinegun',
    'Machine_Gun': 'mg43machinegun', 'Machine Gun': 'mg43machinegun',
    'HMG_Emplacement': 'hmgemplacement', 'HMG Emplacement': 'hmgemplacement',
    'M-105_Stalwart': 'm105stalwart', 'M-105 Stalwart': 'm105stalwart',
    'Recoilless_Rifle': 'gr8recoillessrifle', 'Recoilless Rifle': 'gr8recoillessrifle',
    'Anti-Materiel_Rifle': 'apw1antimaterielrifle', 'Anti-Materiel Rifle': 'apw1antimaterielrifle',
    'Laser_Cannon': 'las98lasercannon', 'Laser Cannon': 'las98lasercannon',
    'Quasar_Cannon': 'las99quasarcannon', 'Quasar Cannon': 'las99quasarcannon',
    'Autocannon': 'ac8autocannon',
    'Grenade_Launcher': 'gl21grenadelauncher', 'Grenade Launcher': 'gl21grenadelauncher',
    'Airburst_Rocket_Launcher': 'rl77airburstrocketlauncher', 'Airburst Rocket Launcher': 'rl77airburstrocketlauncher',
    'Flamethrower': 'flam40flamethrower',
    'Ballistic_Shield_Backpack': 'sh20ballisticshieldbackpack', 'Ballistic Shield Backpack': 'sh20ballisticshieldbackpack',
    'Shield_Generator_Pack': 'sh20shieldgeneratorpack', 'Shield Generator Pack': 'sh20shieldgeneratorpack',
    'Directional_Shield': 'sh51directionalshield', 'Directional Shield': 'sh51directionalshield',
    'Jump_Pack': 'lift850jumppack', 'Jump Pack': 'lift850jumppack',
    'TX-41_Sterilizer': 'tx41sterilizer', 'TX-41 Sterilizer': 'tx41sterilizer',
    'ARC-3_Arc_Thrower': 'arc3arcthrower', 'ARC-3 Arc Thrower': 'arc3arcthrower',
    'UAV_Recon': 'uavrecon',
    'Rocket_Sentry': 'rocketsentry', 'Rocket Sentry': 'rocketsentry',
    'M-102_Fast_Recon_Vehicle': 'fastreconvehicle', 'M-102 Fast Recon Vehicle': 'fastreconvehicle',
    'Expendable_Anti-Tank': 'eat17expendableantitank', 'Expendable Anti-Tank': 'eat17expendableantitank',
    'Anti-Tank_Emplacement': 'eat12antitankemplacement', 'Anti-Tank Emplacement': 'eat12antitankemplacement',
    'Guard_Dog': 'ad334guarddog', 'Guard Dog': 'ad334guarddog',
    'Guard_Dog_Rover': 'axlas5guarddogrover', 'Guard Dog Rover': 'axlas5guarddogrover',
    'Dog_Breath': 'axtx13guarddogdogbreath', 'Dog Breath': 'axtx13guarddogdogbreath',
    'Maxigun': 'maxigun',
    'Laser_Sentry': 'lasersentry', 'Laser Sentry': 'lasersentry',
    'Warp_Pack': 'warppack', 'Warp Pack': 'warppack',
    'Hover_Pack': 'hoverpack', 'Hover Pack': 'hoverpack',
    'C-4_Pack': 'c4pack', 'C-4 Pack': 'c4pack',
    'Reinforce': 'reinforce',
    'Resupply': 'resupply',
    'Supply_Pack': 'supplypack', 'Supply Pack': 'supplypack',
    'K-9': 'k9unit',
    'Patriot_Exosuit': 'exo45patriotexosuit', 'Patriot Exosuit': 'exo45patriotexosuit',
    'Emancipator_Exosuit': 'exo49emancipatorexosuit', 'Emancipator Exosuit': 'exo49emancipatorexosuit',
    'Bastion': 'bastion',
    'Breakthrough': 'breakthrough',
    'Lumberer': 'lumberer',
    'Bullet_Storm': 'bulletstorm', 'Bullet Storm': 'bulletstorm',
    'Hot_Dog': 'hotdog', 'Hot Dog': 'hotdog',
    'Rover': 'rover',
    'MS-11_Solo_Silo': 'ms11solosilo', 'MS-11 Solo Silo': 'ms11solosilo',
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

def try_manual(key):
    for v in (key, key.replace(' ','_'), key.replace('_',' '),
              key.strip()+'_Info', key.strip().replace(' ','_')+'_Info'):
        if v in MANUAL_SEL_ALIAS:
            return MANUAL_SEL_ALIAS[v]
    return None

def try_file(candidate_stems):
    """给定多个候选stem，检查equipment目录里是否存在任意ext，返回第一个命中的stem_lower或None"""
    for st in candidate_stems:
        if not st: continue
        st_low = st.lower()
        if st_low in sel_raw:
            return st_low
        # 也试 _Info 后缀
        st_info = st_low.rsplit('_info',1)[0] if st_low.endswith('_info') else st_low+'_info'
        if st_info in sel_raw:
            return st_info
    return None

def sel_hit_any(key, armor=False):
    """返回: (命中的 normalized_target, source_description) 或 (None, None)"""
    if not key: return None, None
    k = str(key).strip()
    # 1) MANUAL alias
    m = try_manual(k)
    if m and m in sel_raw:
        return m, 'MANUAL_ALIAS->Selenestica'
    # 2) Selenestica to_sel 规范化名
    norm = to_sel_name(k)
    if norm and norm in sel_raw:
        return norm, 'toSelenesticaName'
    # 3) 直接原名精确匹配（大小写不敏感）
    variants = [k, k.replace(' ','_'), k.replace('_',' ')]
    if armor:
        # 护甲再试 "CODE_Info" 和 "CODE"
        variants += [k+'_Info', k+' Info', k.replace(' ','_')+'_Info']
    hit = try_file(variants)
    if hit:
        return hit, f'DirectMatch({k})'
    return None, None

# ============== 1. 武器 ==============
weap_json = json.load(open(os.path.join(ZH_STATS, "weapon-武器.json"), encoding='utf-8-sig'))
weapon_entries = []
def walk_w(o):
    if isinstance(o, dict):
        en = o.get('nameEn')
        cn = o.get('name')
        if en and isinstance(en,str) and re.search(r'[A-Za-z]',en):
            info = en.strip().replace(' ','_')+'_Info'
            weapon_entries.append((cn, en, info))
    elif isinstance(o, list):
        for x in o: walk_w(x)
walk_w(weap_json)

w_hit, w_miss = 0, []
for cn, en, info in sorted(weapon_entries, key=lambda x: x[2]):
    t, src = sel_hit_any(info)
    if t: w_hit += 1
    else: w_miss.append((cn, en, info, to_sel_name(info)))
print(f"[武器] 总数={len(weapon_entries)} 命中={w_hit} 未命中={len(w_miss)}")
for cn,en,info,n in w_miss: print(f"  MISS: {cn!r} en={en!r} key={info!r} norm={n!r}")

# ============== 2. 战备（wiki-data/stratagems.json name）==============
strat_json = json.load(open(os.path.join(WIKI, "stratagems.json"), encoding='utf-8-sig'))
strat_entries = []  # (category, sub, name_en)
def walk_strat(o, cat='', sub=''):
    if isinstance(o, dict):
        nm = o.get('name')
        if nm and isinstance(nm,str) and re.search(r'[A-Za-z]',nm) and len(nm) < 80:
            strat_entries.append((cat, sub, nm))
        for k,v in o.items():
            if isinstance(v,(dict,list)): walk_strat(v, cat or k, sub if cat else k)
    elif isinstance(o, list):
        for x in o: walk_strat(x, cat, sub)
for cat, val in strat_json.items():
    if isinstance(val, dict):
        for subk, lst in val.items():
            if isinstance(lst, list):
                for x in lst:
                    walk_strat(x, cat, subk)
    elif isinstance(val, list):
        for x in val:
            walk_strat(x, cat, 'mission')
# 去重
strat_entries = list({(c,s,n) for c,s,n in strat_entries})

s_hit, s_miss = 0, []
for c,s,name in sorted(strat_entries, key=lambda x: x[2]):
    t, src = sel_hit_any(name)
    if t: s_hit += 1
    else: s_miss.append((c,s,name, to_sel_name(name)))
print(f"\n[战备] 总数={len(strat_entries)} 命中={s_hit} 未命中={len(s_miss)}")
for c,s,name,n in s_miss: print(f"  MISS: [{c}/{s}] {name!r} norm={n!r}")

# ============== 3. 护甲 ==============
armor_json = json.load(open(os.path.join(ZH_STATS, "armor-护甲.json"), encoding='utf-8-sig'))
armor_entries = []
def walk_a(o):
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
    elif isinstance(o, list):
        for x in o: walk_a(x)
for sec in ['light','medium','heavy']:
    obj = armor_json.get(sec, {})
    if isinstance(obj, dict):
        walk_a(obj.get('items', []))
armor_entries = list({(a,b) for a,b in armor_entries})

a_hit, a_miss = 0, []
for code, cn in sorted(armor_entries, key=lambda x: x[0]):
    # 先试精确 CODE_Info / CODE（在equipment里找）
    t, src = sel_hit_any(code, armor=True)
    if t: a_hit += 1
    else: a_miss.append((code, cn, to_sel_name(code)))
print(f"\n[护甲] 总数={len(armor_entries)} 命中={a_hit} 未命中={len(a_miss)}")
for code,cn,n in a_miss: print(f"  MISS: code={code!r} cn={cn!r} norm={n!r}")

# ============== 4. JS写了MANUAL_ALIAS但equipment里没有对应文件的（需要下载）==============
need = {}
for k,v in MANUAL_SEL_ALIAS.items():
    if v not in sel_raw:
        need.setdefault(v, []).append(k)
print(f"\n[需要下载的别名目标文件（{len(need)}个）]:")
for tgt, keys in sorted(need.items()):
    print(f"  images/equipment/{tgt}.webp   <-- 来源键: {keys!r}")
