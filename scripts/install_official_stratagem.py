"""
将 equipment/ 目录下 Selenestica 官方风格的战备图片，
复制到 stratagems/ 目录下并使用标准命名格式，替换 SVG 线条图。

Selenestica 文件名格式（全小写，无分隔符）:
  eagleairstrike.webp -> 标准名: Eagle_Airstrike.webp
  orbital120mmhebarrage.webp -> Orbital_120mm_HE_Barrage.webp
"""
import os
import json
import re
import shutil

BASE = r'd:\Trae work\超级地球真理部'
EQ_DIR = os.path.join(BASE, 'images', 'equipment')
ST_DIR = os.path.join(BASE, 'images', 'stratagems')

selenestica_report = os.path.join(BASE, 'images', 'selenestica_full_download.json')
with open(selenestica_report, encoding='utf-8') as f:
    sfiles = [x['name'] for x in json.load(f)['files'] if x['success']]

# 手动维护：selenestica 小写文件名 -> 标准战备文件名（不含扩展名）
# 先从 download_selenestica_full.py 的 WEAPON_NAME_MAP 反推，再补充战备映射
MANUAL_MAP = {
    # ========== 战备 ==========
    # 飞鹰系列
    'eagle110mmrocketpods.webp': 'Eagle_110mm_Rocket_Pods',
    'eagle500kgbomb.webp': 'Eagle_500kg_Bomb',
    'eagleairstrike.webp': 'Eagle_Airstrike',
    'eagleclusterbomb.webp': 'Eagle_Cluster_Bomb',
    'eaglenapalmstrike.webp': 'Eagle_Napalm_Airstrike',
    'eaglesmokestrike.webp': 'Eagle_Smoke_Strike',
    'eaglestrafingrun.webp': 'Eagle_Strafing_Run',
    # 轨道系列
    'orbital120mmhebarrage.webp': 'Orbital_120mm_HE_Barrage',
    'orbital380mmhebarrage.webp': 'Orbital_380mm_HE_Barrage',
    'orbitalairburststrike.webp': 'Orbital_Airburst_Strike',
    'orbitalemsstrike.webp': 'Orbital_EMS_Strike',
    'orbitalgasstrike.webp': 'Orbital_Gas_Strike',
    'orbitalgatlingbarrage.webp': 'Orbital_Gatling_Barrage',
    'orbitallasercannon.webp': 'Orbital_Laser',
    'orbitalnapalmbarrage.webp': 'Orbital_Napalm_Barrage',
    'orbitalprecisionstrike.webp': 'Orbital_Precision_Strike',
    'orbitalrailcannonstrike.webp': 'Orbital_Railcannon_Strike',
    'orbitalsmokestrike.webp': 'Orbital_Smoke_Strike',
    'orbitalwalkingbarrage.webp': 'Orbital_Walking_Barrage',
    # 炮台/岗哨系列
    'autocannonsentry.webp': 'Autocannon_Sentry',
    'emsmortarsentry.webp': 'EMS_Mortar_Sentry',
    'flamesentry.webp': 'Flame_Sentry',
    'gatlingsentry.webp': 'Gatling_Sentry',  # 也可能叫Machine_Gun_Sentry
    'lasersentry.webp': 'Laser_Sentry',
    'machinegunsentry.webp': 'Machine_Gun_Sentry',
    'mortarsentry.webp': 'Mortar_Sentry',
    'rocketsentry.webp': 'Rocket_Sentry',
    'teslatower.webp': 'Tesla_Tower',
    # 炮台部署（有些战备叫Emplacement）
    'at47antitankemplacement.webp': 'Anti-Tank_Emplacement',
    'eat12antitankemplacement.webp': 'Anti-Tank_Emplacement',
    'hmgemplacement.webp': 'HMG_Emplacement',
    # 背包/装备
    'ballisticshieldbackpack.webp': 'Ballistic_Shield_Backpack',
    'shieldgeneratorrelay.webp': 'Shield_Generator_Relay',
    'directionalshieldpack.webp': 'Directional_Shield',
    'c4pack.webp': 'C-4_Pack',
    'supplypack.webp': 'Supply_Pack',
    'warppack.webp': 'Warp_Pack',
    'lift850jumppack.webp': 'Jump_Pack',
    'hoverpack.webp': 'Hover_Pack',
    'shieldgeneratorpack.webp': 'Shield_Generator_Pack',
    # 其他
    'reinforce.webp': 'Reinforce',
    'resupply.webp': 'Resupply',
    'supplydrop.webp': 'Supply_Drop',
    'hellpod.webp': 'Hellpod',
    'eat17expendableantitank.webp': 'Expendable_Anti-Tank',
    'antipersonnelminefield.webp': 'Anti-Personnel_Minefield',
    'antitankmines.webp': 'Anti-Tank_Mines',
    'incendiarymines.webp': 'Incendiary_Mines',
    'gasmines.webp': 'Gas_Mines',
    'proximitymines.webp': 'Stun_Mines',
    # 载具/机甲
    'fastreconvehicle.webp': 'M-102_Fast_Recon_Vehicle',
    'heavytank.webp': 'Heavy_Tank',
    'ifvmech.webp': 'IFV_Mech',
    'exo45patriotexosuit.webp': 'Patriot_Exosuit',
    'exo49emancipatorexosuit.webp': 'Emancipator_Exosuit',
    # 重型武器（战备中以部署形式出现）
    'ac8autocannon.webp': 'Autocannon',
    'apw1antimaterielrifle.webp': 'Anti-Materiel_Rifle',
    'lasercannon.webp': 'Laser_Cannon',  # 注意：selenestica可能没有单独这个
    'quasarcannon.webp': 'Quasar_Cannon',
    'railcannonstrike.webp': 'Railgun',
    'recoillessrifle.webp': 'Recoilless_Rifle',
    'airburstrocketlauncher.webp': 'Airburst_Rocket_Launcher',
    'grenadelauncher.webp': 'Grenade_Launcher',
    'flamethrower.webp': 'Flamethrower',
    'heavymachinegun.webp': 'Heavy_Machine_Gun',
    'machinegun.webp': 'Machine_Gun',
    'maxigun.webp': 'Maxigun',
    # 无人机/机器人
    'rover.webp': 'Rover',
    'k9unit.webp': 'K-9',
    'ad334guarddog.webp': 'Guard_Dog',
    'axlas5guarddogrover.webp': 'Guard_Dog_Rover',
    'axtx13guarddogdogbreath.webp': 'Dog_Breath',
    # 特殊装备
    'uavrecon.webp': 'UAV_Recon',
    'seismicprobe.webp': 'Seismic_Probe',
    'seismicdisruptor.webp': 'Seismic_Disruptor',
    'disciplinaryshift.webp': 'Disciplinary_Shift',
    'uploadnanoswarm.webp': 'Upload_Nanoswarm',
    'grenadierbattlement.webp': 'Grenadier_Battlement',
    # 强化槽（战备映射中的防御/进攻）
    'defensive.webp': 'Defensive',
    'offensive.webp': 'Offensive',
    # 外骨骼支援武器（Leveller等）
    'leveller.webp': 'Leveller',
    'cremator.webp': 'Cremator',
    'bastion.webp': 'Bastion',
    'breakthrough.webp': 'Breakthrough',
    'lumberer.webp': 'Lumberer',
    'bulletstorm.webp': 'Bullet_Storm',
    # 特殊
    'ms11solosilo.webp': 'MS-11_Solo_Silo',
    'm105guardian.webp': 'M-105_Guardian',
    'hasbarrage.webp': 'HAS_Barrage',
    'b100portableshieldgenerator.webp': 'B-100_Portable_Shield_Generator',
    'td220bastionmk16.webp': 'TD-220_Bastion_MK_XVI',
    'cqc9defoliationtool.webp': 'CQC-9_Defoliation_Tool',
    'spear.webp': 'Spear',
    'speargun.webp': 'Speargun',
    'hotdog.webp': 'Hot_Dog',
    'sterilizer.webp': 'TX-41_Sterilizer',
    'arc3arcthrower.webp': 'ARC-3_Arc_Thrower',
    # 支援直升机
    'closeairsupport.webp': 'Close_Air_Support',
    # 特殊机甲（EXO-49等）
    'emancipator.webp': 'EXO-49_Emancipator',
    'patriot.webp': 'Patriot_Exosuit',
    # 增压和增强槽中的buff图片（增压作为战备显示的情况）
    'armedresupplypods.webp': 'Armed_Resupply_Pods',
    'deadsprint.webp': 'Dead_Sprint',
    'experimentalinfusion.webp': 'Experimental_Infusion',
    'expertextractionpilot.webp': 'Expert_Extraction_Pilot',
    'firebombhellpods.webp': 'Firebomb_Hellpods',
    'flexiblereinforcementbudget.webp': 'Flexible_Reinforcement_Budget',
    'hellpodspaceoptimization.webp': 'Hellpod_Space_Optimization',
    'increasedreinforcementbudget.webp': 'Increased_Reinforcement_Budget',
    'localizationconfusion.webp': 'Localization_Confusion',
    'motivationalshocks.webp': 'Motivational_Shocks',
    'muscleenhancement.webp': 'Muscle_Enhancement',
    # 额外补充（战备中的卫星轨道炮等）
    'railgunturret.webp': 'RX-34_Railcannon_Turret',
}

# 增加别名：标准名的多种变体 -> 同一个复制目标
VARIANT_MAP = {}
for src_sel, dst_std in MANUAL_MAP.items():
    # 所有变体名（空格/下划线互换）也指向同一个目标
    variants = set()
    variants.add(dst_std)
    variants.add(dst_std.replace('_', ' '))
    # 也为所有在stratagems目录存在的小写变体建立映射
    for v in list(variants):
        VARIANT_MAP[v] = dst_std

# 执行复制
copied = 0
skipped_small = 0
errors = []
for sfile in sfiles:
    src_path = os.path.join(EQ_DIR, sfile)
    if not os.path.exists(src_path):
        continue
    src_size = os.path.getsize(src_path)
    if src_size < 5000:
        # 小文件不是游戏截图，跳过（Selenestica的官方图都比较大）
        skipped_small += 1
        continue
    # 找映射
    target_base = MANUAL_MAP.get(sfile)
    if not target_base:
        continue
    # 复制到: 目标名.webp + 目标名（空格）.webp
    targets = set()
    targets.add(f'{target_base}.webp')
    targets.add(f'{target_base.replace("_", " ")}.webp')
    for t in targets:
        dst = os.path.join(ST_DIR, t)
        try:
            shutil.copy2(src_path, dst)
            copied += 1
        except Exception as e:
            errors.append(f'{sfile} -> {t}: {e}')

print(f'Selenestica官方图 (>5KB): 总数{len([x for x in sfiles if os.path.exists(os.path.join(EQ_DIR,x)) and os.path.getsize(os.path.join(EQ_DIR,x))>5000])}')
print(f'Skipped <5KB 小文件: {skipped_small}')
print(f'成功复制到stratagems: {copied}')
if errors:
    print(f'错误: {len(errors)}')
    for e in errors[:5]:
        print(f'  {e}')

# ========== 额外：为存在的Selenestica官方图，同时把它们用标准名复制回equipment目录（大写开头）
# 比如 orbitalprecisionstrike.webp -> Orbital_Precision_Strike.webp 放在equipment目录
eq_copied = 0
for sfile in sfiles:
    src_path = os.path.join(EQ_DIR, sfile)
    if not os.path.exists(src_path) or os.path.getsize(src_path) < 5000:
        continue
    target_base = MANUAL_MAP.get(sfile)
    if not target_base:
        continue
    dst = os.path.join(EQ_DIR, f'{target_base}.webp')
    if not os.path.exists(dst):
        try:
            shutil.copy2(src_path, dst)
            eq_copied += 1
        except Exception as e:
            pass
print(f'\n额外复制到equipment目录（大写标准名）: {eq_copied}')

# ========== 最后统计：战备目录下 <3KB 的文件剩余数量
st_remain_small = 0
st_remain_big = 0
for f in os.listdir(ST_DIR):
    if not f.endswith('.webp'): continue
    sz = os.path.getsize(os.path.join(ST_DIR, f))
    if sz < 3000:
        st_remain_small += 1
    else:
        st_remain_big += 1

print(f'\n最终stratagems目录WEBP: 官方风格(>3KB)={st_remain_big}, SVG线条风格(<3KB)剩余={st_remain_small}')
