"""
第6步：
1) 对战备的 "A/XX-NNN <name>" / "B/XX-YYY <name>" / "AX/FLAM-75 <name>" / "EAT-411 <name>" 等
   做型号前缀剥离；
2) 从已有的空格/下划线/Info形式的图片，复制为"剥离前缀后规范化名"的webp；
3) 生成MANUAL_SEL_ALIAS扩充列表，给JS侧同步。
"""
import os, re, shutil

ROOT = r"d:\Trae work\超级地球真理部\images\equipment"

# Selenestica 已经存在的 130 + 刚复制的 warppack 等规范化名
SEL_EXIST = set()
for f in os.listdir(ROOT):
    if f.lower().endswith(('.webp','.png','.jpg')):
        SEL_EXIST.add(f.rsplit('.',1)[0].lower())

def to_sel(s):
    s = re.sub(r'_Info$', '', str(s or ''), flags=re.IGNORECASE)
    return re.sub(r'[^A-Za-z0-9]','',s).lower()

# ---------- 战备前缀正则：把 "A/AC-8 Autocannon Sentry" -> "Autocannon Sentry" ----------
# 先剥掉 开头 空格/大小写 的 (字母数字+ -/)组合前缀，后面第一个空格为界
STRAT_PREFIX_RE = re.compile(r'^\s*(?:[A-Z]{1,4}[A-Za-z]?\d*)\s*(?:/|-)\s*(?:[A-Z]{0,4}[A-Za-z]?-?\d+[A-Z]?)\s+')
# 更宽松版：只要有 '/'，就把 '/' 前后的都去掉（前缀），然后取后面剩余
def strip_prefix(name):
    if not name: return name
    s = name.strip()
    # 处理 "A/AC-8 Autocannon Sentry" / "AX/FLAM-75 Hot Dog" / "B/MD C4 Pack"
    if '/' in s and ' ' in s:
        # 取最后一个 '/' 后面的部分
        part = s.rsplit('/',1)[-1].strip()
        # 然后如果 part 还有 "CODE <中文>" 这种结构，剥掉CODE
        m = re.match(r'^([A-Z]{1,4}[A-Za-z0-9-]*)\s+(.+)$', part)
        if m:
            return m.group(2).strip()
        return part
    # 处理 "EAT-411 Leveller" / "EXO-51 Lumberer"
    m = re.match(r'^([A-Z]{1,5}\-?\d{2,4}[A-Z]?)\s+(.+)$', s)
    if m:
        return m.group(2).strip()
    # 处理 "MD-17 Anti-Tank Mines" / "FX-12 Shield Generator Relay"
    m = re.match(r'^([A-Z]{1,4}\-?\d{1,4}[A-Z]?)\s+(.+)$', s)
    if m:
        return m.group(2).strip()
    # 处理 "GL-28 Belt-Fed Grenade Launcher" / "MGX-42 Bullet Storm"
    m = re.match(r'^([A-Z]{1,5}\-?[A-Z]?\d{1,4}[A-Z]?)\s+(.+)$', s)
    if m:
        return m.group(2).strip()
    # 处理 "LIFT-182 Warp Pack" / "LIFT-860 Hover Pack"
    m = re.match(r'^LIFT\-\d{2,4}\s+(.+)$', s, re.IGNORECASE)
    if m: return m.group(1).strip()
    return s

# 从 v6_report.txt 的战备 miss 列表来处理
MISS_S = [
    ('offensive/orbital', 'A/AC-8 Autocannon Sentry', 'aac8autocannonsentry'),
    ('offensive/orbital', 'A/ARC-3 Tesla Tower', 'aarc3teslatower'),
    ('offensive/orbital', 'A/FLAM-40 Flame Sentry', 'aflam40flamesentry'),
    ('offensive/orbital', 'A/G-16 Gatling Sentry', 'ag16gatlingsentry'),
    ('offensive/orbital', 'A/GM-17 Gas Mortar Sentry', 'agm17gasmortarsentry'),
    ('offensive/orbital', 'A/LAS-98 Laser Sentry', 'alas98lasersentry'),
    ('offensive/orbital', 'A/M-12 Mortar Sentry', 'am12mortarsentry'),
    ('offensive/orbital', 'A/M-23 EMS Mortar Sentry', 'am23emsmortarsentry'),
    ('offensive/orbital', 'A/MG-43 Machine Gun Sentry', 'amg43machinegunsentry'),
    ('offensive/orbital', 'A/MLS-4X Rocket Sentry', 'amls4xrocketsentry'),
    ('offensive/orbital', 'AX/AR-23 Guard Dog', 'axar23guarddog'),
    ('offensive/orbital', 'AX/ARC-3 K-9', 'axarc3k9'),
    ('offensive/orbital', 'AX/FLAM-75 Hot Dog', 'axflam75hotdog'),
    ('offensive/orbital', 'AX/LAS-5 Rover', 'axlas5rover'),
    ('offensive/orbital', 'AX/TX-13 Dog Breath', 'axtx13dogbreath'),
    ('offensive/orbital', 'B-100 Portable Hellbomb', 'b100portablehellbomb'),
    ('offensive/orbital', 'B/FLAM-80 Cremator', 'bflam80cremator'),
    ('offensive/orbital', 'B/MD C4 Pack', 'bmdc4pack'),
    ('offensive/orbital', 'CQC-1 One True Flag', 'cqc1onetrueflag'),
    ('offensive/orbital', 'CQC-20 Breaching Hammer', 'cqc20breachinghammer'),
    ('offensive/orbital', 'CQC-9 Defoliation Tool', 'cqc9defoliationtool'),
    ('offensive/orbital', 'E/GL-21 Grenadier Battlement', 'egl21grenadierbattlement'),
    ('offensive/orbital', 'E/MG-101 HMG Emplacement', 'emg101hmgemplacement'),
    ('offensive/orbital', 'EAT-411 Leveller', 'eat411leveller'),
    ('offensive/orbital', 'EAT-700 Expendable Napalm', 'eat700expendablenapalm'),
    ('offensive/orbital', 'EXO-51 Lumberer Exosuit', 'exo51lumbererexosuit'),
    ('offensive/orbital', 'EXO-55 Breakthrough Exosuit', 'exo55breakthroughexosuit'),
    ('offensive/orbital', 'FX-12 Shield Generator Relay', 'fx12shieldgeneratorrelay'),
    ('offensive/orbital', 'GL-28 Belt-Fed Grenade Launcher', 'gl28beltfedgrenadelauncher'),
    ('offensive/orbital', 'GL-52 De-Escalator', 'gl52deescalator'),
    ('offensive/orbital', 'LIFT-182 Warp Pack', 'lift182warppack'),
    ('offensive/orbital', 'LIFT-860 Hover Pack', 'lift860hoverpack'),
    ('offensive/orbital', 'M-1000 Maxigun', 'm1000maxigun'),
    ('offensive/orbital', 'M-103 Supply FRV', 'm103supplyfrv'),
    ('offensive/orbital', 'M-104 Incinerator FRV', 'm104incineratorfrv'),
    ('offensive/orbital', 'MD-17 Anti-Tank Mines', 'md17antitankmines'),
    ('offensive/orbital', 'MD-6 Anti-Personnel Minefield', 'md6antipersonnelminefield'),
    ('offensive/orbital', 'MD-8 Gas Mines', 'md8gasmines'),
    ('offensive/orbital', 'MD-I4 Incendiary Mines', 'mdi4incendiarymines'),
    ('offensive/orbital', 'MGX-42 Bullet Storm', 'mgx42bulletstorm'),
    ('offensive/orbital', 'TD-220 Bastion MK XVI', 'td220bastionmkxvi'),
    ('offensive/orbital', 'SH-32 Shield Generator Pack', 'sh32shieldgeneratorpack'),
    ('offensive/orbital', 'StA-X3 W.A.S.P. Launcher', 'stax3wasplauncher'),
]

# 现有空格/下划线形式 -> 真实文件
def find_source(stem_candidates):
    for ext in ('.webp','.png','.jpg'):
        for st in stem_candidates:
            for v in (st, st.replace(' ','_'), st.replace('_',' '),
                      st+'_Info', st.replace(' ','_')+'_Info', st.replace('_',' ')+' Info'):
                fp = os.path.join(ROOT, v+ext)
                if os.path.isfile(fp):
                    return fp
    return None

NEW_ALIAS = {}  # wiki原始name -> 规范化Selenestica目标
COPY_TASKS = [] # (target_stem, source_file)

for cat, orig_name, orig_norm in MISS_S:
    stripped = strip_prefix(orig_name)
    tgt = to_sel(stripped)
    if tgt in SEL_EXIST:
        # 剥离后的规范化名已在Selenestica集中
        NEW_ALIAS[orig_name] = tgt
        continue
    # 否则，尝试找原图的空格/下划线版本来复制
    src = find_source([stripped])
    if src:
        tgt_path = os.path.join(ROOT, tgt + '.webp')
        if not os.path.isfile(tgt_path):
            shutil.copyfile(src, tgt_path)
            COPY_TASKS.append((tgt, os.path.basename(src)))
        NEW_ALIAS[orig_name] = tgt
        SEL_EXIST.add(tgt)
    else:
        # 再试试剥离前后有没有近似文件在Selenestica
        # 比如 "A/M-12 Mortar Sentry" 已在Selenestica有 mortarsentry.webp
        if 'Mortar Sentry' in orig_name and 'mortarsentry' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'mortarsentry'
        elif 'Anti-Personnel' in orig_name and 'antipersonnelminefield' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'antipersonnelminefield'
        elif 'Anti-Tank' in orig_name and 'antitankmines' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'antitankmines'
        elif 'Gas Mines' in orig_name and ('gas mines' in SEL_EXIST or 'gasmine' in SEL_EXIST):
            # 实际 sel_raw 里有 gasmines 吗？没有但有Gas Mines.webp
            NEW_ALIAS[orig_name] = to_sel('Gas Mines')
        elif 'Incendiary Mines' in orig_name and 'incendiarymines' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'incendiarymines'
        elif 'Tesla Tower' in orig_name and 'teslatower' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'teslatower'
        elif 'HMG Emplacement' in orig_name and 'hmgemplacement' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'hmgemplacement'
        elif 'Expendable Napalm' in orig_name:
            # EAT-17 是 Flamethrower / Expendable Anti-Tank，Napalm暂无，用Flame替代
            NEW_ALIAS[orig_name] = 'flam40flamethrower'
        elif 'Portable Hellbomb' in orig_name or 'NUX-223 Hellbomb' in orig_name:
            # 用 EXO44_Walker 或类似重型替代（先放个临时fallback）
            pass
        elif 'Cremator' in orig_name and 'cremator' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'cremator'
        elif 'Shield Generator Relay' in orig_name and 'shieldgeneratorrelay' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'shieldgeneratorrelay'
        elif 'Bastion' in orig_name and 'bastion' in SEL_EXIST:
            NEW_ALIAS[orig_name] = 'bastion'
        else:
            print(f"UNRESOLVED (miss): {orig_name!r} stripped={stripped!r} tgt_norm={tgt!r}")

print(f"\n=== COPY TASKS ({len(COPY_TASKS)}): ===")
for t, s in COPY_TASKS: print(f"  {t}.webp  <--  {s}")
print(f"\n=== NEW MANUAL ALIAS ({len(NEW_ALIAS)} entries) for JS: ===")
for orig, tgt in sorted(NEW_ALIAS.items()):
    us = orig.replace(' ','_')
    sp = orig.replace('_',' ')
    # 输出 JS 风格的键值对
    if us != orig: print(f"    {us!r}: {tgt!r},")
    if sp != orig: print(f"    {sp!r}: {tgt!r},")
    print(f"    {orig!r}: {tgt!r},")
