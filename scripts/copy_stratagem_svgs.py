#!/usr/bin/env python3
"""
将新下载的战备图标SVG文件复制到stratagems目录
并确保文件名格式正确
"""

import shutil
from pathlib import Path

# 配置
EQUIPMENT_DIR = Path("../images/equipment")
STRATAGEMS_DIR = Path("../images/stratagems")

# 新下载的战备图标SVG文件列表（从equipment目录复制到stratagems目录）
STRATAGEM_SVG_FILES = [
    # 轨道类战备
    "Orbital_Precision_Strike_Stratagem_Icon_Background.svg",
    "Orbital_Gatling_Barrage_Stratagem_Icon_Background.svg",
    "Orbital_Airburst_Strike_Stratagem_Icon_Background.svg",
    "Orbital_120mm_HE_Barrage_Stratagem_Icon_Background.svg",
    "Orbital_380mm_HE_Barrage_Stratagem_Icon_Background.svg",
    "Orbital_Walking_Barrage_Stratagem_Icon_Background.svg",
    "Orbital_Laser_Stratagem_Icon_Background.svg",
    "Orbital_Napalm_Barrage_Stratagem_Icon_Background.svg",
    "Orbital_EMS_Strike_Stratagem_Icon_Background.svg",
    "Orbital_Gas_Strike_Stratagem_Icon_Background.svg",
    "Orbital_Smoke_Strike_Stratagem_Icon_Background.svg",
    "Orbital_Railcannon_Strike_Stratagem_Icon_Background.svg",
    "Orbital_Illumination_Flare_Stratagem_Icon_Background.svg",
    
    # 飞鹰类战备
    "Eagle_Airstrike_Stratagem_Icon_Background.svg",
    "Eagle_Cluster_Bomb_Stratagem_Icon_Background.svg",
    "Eagle_Napalm_Airstrike_Stratagem_Icon_Background.svg",
    "Eagle_Smoke_Strike_Stratagem_Icon_Background.svg",
    "Eagle_110mm_Rocket_Pods_Stratagem_Icon_Background.svg",
    "Eagle_500kg_Bomb_Stratagem_Icon_Background.svg",
    "Eagle_Strafing_Run_Stratagem_Icon_Background.svg",
    "Eagle_Rearm_Stratagem_Icon_Background.svg",
    
    # 支援武器类战备
    "Machine_Gun_Stratagem_Icon_Background.svg",
    "Stalwart_Stratagem_Icon_Background.svg",
    "Heavy_Machine_Gun_Stratagem_Icon_Background.svg",
    "Autocannon_Stratagem_Icon_Background.svg",
    "Grenade_Launcher_Stratagem_Icon_Background.svg",
    "Flamethrower_Stratagem_Icon_Background.svg",
    "Arc_Thrower_Stratagem_Icon_Background.svg",
    "Laser_Cannon_Stratagem_Icon_Background.svg",
    "Quasar_Cannon_Stratagem_Icon_Background.svg",
    "Anti-Materiel_Rifle_Stratagem_Icon_Background.svg",
    "Railgun_Stratagem_Icon_Background.svg",
    "Expendable_Anti-Tank_Stratagem_Icon_Background.svg",
    "Spear_Stratagem_Icon_Background.svg",
    "Airburst_Rocket_Launcher_Stratagem_Icon_Background.svg",
    "Recoilless_Rifle_Stratagem_Icon_Background.svg",
    "Commando_Stratagem_Icon_Background.svg",
    "Sterilizer_Stratagem_Icon_Background.svg",
    "Maxigun_Stratagem_Icon_Background.svg",
    "Bullet_Storm_Stratagem_Icon_Background.svg",
    "Leveller_Stratagem_Icon_Background.svg",
    "Cremator_Stratagem_Icon_Background.svg",
    
    # 背包类战备
    "Supply_Pack_Stratagem_Icon_Background.svg",
    "Jump_Pack_Stratagem_Icon_Background.svg",
    "Hover_Pack_Stratagem_Icon_Background.svg",
    "Warp_Pack_Stratagem_Icon_Background.svg",
    "Ballistic_Shield_Backpack_Stratagem_Icon_Background.svg",
    "Shield_Generator_Pack_Stratagem_Icon_Background.svg",
    "Directional_Shield_Stratagem_Icon_Background.svg",
    "Shield_Generator_Relay_Stratagem_Icon_Background.svg",
    "Guard_Dog_Stratagem_Icon_Background.svg",
    "Dog_Breath_Stratagem_Icon_Background.svg",
    "K-9_Stratagem_Icon_Background.svg",
    "Hot_Dog_Stratagem_Icon_Background.svg",
    
    # 哨戒炮类战备
    "Machine_Gun_Sentry_Stratagem_Icon_Background.svg",
    "Gatling_Sentry_Stratagem_Icon_Background.svg",
    "Autocannon_Sentry_Stratagem_Icon_Background.svg",
    "Mortar_Sentry_Stratagem_Icon_Background.svg",
    "EMS_Mortar_Sentry_Stratagem_Icon_Background.svg",
    "Gas_Mortar_Sentry_Stratagem_Icon_Background.svg",
    "Flame_Sentry_Stratagem_Icon_Background.svg",
    "Laser_Sentry_Stratagem_Icon_Background.svg",
    "Rocket_Sentry_Stratagem_Icon_Background.svg",
    "Tesla_Tower_Stratagem_Icon_Background.svg",
    
    # 地雷类战备
    "Anti-Personnel_Minefield_Stratagem_Icon_Background.svg",
    "Anti-Tank_Mines_Stratagem_Icon_Background.svg",
    "Incendiary_Mines_Stratagem_Icon_Background.svg",
    "Gas_Mines_Stratagem_Icon_Background.svg",
    
    # 阵地类战备
    "HMG_Emplacement_Stratagem_Icon_Background.svg",
    "Grenadier_Battlement_Stratagem_Icon_Background.svg",
    "Anti-Tank_Emplacement_Stratagem_Icon_Background.svg",
    
    # 机甲类战备
    "Patriot_Exosuit_Stratagem_Icon_Background.svg",
    "Emancipator_Exosuit_Stratagem_Icon_Background.svg",
    "Lumberer_Exosuit_Stratagem_Icon_Background.svg",
    "Breakthrough_Exosuit_Stratagem_Icon_Background.svg",
    
    # 载具类战备
    "Fast_Recon_Vehicle_Stratagem_Icon_Background.svg",
    "Supply_FRV_Stratagem_Icon_Background.svg",
    "Incinerator_FRV_Stratagem_Icon_Background.svg",
    
    # 特殊任务战备
    "Hellbomb_Stratagem_Icon_Background.svg",
    "SEAF_Artillery_Stratagem_Icon_Background.svg",
    "Bastion_MK_XVI_Stratagem_Icon_Background.svg",
    "Drill_Stratagem_Icon_Background.svg",
    "Seismic_Probe_Stratagem_Icon_Background.svg",
    "Upload_Data_Stratagem_Icon_Background.svg",
    "Dark_Fluid_Vessel_Stratagem_Icon_Background.svg",
    "Cargo_Container_Stratagem_Icon_Background.svg",
    "Super_Earth_Flag_Stratagem_Icon_Background.svg",
    
    # 功能性战备
    "Reinforce_Stratagem_Icon_Background.svg",
    "Resupply_Stratagem_Icon_Background.svg",
    "SOS_Beacon_Stratagem_Icon_Background.svg",
    "Call_In_Super_Destroyer_Stratagem_Icon_Background.svg",
]

def main():
    """复制战备图标SVG文件到stratagems目录"""
    print(f"开始复制 {len(STRATAGEM_SVG_FILES)} 个战备图标SVG文件...")
    
    success = 0
    failed = 0
    
    for filename in STRATAGEM_SVG_FILES:
        src = EQUIPMENT_DIR / filename
        dst = STRATAGEMS_DIR / filename
        
        if not src.exists():
            print(f"✗ 源文件不存在: {filename}")
            failed += 1
            continue
        
        try:
            shutil.copy2(src, dst)
            print(f"✓ 已复制: {filename}")
            success += 1
        except Exception as e:
            print(f"✗ 复制失败 {filename}: {e}")
            failed += 1
    
    print(f"\n完成: {success} 成功, {failed} 失败")

if __name__ == "__main__":
    main()