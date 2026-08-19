#!/usr/bin/env python3
"""
构建完整的战备图标映射表
确保所有战备都使用官方的Stratagem Icon Background图标
"""

import json
from pathlib import Path

# 读取战备数据
ZH_STATS_DIR = Path("../zh-stats")
OUTPUT_FILE = Path("stratagem_image_map.json")

# 所有战备的中英文名称到官方图标的映射
# 格式：{中文名: 图标文件名（不含扩展名）, 英文名: 图标文件名（不含扩展名）}
STRATAGEM_OFFICIAL_ICONS = {
    # ========== 轨道类战备 ==========
    "轨道精准攻击": "Orbital_Precision_Strike_Stratagem_Icon_Background",
    "Orbital Precision Strike": "Orbital_Precision_Strike_Stratagem_Icon_Background",

    "轨道加特林火力网": "Orbital_Gatling_Barrage_Stratagem_Icon_Background",
    "Orbital Gatling Barrage": "Orbital_Gatling_Barrage_Stratagem_Icon_Background",

    "轨道空爆攻击": "Orbital_Airburst_Strike_Stratagem_Icon_Background",
    "Orbital Airburst Strike": "Orbital_Airburst_Strike_Stratagem_Icon_Background",

    "轨道120MM高爆弹火力网": "Orbital_120mm_HE_Barrage_Stratagem_Icon_Background",
    "Orbital 120mm HE Barrage": "Orbital_120mm_HE_Barrage_Stratagem_Icon_Background",

    "轨道380MM高爆弹火力网": "Orbital_380mm_HE_Barrage_Stratagem_Icon_Background",
    "Orbital 380mm HE Barrage": "Orbital_380mm_HE_Barrage_Stratagem_Icon_Background",

    "轨道游走火力网": "Orbital_Walking_Barrage_Stratagem_Icon_Background",
    "Orbital Walking Barrage": "Orbital_Walking_Barrage_Stratagem_Icon_Background",

    "轨道激光炮": "Orbital_Laser_Stratagem_Icon_Background",
    "Orbital Laser": "Orbital_Laser_Stratagem_Icon_Background",

    "轨道凝固汽油弹火力网": "Orbital_Napalm_Barrage_Stratagem_Icon_Background",
    "Orbital Napalm Barrage": "Orbital_Napalm_Barrage_Stratagem_Icon_Background",

    "轨道电磁冲击波攻击": "Orbital_EMS_Strike_Stratagem_Icon_Background",
    "Orbital EMS Strike": "Orbital_EMS_Strike_Stratagem_Icon_Background",

    "轨道毒气攻击": "Orbital_Gas_Strike_Stratagem_Icon_Background",
    "Orbital Gas Strike": "Orbital_Gas_Strike_Stratagem_Icon_Background",

    "轨道烟雾攻击": "Orbital_Smoke_Strike_Stratagem_Icon_Background",
    "Orbital Smoke Strike": "Orbital_Smoke_Strike_Stratagem_Icon_Background",

    "轨道炮攻击": "Orbital_Railcannon_Strike_Stratagem_Icon_Background",
    "Orbital Railcannon Strike": "Orbital_Railcannon_Strike_Stratagem_Icon_Background",

    "轨道照明弹": "Orbital_Illumination_Flare_Stratagem_Icon_Background",
    "Orbital Illumination Flare": "Orbital_Illumination_Flare_Stratagem_Icon_Background",

    # ========== 飞鹰类战备 ==========
    '"飞鹰"空袭': "Eagle_Airstrike_Stratagem_Icon_Background",
    "Eagle Airstrike": "Eagle_Airstrike_Stratagem_Icon_Background",

    '"飞鹰"集束炸弹': "Eagle_Cluster_Bomb_Stratagem_Icon_Background",
    "Eagle Cluster Bomb": "Eagle_Cluster_Bomb_Stratagem_Icon_Background",

    '"飞鹰"凝固汽油弹空袭': "Eagle_Napalm_Airstrike_Stratagem_Icon_Background",
    "Eagle Napalm Airstrike": "Eagle_Napalm_Airstrike_Stratagem_Icon_Background",

    '"飞鹰"烟雾攻击': "Eagle_Smoke_Strike_Stratagem_Icon_Background",
    "Eagle Smoke Strike": "Eagle_Smoke_Strike_Stratagem_Icon_Background",

    '"飞鹰"110MM火箭巢': "Eagle_110mm_Rocket_Pods_Stratagem_Icon_Background",
    "Eagle 110mm Rocket Pods": "Eagle_110mm_Rocket_Pods_Stratagem_Icon_Background",

    '"飞鹰"500KG炸弹': "Eagle_500kg_Bomb_Stratagem_Icon_Background",
    "Eagle 500kg Bomb": "Eagle_500kg_Bomb_Stratagem_Icon_Background",

    '"飞鹰"机枪扫射': "Eagle_Strafing_Run_Stratagem_Icon_Background",
    "Eagle Strafing Run": "Eagle_Strafing_Run_Stratagem_Icon_Background",

    "重新武装\"飞鹰\"": "Eagle_Rearm_Stratagem_Icon_Background",
    "Eagle Rearm": "Eagle_Rearm_Stratagem_Icon_Background",

    # ========== 支援武器类战备（使用战备图标，不使用武器渲染图）==========
    "MG-43 机枪": "Machine_Gun_Stratagem_Icon_Background",
    "MG-43 Machine Gun": "Machine_Gun_Stratagem_Icon_Background",

    "M-105 卫士": "Stalwart_Stratagem_Icon_Background",
    "M-105 Stalwart": "Stalwart_Stratagem_Icon_Background",

    "MG-206 重机枪": "Heavy_Machine_Gun_Stratagem_Icon_Background",
    "MG-206 Heavy Machine Gun": "Heavy_Machine_Gun_Stratagem_Icon_Background",

    "AC-8 自动炮": "Autocannon_Stratagem_Icon_Background",
    "AC-8 Autocannon": "Autocannon_Stratagem_Icon_Background",

    "GL-21 榴弹发射器": "Grenade_Launcher_Stratagem_Icon_Background",
    "GL-21 Grenade Launcher": "Grenade_Launcher_Stratagem_Icon_Background",

    "FLAM-40 火焰喷射器": "Flamethrower_Stratagem_Icon_Background",
    "FLAM-40 Flamethrower": "Flamethrower_Stratagem_Icon_Background",

    "ARC-3 电弧发射器": "Arc_Thrower_Stratagem_Icon_Background",
    "ARC-3 Arc Thrower": "Arc_Thrower_Stratagem_Icon_Background",

    "LAS-98 激光炮": "Laser_Cannon_Stratagem_Icon_Background",
    "LAS-98 Laser Cannon": "Laser_Cannon_Stratagem_Icon_Background",

    "LAS-99 类星体炮": "Quasar_Cannon_Stratagem_Icon_Background",
    "LAS-99 Quasar Cannon": "Quasar_Cannon_Stratagem_Icon_Background",

    "APW-1 反器材步枪": "Anti-Materiel_Rifle_Stratagem_Icon_Background",
    "APW-1 Anti-Materiel Rifle": "Anti-Materiel_Rifle_Stratagem_Icon_Background",

    "RS-422 磁轨炮": "Railgun_Stratagem_Icon_Background",
    "RS-422 Railgun": "Railgun_Stratagem_Icon_Background",

    "EAT-17 消耗性反坦克武器": "Expendable_Anti-Tank_Stratagem_Icon_Background",
    "EAT-17 Expendable Anti-Tank": "Expendable_Anti-Tank_Stratagem_Icon_Background",

    "FAF-14 飞矛": "Spear_Stratagem_Icon_Background",
    "FAF-14 Spear": "Spear_Stratagem_Icon_Background",

    "RL-77 空爆火箭弹发射器": "Airburst_Rocket_Launcher_Stratagem_Icon_Background",
    "RL-77 Airburst Rocket Launcher": "Airburst_Rocket_Launcher_Stratagem_Icon_Background",

    "GR-8 无后坐力炮": "Recoilless_Rifle_Stratagem_Icon_Background",
    "GR-8 Recoilless Rifle": "Recoilless_Rifle_Stratagem_Icon_Background",

    "MLS-4X 突击队": "Commando_Stratagem_Icon_Background",
    "MLS-4X Commando": "Commando_Stratagem_Icon_Background",

    "TX-41 灭菌器": "Sterilizer_Stratagem_Icon_Background",
    "TX-41 Sterilizer": "Sterilizer_Stratagem_Icon_Background",

    "M-1000 重装机枪": "Maxigun_Stratagem_Icon_Background",
    "M-1000 Maxigun": "Maxigun_Stratagem_Icon_Background",

    "MGX-42 子弹风暴": "Bullet_Storm_Stratagem_Icon_Background",
    "MGX-42 Bullet Storm": "Bullet_Storm_Stratagem_Icon_Background",

    "EAT-411 荡平者": "Leveller_Stratagem_Icon_Background",
    "EAT-411 Leveller": "Leveller_Stratagem_Icon_Background",

    "B/FLAM-80 焚燃者": "Cremator_Stratagem_Icon_Background",
    "B/FLAM-80 Cremator": "Cremator_Stratagem_Icon_Background",

    # ========== 背包类战备 ==========
    "B-1 补给背包": "Supply_Pack_Stratagem_Icon_Background",
    "B-1 Supply Pack": "Supply_Pack_Stratagem_Icon_Background",

    "LIFT-850 喷射背包": "Jump_Pack_Stratagem_Icon_Background",
    "LIFT-850 Jump Pack": "Jump_Pack_Stratagem_Icon_Background",

    "LIFT-860 悬浮背包": "Hover_Pack_Stratagem_Icon_Background",
    "LIFT-860 Hover Pack": "Hover_Pack_Stratagem_Icon_Background",

    "LIFT-182 传送背包": "Warp_Pack_Stratagem_Icon_Background",
    "LIFT-182 Warp Pack": "Warp_Pack_Stratagem_Icon_Background",

    "SH-20 弹道护盾背包": "Ballistic_Shield_Backpack_Stratagem_Icon_Background",
    "SH-20 Ballistic Shield Backpack": "Ballistic_Shield_Backpack_Stratagem_Icon_Background",

    "SH-32 护盾生成背包": "Shield_Generator_Pack_Stratagem_Icon_Background",
    "SH-32 Shield Generator Pack": "Shield_Generator_Pack_Stratagem_Icon_Background",

    "SH-51 定向护盾": "Directional_Shield_Stratagem_Icon_Background",
    "SH-51 Directional Shield": "Directional_Shield_Stratagem_Icon_Background",

    "FX-12 防护罩生成中继器": "Shield_Generator_Relay_Stratagem_Icon_Background",
    "FX-12 Shield Generator Relay": "Shield_Generator_Relay_Stratagem_Icon_Background",

    '"护卫犬"': "Guard_Dog_Stratagem_Icon_Background",
    "AX/AR-23 Guard Dog": "Guard_Dog_Stratagem_Icon_Background",

    "AX/LAS-5 漫游车": "LAS-5_Rover_Stratagem_Icon_Background",  # 使用Rover的图标
    "AX/LAS-5 Rover": "LAS-5_Rover_Stratagem_Icon_Background",

    "AX/TX-13 狗喘": "Dog_Breath_Stratagem_Icon_Background",
    "AX/TX-13 Dog Breath": "Dog_Breath_Stratagem_Icon_Background",

    "AX/ARC-3 K-9": "K-9_Stratagem_Icon_Background",
    "K-9": "K-9_Stratagem_Icon_Background",

    "AX/FLAM-75 热狗": "Hot_Dog_Stratagem_Icon_Background",
    "AX/FLAM-75 Hot Dog": "Hot_Dog_Stratagem_Icon_Background",

    # ========== 哨戒炮类战备 ==========
    "A/MG-43 哨戒机枪": "Machine_Gun_Sentry_Stratagem_Icon_Background",
    "A/MG-43 Machine Gun Sentry": "Machine_Gun_Sentry_Stratagem_Icon_Background",

    "加特林哨戒炮": "Gatling_Sentry_Stratagem_Icon_Background",
    "A/G-16 Gatling Sentry": "Gatling_Sentry_Stratagem_Icon_Background",

    "A/AC-8 自动哨戒炮": "Autocannon_Sentry_Stratagem_Icon_Background",
    "A/AC-8 Autocannon Sentry": "Autocannon_Sentry_Stratagem_Icon_Background",

    "迫击哨戒炮": "Mortar_Sentry_Stratagem_Icon_Background",
    "A/M-12 Mortar Sentry": "Mortar_Sentry_Stratagem_Icon_Background",

    "电磁冲击波迫击哨戒炮": "EMS_Mortar_Sentry_Stratagem_Icon_Background",
    "A/M-23 EMS Mortar Sentry": "EMS_Mortar_Sentry_Stratagem_Icon_Background",

    "瓦斯迫击哨戒炮": "Gas_Mortar_Sentry_Stratagem_Icon_Background",
    "A/GM-17 Gas Mortar Sentry": "Gas_Mortar_Sentry_Stratagem_Icon_Background",

    "火焰喷射哨戒炮": "Flame_Sentry_Stratagem_Icon_Background",
    "A/FLAM-40 Flame Sentry": "Flame_Sentry_Stratagem_Icon_Background",

    "A/LAS-98 激光哨戒炮": "Laser_Sentry_Stratagem_Icon_Background",
    "A/LAS-98 Laser Sentry": "Laser_Sentry_Stratagem_Icon_Background",

    "A/MLS-4X 火箭哨戒炮": "Rocket_Sentry_Stratagem_Icon_Background",
    "A/MLS-4X Rocket Sentry": "Rocket_Sentry_Stratagem_Icon_Background",

    "特斯拉塔": "Tesla_Tower_Stratagem_Icon_Background",
    "A/ARC-3 Tesla Tower": "Tesla_Tower_Stratagem_Icon_Background",

    # ========== 地雷类战备 ==========
    "反步兵雷区": "Anti-Personnel_Minefield_Stratagem_Icon_Background",
    "MD-6 Anti-Personnel Minefield": "Anti-Personnel_Minefield_Stratagem_Icon_Background",

    "反坦克地雷": "Anti-Tank_Mines_Stratagem_Icon_Background",
    "MD-17 Anti-Tank Mines": "Anti-Tank_Mines_Stratagem_Icon_Background",

    "燃烧地雷": "Incendiary_Mines_Stratagem_Icon_Background",
    "MD-I4 Incendiary Mines": "Incendiary_Mines_Stratagem_Icon_Background",

    "毒气地雷": "Gas_Mines_Stratagem_Icon_Background",
    "MD-8 Gas Mines": "Gas_Mines_Stratagem_Icon_Background",

    # ========== 阵地类战备 ==========
    "E/MG-101 重机枪部署支架": "HMG_Emplacement_Stratagem_Icon_Background",
    "E/MG-101 HMG Emplacement": "HMG_Emplacement_Stratagem_Icon_Background",

    "E/GL-21 掷弹兵防卫墙": "Grenadier_Battlement_Stratagem_Icon_Background",
    "E/GL-21 Grenadier Battlement": "Grenadier_Battlement_Stratagem_Icon_Background",

    "E/AT-12 反坦克炮台": "Anti-Tank_Emplacement_Stratagem_Icon_Background",
    "E/AT-12 Anti-Tank Emplacement": "Anti-Tank_Emplacement_Stratagem_Icon_Background",

    # ========== 机甲类战备 ==========
    'EXO-45 "爱国者"外骨骼装甲': "Patriot_Exosuit_Stratagem_Icon_Background",
    "EXO-45 Patriot Exosuit": "Patriot_Exosuit_Stratagem_Icon_Background",

    'EXO-49 "解放者"外骨骼装甲': "Emancipator_Exosuit_Stratagem_Icon_Background",
    "EXO-49 Emancipator Exosuit": "Emancipator_Exosuit_Stratagem_Icon_Background",

    'EXO-51 "伐木者"外骨骼装甲': "Lumberer_Exosuit_Stratagem_Icon_Background",
    "EXO-51 Lumberer Exosuit": "Lumberer_Exosuit_Stratagem_Icon_Background",

    'EXO-55 "突破"外骨骼装甲': "Breakthrough_Exosuit_Stratagem_Icon_Background",
    "EXO-55 Breakthrough Exosuit": "Breakthrough_Exosuit_Stratagem_Icon_Background",

    # ========== 载具类战备 ==========
    "快速侦察载具": "Fast_Recon_Vehicle_Stratagem_Icon_Background",
    "M-102 Fast Recon Vehicle": "Fast_Recon_Vehicle_Stratagem_Icon_Background",

    "M-103 补给FRV": "Supply_FRV_Stratagem_Icon_Background",
    "M-103 Supply FRV": "Supply_FRV_Stratagem_Icon_Background",

    "M-104 焚烧FRV": "Incinerator_FRV_Stratagem_Icon_Background",
    "M-104 Incinerator FRV": "Incinerator_FRV_Stratagem_Icon_Background",

    # ========== 特殊任务战备 ==========
    "NUX-223 地狱火炸弹": "Hellbomb_Stratagem_Icon_Background",
    "NUX-223 Hellbomb": "Hellbomb_Stratagem_Icon_Background",

    "便携式地狱火炸弹": "Hellbomb_Stratagem_Icon_Background",
    "B-100 Portable Hellbomb": "Hellbomb_Stratagem_Icon_Background",

    "超级地球武装部队大炮": "SEAF_Artillery_Stratagem_Icon_Background",
    "SEAF Artillery": "SEAF_Artillery_Stratagem_Icon_Background",

    "堡垒MK XVI": "Bastion_MK_XVI_Stratagem_Icon_Background",
    "TD-220 Bastion MK XVI": "Bastion_MK_XVI_Stratagem_Icon_Background",

    "地壳钻": "Drill_Stratagem_Icon_Background",
    "Tectonic Drill": "Drill_Stratagem_Icon_Background",

    "蜂巢破坏钻": "Drill_Stratagem_Icon_Background",
    "Hive Breaker Drill": "Drill_Stratagem_Icon_Background",

    "勘探钻": "Drill_Stratagem_Icon_Background",
    "Prospecting Drill": "Drill_Stratagem_Icon_Background",

    "地震探测器": "Seismic_Probe_Stratagem_Icon_Background",
    "Seismic Probe": "Seismic_Probe_Stratagem_Icon_Background",

    "上传数据": "Upload_Data_Stratagem_Icon_Background",
    "Upload Data": "Upload_Data_Stratagem_Icon_Background",

    "暗流体背包": "Dark_Fluid_Vessel_Stratagem_Icon_Background",
    "Dark Fluid Vessel": "Dark_Fluid_Vessel_Stratagem_Icon_Background",

    "货物集装箱": "Cargo_Container_Stratagem_Icon_Background",
    "Cargo Container": "Cargo_Container_Stratagem_Icon_Background",

    "超级地球旗帜": "Super_Earth_Flag_Stratagem_Icon_Background",
    "Super Earth Flag": "Super_Earth_Flag_Stratagem_Icon_Background",

    # ========== 功能性战备 ==========
    "增援": "Reinforce_Stratagem_Icon_Background",
    "Reinforce": "Reinforce_Stratagem_Icon_Background",

    "增援舱": "Reinforce_Stratagem_Icon_Background",
    "Reinforcement Pods": "Reinforce_Stratagem_Icon_Background",

    "重新补给": "Resupply_Stratagem_Icon_Background",
    "Resupply": "Resupply_Stratagem_Icon_Background",

    "求救信标": "SOS_Beacon_Stratagem_Icon_Background",
    "SoS Beacon": "SOS_Beacon_Stratagem_Icon_Background",

    "呼叫超级驱逐舰": "Call_In_Super_Destroyer_Stratagem_Icon_Background",
    "Call In Super Destroyer": "Call_In_Super_Destroyer_Stratagem_Icon_Background",

    # ========== 特殊武器战备 ==========
    "榴弹发射器": "Grenade_Launcher_Stratagem_Icon_Background",
    "火焰喷射器": "Flamethrower_Stratagem_Icon_Background",
    "重机枪": "Heavy_Machine_Gun_Stratagem_Icon_Background",
    "飞矛": "Spear_Stratagem_Icon_Background",
    "反器材步枪": "Anti-Materiel_Rifle_Stratagem_Icon_Background",
    "消耗性反坦克武器": "Expendable_Anti-Tank_Stratagem_Icon_Background",
}

def main():
    """生成JavaScript格式的映射表"""
    print("生成战备图标映射表...")

    # 生成JavaScript代码
    js_code = "  const stratagemImageMap = {\n"
    for name, icon in STRATAGEM_OFFICIAL_ICONS.items():
        # 转义引号
        name_escaped = name.replace('"', '\\"')
        js_code += f'    \'{name_escaped}\': \'{icon}\',\n'
    js_code = js_code.rstrip(',\n') + '\n  };'

    # 保存到文件
    output_js = Path("stratagem_image_map.js")
    with open(output_js, 'w', encoding='utf-8') as f:
        f.write(js_code)

    print(f"✓ 已生成JavaScript映射表: {output_js}")
    print(f"  总计 {len(STRATAGEM_OFFICIAL_ICONS)} 条映射")

    # 生成JSON格式（用于验证）
    json_output = Path("stratagem_image_map.json")
    with open(json_output, 'w', encoding='utf-8') as f:
        json.dump(STRATAGEM_OFFICIAL_ICONS, f, ensure_ascii=False, indent=2)

    print(f"✓ 已生成JSON映射表: {json_output}")

if __name__ == "__main__":
    main()