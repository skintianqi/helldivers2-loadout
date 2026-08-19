"""
v6-final: 正确的三类资产命中率统计和未命中清单输出
直接打印到文件 scripts/v6_report.txt
"""
import os, json, re

ROOT = r"d:\Trae work\超级地球真理部"
ZH_STATS = os.path.join(ROOT, "zh-stats")
WIKI = os.path.join(ROOT, "wiki-data")
EQUIP_DIR = os.path.join(ROOT, "images", "equipment")
OUT = os.path.join(ROOT, "scripts", "v6_report.txt")

# ---- Selenestica / existing images in equipment ----
sel_raw_lower = set()
equip_lower_to_file = {}  # lower_stem -> real_filename (first found)
for f in os.listdir(EQUIP_DIR):
    p = os.path.join(EQUIP_DIR, f)
    if os.path.isfile(p) and f.lower().endswith(('.webp','.png','.jpg')):
        stem = f.rsplit('.', 1)[0]
        sl = stem.lower()
        sel_raw_lower.add(sl)
        equip_lower_to_file.setdefault(sl, f)

def to_sel(s):
    s = re.sub(r'_Info$', '', str(s or ''), flags=re.IGNORECASE)
    return re.sub(r'[^A-Za-z0-9]', '', s).lower()

# ---- MANUAL_ALIASES (same as loadout-visual.html) ----
M_ALIAS = {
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

def hit(key, armor=False):
    """return (target_stem_lower, reason) or (None, None)"""
    if not key: return None, None
    k = str(key).strip()
    # 1) Manual alias
    for v in (k, k.replace(' ','_'), k.replace('_',' '),
              k+'_Info', k.replace(' ','_')+'_Info', k.replace('_',' ')+' Info'):
        if v in M_ALIAS:
            t = M_ALIAS[v].lower()
            if t in sel_raw_lower:
                return t, f'MANUAL[{v}]'
    # 2) Normalized Selenestica name
    n = to_sel(k)
    if n and n in sel_raw_lower:
        return n, 'NormSelenestica'
    # 3) Direct stem variants
    cands = [k, k.replace(' ','_'), k.replace('_',' '),
             k+'_Info', k.replace(' ','_')+'_Info', k.replace('_',' ')+' Info']
    if armor:
        cands += [k, k+' Info', k.replace(' ','_'), k.replace('_',' ')]
    for c in cands:
        cl = c.lower()
        if cl in sel_raw_lower:
            return cl, f'Direct[{c}]'
    # 对于纯code的护甲再试一下 stem 去除 "X-00" 保留其他
    return None, None

# ============ 1. Weapon ============
weap = json.load(open(os.path.join(ZH_STATS, "weapon-武器.json"), encoding='utf-8-sig'))
W = []
def walk_w(o):
    if isinstance(o, dict):
        en = o.get('nameEn')
        cn = o.get('name')
        if en and isinstance(en,str) and re.search(r'[A-Za-z]',en):
            W.append((cn, en, en.strip().replace(' ','_')+'_Info'))
    elif isinstance(o, list):
        for x in o: walk_w(x)
walk_w(weap)

w_hit = 0; w_miss = []
for cn,en,key in sorted(W, key=lambda x: x[2]):
    t, r = hit(key)
    if t: w_hit += 1
    else: w_miss.append((cn,en,key,to_sel(key)))

# ============ 2. Stratagem (from wiki-data/stratagems.json) ============
s_json = json.load(open(os.path.join(WIKI, "stratagems.json"), encoding='utf-8-sig'))
S = []
def walk_s(o, c='', s=''):
    if isinstance(o, dict):
        nm = o.get('name')
        if nm and isinstance(nm,str) and re.search(r'[A-Za-z]',nm) and len(nm)<80:
            S.append((c,s,nm))
        for k,v in o.items():
            if isinstance(v,(dict,list)):
                nc = c or (k if isinstance(o.get(k,''),(list,dict)) else '')
                walk_s(v, nc, s or (c and k if isinstance(v,(list,dict)) else ''))
    elif isinstance(o, list):
        for x in o: walk_s(x, c, s)
for cat, val in s_json.items():
    if isinstance(val, dict):
        for subk, lst in val.items():
            if isinstance(lst, list):
                for x in lst:
                    # 直接在每个 list item 上 walk，cat=cat, subk=subk
                    walk_s(x, cat, subk)
    elif isinstance(val, list):
        for x in val: walk_s(x, cat, 'mission')
S = list({(c,s,n) for c,s,n in S})

s_hit = 0; s_miss = []
for c,s,n in sorted(S, key=lambda x: x[2]):
    t, r = hit(n)
    if t: s_hit += 1
    else: s_miss.append((c,s,n,to_sel(n)))

# ============ 3. Armor ============
a_json = json.load(open(os.path.join(ZH_STATS, "armor-护甲.json"), encoding='utf-8-sig'))
A = []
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
                    for m in re.finditer(r'([A-Z]{1,3}\-?\d+[A-Z]*)', nm):
                        code = m.group(1); break
                if code: break
        if code:
            A.append((code, o.get('name','')))
    elif isinstance(o, list):
        for x in o: walk_a(x)
for sec in ['light','medium','heavy']:
    obj = a_json.get(sec, {})
    if isinstance(obj, dict):
        walk_a(obj.get('items', []))
A = list({(a,b) for a,b in A})

a_hit = 0; a_miss = []
for code,cn in sorted(A, key=lambda x: x[0]):
    t, r = hit(code, armor=True)
    if t: a_hit += 1
    else: a_miss.append((code,cn,to_sel(code)))

# ============ 4. Manual alias files that need download ============
need = {}
for k,v in M_ALIAS.items():
    vl = v.lower()
    if vl not in sel_raw_lower:
        need.setdefault(vl, []).append(k)

# ============ OUTPUT ============
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f"[武器] 总数={len(W)} 命中={w_hit} 未命中={len(w_miss)}\n")
    for cn,en,key,n in w_miss:
        f.write(f"  MISS_W: cn={cn!r} en={en!r} key={key!r} norm={n!r}\n")
    f.write(f"\n[战备] 总数={len(S)} 命中={s_hit} 未命中={len(s_miss)}\n")
    for c,s,nkey,n in s_miss:
        f.write(f"  MISS_S: cat={c}/{s} name={nkey!r} norm={n!r}\n")
    f.write(f"\n[护甲] 总数={len(A)} 命中={a_hit} 未命中={len(a_miss)}\n")
    for code,cn,n in a_miss:
        f.write(f"  MISS_A: code={code!r} cn={cn!r} norm={n!r}\n")
    f.write(f"\n[别名需要下载的] {len(need)} 个目标文件:\n")
    for tgt, keys in sorted(need.items()):
        f.write(f"  NEED: images/equipment/{tgt}.webp  <- alias_keys={keys!r}\n")

# 同时stdout
with open(OUT, encoding='utf-8') as f:
    print(f.read())
print(f"\n=== Report saved to: {OUT} ===")
