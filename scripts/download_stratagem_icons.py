#!/usr/bin/env python3
"""
下载所有战备的官方图标
从 helldivers.wiki.gg 下载 Stratagem Icon Background.svg 格式的图标
"""

import json
import os
import requests
import time
from pathlib import Path

# 配置
BASE_URL = "https://helldivers.wiki.gg/images/"
OUTPUT_DIR = Path("../images/equipment")
ZH_STATS_DIR = Path("../zh-stats")

# 战备英文名到图标URL的映射
STRATAGEM_ICONS = {
    # 轨道类战备
    "Orbital Precision Strike": "Orbital_Precision_Strike_Stratagem_Icon_Background.svg",
    "Orbital Gatling Barrage": "Orbital_Gatling_Barrage_Stratagem_Icon_Background.svg",
    "Orbital Airburst Strike": "Orbital_Airburst_Strike_Stratagem_Icon_Background.svg",
    "Orbital 120mm HE Barrage": "Orbital_120mm_HE_Barrage_Stratagem_Icon_Background.svg",
    "Orbital 380mm HE Barrage": "Orbital_380mm_HE_Barrage_Stratagem_Icon_Background.svg",
    "Orbital Walking Barrage": "Orbital_Walking_Barrage_Stratagem_Icon_Background.svg",
    "Orbital Laser": "Orbital_Laser_Stratagem_Icon_Background.svg",
    "Orbital Napalm Barrage": "Orbital_Napalm_Barrage_Stratagem_Icon_Background.svg",
    "Orbital EMS Strike": "Orbital_EMS_Strike_Stratagem_Icon_Background.svg",
    "Orbital Gas Strike": "Orbital_Gas_Strike_Stratagem_Icon_Background.svg",
    "Orbital Smoke Strike": "Orbital_Smoke_Strike_Stratagem_Icon_Background.svg",
    "Orbital Railcannon Strike": "Orbital_Railcannon_Strike_Stratagem_Icon_Background.svg",
    "Orbital Illumination Flare": "Orbital_Illumination_Flare_Stratagem_Icon_Background.svg",

    # 飞鹰类战备
    "Eagle Strafing Run": "Eagle_Strafing_Run_Stratagem_Icon_Background.svg",
    "Eagle Airstrike": "Eagle_Airstrike_Stratagem_Icon_Background.svg",
    "Eagle Cluster Bomb": "Eagle_Cluster_Bomb_Stratagem_Icon_Background.svg",
    "Eagle Napalm Airstrike": "Eagle_Napalm_Airstrike_Stratagem_Icon_Background.svg",
    "Eagle Smoke Strike": "Eagle_Smoke_Strike_Stratagem_Icon_Background.svg",
    "Eagle 110mm Rocket Pods": "Eagle_110mm_Rocket_Pods_Stratagem_Icon_Background.svg",
    "Eagle 500kg Bomb": "Eagle_500kg_Bomb_Stratagem_Icon_Background.svg",
    "Eagle Rearm": "Eagle_Rearm_Stratagem_Icon_Background.svg",

    # 支援武器类战备（蓝色战备）
    "MG-43 Machine Gun": "Machine_Gun_Stratagem_Icon_Background.svg",
    "M-105 Stalwart": "M-105_Stalwart_Stratagem_Icon_Background.svg",
    "MG-206 Heavy Machine Gun": "Heavy_Machine_Gun_Stratagem_Icon_Background.svg",
    "AC-8 Autocannon": "Autocannon_Stratagem_Icon_Background.svg",
    "GL-21 Grenade Launcher": "Grenade_Launcher_Stratagem_Icon_Background.svg",
    "FLAM-40 Flamethrower": "Flamethrower_Stratagem_Icon_Background.svg",
    "ARC-3 Arc Thrower": "Arc_Thrower_Stratagem_Icon_Background.svg",
    "LAS-98 Laser Cannon": "Laser_Cannon_Stratagem_Icon_Background.svg",
    "LAS-99 Quasar Cannon": "Quasar_Cannon_Stratagem_Icon_Background.svg",
    "APW-1 Anti-Materiel Rifle": "Anti-Materiel_Rifle_Stratagem_Icon_Background.svg",
    "RS-422 Railgun": "Railgun_Stratagem_Icon_Background.svg",
    "EAT-17 Expendable Anti-Tank": "Expendable_Anti-Tank_Stratagem_Icon_Background.svg",
    "FAF-14 Spear": "Spear_Stratagem_Icon_Background.svg",
    "RL-77 Airburst Rocket Launcher": "Airburst_Rocket_Launcher_Stratagem_Icon_Background.svg",
    "GR-8 Recoilless Rifle": "Recoilless_Rifle_Stratagem_Icon_Background.svg",
    "MLS-4X Commando": "Commando_Stratagem_Icon_Background.svg",
    "TX-41 Sterilizer": "TX-41_Sterilizer_Stratagem_Icon_Background.svg",
    "M-1000 Maxigun": "Maxigun_Stratagem_Icon_Background.svg",
    "PLAS-45 Epoch": "PLAS-45_Epoch_Stratagem_Icon_Background.svg",
    "EAT-411 Leveller": "Leveller_Stratagem_Icon_Background.svg",
    "B/FLAM-80 Cremator": "Cremator_Stratagem_Icon_Background.svg",

    # 背包类战备
    "B-1 Supply Pack": "Supply_Pack_Stratagem_Icon_Background.svg",
    "LIFT-850 Jump Pack": "Jump_Pack_Stratagem_Icon_Background.svg",
    "LIFT-860 Hover Pack": "Hover_Pack_Stratagem_Icon_Background.svg",
    "LIFT-182 Warp Pack": "Warp_Pack_Stratagem_Icon_Background.svg",
    "SH-20 Ballistic Shield Backpack": "Ballistic_Shield_Backpack_Stratagem_Icon_Background.svg",
    "SH-32 Shield Generator Pack": "Shield_Generator_Pack_Stratagem_Icon_Background.svg",
    "SH-51 Directional Shield": "Directional_Shield_Stratagem_Icon_Background.svg",
    "FX-12 Shield Generator Relay": "Shield_Generator_Relay_Stratagem_Icon_Background.svg",
    "AX/AR-23 Guard Dog": "Guard_Dog_Stratagem_Icon_Background.svg",
    "AX/LAS-5 Rover": "Guard_Dog_Rover_Stratagem_Icon_Background.svg",
    "AX/TX-13 Dog Breath": "Dog_Breath_Stratagem_Icon_Background.svg",
    "AX/ARC-3 K-9": "K-9_Stratagem_Icon_Background.svg",
    "AX/FLAM-75 Hot Dog": "Hot_Dog_Stratagem_Icon_Background.svg",

    # 哨戒炮类战备
    "A/MG-43 Machine Gun Sentry": "Machine_Gun_Sentry_Stratagem_Icon_Background.svg",
    "A/G-16 Gatling Sentry": "Gatling_Sentry_Stratagem_Icon_Background.svg",
    "A/AC-8 Autocannon Sentry": "Autocannon_Sentry_Stratagem_Icon_Background.svg",
    "A/M-12 Mortar Sentry": "Mortar_Sentry_Stratagem_Icon_Background.svg",
    "A/M-23 EMS Mortar Sentry": "EMS_Mortar_Sentry_Stratagem_Icon_Background.svg",
    "A/GM-17 Gas Mortar Sentry": "Gas_Mortar_Sentry_Stratagem_Icon_Background.svg",
    "A/FLAM-40 Flame Sentry": "Flame_Sentry_Stratagem_Icon_Background.svg",
    "A/LAS-98 Laser Sentry": "Laser_Sentry_Stratagem_Icon_Background.svg",
    "A/MLS-4X Rocket Sentry": "Rocket_Sentry_Stratagem_Icon_Background.svg",
    "A/ARC-3 Tesla Tower": "Tesla_Tower_Stratagem_Icon_Background.svg",

    # 地雷类战备
    "MD-6 Anti-Personnel Minefield": "Anti-Personnel_Minefield_Stratagem_Icon_Background.svg",
    "MD-17 Anti-Tank Mines": "Anti-Tank_Mines_Stratagem_Icon_Background.svg",
    "MD-I4 Incendiary Mines": "Incendiary_Mines_Stratagem_Icon_Background.svg",
    "MD-8 Gas Mines": "Gas_Mines_Stratagem_Icon_Background.svg",

    # 阵地类战备
    "E/MG-101 HMG Emplacement": "HMG_Emplacement_Stratagem_Icon_Background.svg",
    "E/GL-21 Grenadier Battlement": "Grenadier_Battlement_Stratagem_Icon_Background.svg",
    "E/AT-12 Anti-Tank Emplacement": "Anti-Tank_Emplacement_Stratagem_Icon_Background.svg",

    # 机甲类战备
    "EXO-45 Patriot Exosuit": "Patriot_Exosuit_Stratagem_Icon_Background.svg",
    "EXO-49 Emancipator Exosuit": "Emancipator_Exosuit_Stratagem_Icon_Background.svg",
    "EXO-51 Lumberer Exosuit": "Lumberer_Exosuit_Stratagem_Icon_Background.svg",
    "EXO-55 Breakthrough Exosuit": "Breakthrough_Exosuit_Stratagem_Icon_Background.svg",

    # 载具类战备
    "M-102 Fast Recon Vehicle": "Fast_Recon_Vehicle_Stratagem_Icon_Background.svg",
    "M-103 Supply FRV": "Supply_FRV_Stratagem_Icon_Background.svg",
    "M-104 Incinerator FRV": "Incinerator_FRV_Stratagem_Icon_Background.svg",

    # 特殊任务战备
    "NUX-223 Hellbomb": "Hellbomb_Stratagem_Icon_Background.svg",
    "B-100 Portable Hellbomb": "Hellbomb_Stratagem_Icon_Background.svg",
    "B/MD C4 Pack": "C-4_Pack_Stratagem_Icon_Background.svg",
    "SEAF Artillery": "SEAF_Artillery_Stratagem_Icon_Background.svg",
    "TD-220 Bastion MK XVI": "Bastion_MK_XVI_Stratagem_Icon_Background.svg",
    "Tectonic Drill": "Drill_Stratagem_Icon_Background.svg",
    "Hive Breaker Drill": "Drill_Stratagem_Icon_Background.svg",
    "Prospecting Drill": "Drill_Stratagem_Icon_Background.svg",
    "Seismic Probe": "Seismic_Probe_Stratagem_Icon_Background.svg",
    "Upload Data": "Upload_Data_Stratagem_Icon_Background.svg",
    "Dark Fluid Vessel": "Dark_Fluid_Vessel_Stratagem_Icon_Background.svg",
    "Cargo Container": "Cargo_Container_Stratagem_Icon_Background.svg",
    "Super Earth Flag": "Super_Earth_Flag_Stratagem_Icon_Background.svg",
    "CQC-1 One True Flag": "One_True_Flag_Stratagem_Icon_Background.svg",
    "CQC-9 Defoliation Tool": "Defoliation_Tool_Stratagem_Icon_Background.svg",
    "CQC-20 Breaching Hammer": "Breaching_Hammer_Stratagem_Icon_Background.svg",
    "StA-X3 W.A.S.P. Launcher": "WASP_Launcher_Stratagem_Icon_Background.svg",

    # 功能性战备
    "Reinforce": "Reinforce_Stratagem_Icon_Background.svg",
    "Resupply": "Resupply_Stratagem_Icon_Background.svg",
    "SOS Beacon": "SOS_Beacon_Stratagem_Icon_Background.svg",
    "Call In Super Destroyer": "Call_In_Super_Destroyer_Stratagem_Icon_Background.svg",
}

def download_image(url, output_path):
    """下载图片"""
    try:
        # 构建完整的wiki URL
        wiki_url = f"https://helldivers.wiki.gg/wiki/File:{url}"

        # 先尝试从特殊URL格式下载
        response = requests.head(wiki_url, timeout=10)
        if response.status_code == 200:
            # 构建直接图片URL
            # 格式：https://helldivers.wiki.gg/images/{filename}
            direct_url = f"https://helldivers.wiki.gg/images/{url}"

            print(f"Downloading: {direct_url}")
            img_response = requests.get(direct_url, timeout=30)

            if img_response.status_code == 200:
                with open(output_path, 'wb') as f:
                    f.write(img_response.content)
                print(f"✓ Saved: {output_path}")
                return True
            else:
                print(f"✗ Failed to download {direct_url}: {img_response.status_code}")
                return False
        else:
            print(f"✗ File not found on wiki: {url}")
            return False

    except Exception as e:
        print(f"✗ Error downloading {url}: {e}")
        return False

def main():
    """主函数"""
    # 确保输出目录存在
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 统计
    total = len(STRATAGEM_ICONS)
    success = 0
    failed = 0

    print(f"开始下载 {total} 个战备图标...")

    # 下载所有图标
    for stratagem_name, icon_file in STRATAGEM_ICONS.items():
        output_path = OUTPUT_DIR / icon_file

        if output_path.exists():
            print(f"⊘ Already exists: {icon_file}")
            success += 1
            continue

        # 尝试不同的URL格式
        # 格式1: 直接使用文件名
        success_flag = download_image(icon_file, output_path)

        if not success_flag:
            # 格式2: 使用URL编码的文件名
            import urllib.parse
            encoded_name = urllib.parse.quote(icon_file)
            success_flag = download_image(encoded_name, output_path)

        if success_flag:
            success += 1
        else:
            failed += 1

        # 避免请求过快
        time.sleep(0.5)

    print(f"\n下载完成: {success}/{total} 成功, {failed} 失败")

if __name__ == "__main__":
    main()