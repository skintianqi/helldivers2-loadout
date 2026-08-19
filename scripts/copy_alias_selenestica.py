"""
别名规范化复制脚本：
把 14 个 JS MANUAL_ALIAS 里指向的"去掉空格全小写"规范化名 webp，
从已有的"空格/下划线形式"的同名图片复制过去，
这样 safeImg 里优先级最高的 sel_equip_webp 就能命中。
"""
import os, shutil

ROOT = r"d:\Trae work\超级地球真理部\images\equipment"

# 目标 Selenestica 规范化名 -> 候选源文件列表（按优先级）
COPIES = [
    # target_stem, source_candidates (list of stems without ext)
    ('warppack',      ['Warp Pack', 'Warp_Pack', 'warp pack', 'warp_pack']),
    ('c4pack',        ['C-4 Pack', 'C-4_Pack', 'C4 Pack', 'C 4 Pack', 'c-4 pack']),
    ('lasersentry',    ['Laser Sentry', 'Laser_Sentry', 'LAS-98 Laser Sentry', 'LAS-98_Laser_Sentry']),
    ('hoverpack',      ['Hover Pack', 'Hover_Pack', 'LIFT-860 Hover Pack']),
    ('k9unit',         ['K-9', 'K_9', 'AX K-9']),
    ('supplypack',     ['Supply Pack', 'Supply_Pack']),
    ('resupply',       ['Resupply', 'Supply Drop', 'Supply_Drop']),
    ('hotdog',         ['Hot Dog', 'Hot_Dog', 'AX FLAM-75 Hot Dog', 'AX/FLAM-75 Hot Dog']),
    ('bulletstorm',    ['Bullet Storm', 'Bullet_Storm', 'MGX-42 Bullet Storm', 'MGX-42_Bullet_Storm']),
    ('ms11solosilo',   ['MS-11 Solo Silo', 'MS-11_Solo_Silo', 'MS-11 Solo Silo', 'MS11']),
    ('gsh39shield',    ['G_SH-39_Shield_Info', 'G/SH-39 Shield', 'G/SH-39_Shield_Info', 'G_SH-39 Shield Info']),
    ('hasbarrage',     ['HAS Barrage', 'HAS_Barrage', 'High Altitude Saturation']),
    ('closeairsupport',['Close Air Support', 'Close_Air_Support', 'CAS']),
    ('td220bastionmk16', ['TD-220 Bastion MK XVI', 'TD-220_Bastion_MK_XVI', 'TD-220_Bastion_MK_16', 'Bastion MK']),
    ('sg225spbreakerspraynpray', ['SG-225SP Breaker Spray&Pray Info', 'SG-225SP_Breaker_Spray_Pray_Info', 'SG-225SP Breaker SpraynPray Info', 'SG-225 Breaker', 'SG-225_Breaker_Info']),
    # 补充的 Selenestica 必备别名
    ('reinforce',      ['Reinforce', 'Reinforce Pods', 'Reinforcement Pods']),
    ('bastion',        ['Bastion', 'TD-220 Bastion']),
    ('breakthrough',   ['Breakthrough', 'EXO-55 Breakthrough']),
    ('lumberer',       ['Lumberer', 'EXO-51 Lumberer']),
    ('leveller',       ['Leveller', 'EAT-411 Leveller']),
    ('cremator',       ['Cremator', 'B_FLAM-80_Cremator', 'B/FLAM-80 Cremator']),
    ('defensive',      ['Defensive', 'Defensive Armor']),
    ('offensive',      ['Offensive', 'Offensive Armor']),
    ('rover',          ['Rover', 'AX LAS-5 Rover', 'AX/LAS-5 Rover']),
    ('maxigun',        ['Maxigun', 'M-1000 Maxigun']),
]

def find_source(stem_list):
    """在equipment里找这些stem的任意ext的存在文件"""
    for ext in ('.webp', '.png', '.jpg'):
        for st in stem_list:
            for cand in [st, st.replace(' ','_'), st.replace('_',' ')]:
                p = os.path.join(ROOT, cand+ext)
                if os.path.isfile(p):
                    return p
    return None

done = 0
for tgt_stem, src_list in COPIES:
    src = find_source(src_list)
    # 目标扩展名和源一致
    ext = '.webp'  # 默认生成 webp
    if src:
        ext = os.path.splitext(src)[1].lower() or '.webp'
    tgt_path = os.path.join(ROOT, tgt_stem + '.webp')
    if os.path.isfile(tgt_path):
        print(f"SKIP (exists): {tgt_stem}.webp")
        done += 1
        continue
    if src:
        # 如果源是 webp 就直接复制；否则后面再转
        shutil.copyfile(src, tgt_path)
        print(f"COPY: {os.path.basename(src)} -> {tgt_stem}.webp")
        done += 1
    else:
        print(f"MISS: {tgt_stem} (no source candidates found: {src_list})")
print(f"\nDone: {done}/{len(COPIES)}")
