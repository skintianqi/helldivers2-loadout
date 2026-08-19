"""
下载所有image-helldivers2 npm包中的public/images/*.webp文件，
然后建立到我们标准文件名格式（如AR-23_Liberator_Info.webp）的软链接/副本。
"""
import os
import json
import time
import re
import requests
from urllib.parse import quote

# === 路径配置 ===
BASE_DIR = r"d:\Trae work\超级地球真理部"
EQUIPMENT_DIR = os.path.join(BASE_DIR, "images", "equipment")
STRATAGEMS_DIR = os.path.join(BASE_DIR, "images", "stratagems")
REPORT_PATH = os.path.join(BASE_DIR, "images", "selenestica_full_download.json")
os.makedirs(EQUIPMENT_DIR, exist_ok=True)
os.makedirs(STRATAGEMS_DIR, exist_ok=True)

CDN_BASE = "https://cdn.jsdelivr.net/gh/Selenestica/image-helldivers2@main/public/images"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
    "Referer": "https://helldivers.fandom.com/",
}
SESSION = requests.Session()
SESSION.headers.update(HEADERS)


def fetch_all_files_from_jsdelivr():
    """通过 jsdelivr data API 获取 image-helldivers2@4.1.0 包的 public/images 下所有文件"""
    url = "https://data.jsdelivr.com/v1/package/npm/image-helldivers2@4.1.0"
    try:
        r = SESSION.get(url, timeout=30)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        print(f"[ERROR] 获取npm包列表失败: {e}")
        return []

    # 递归遍历 files 树，找 public/images/*.webp
    webp_files = []

    def walk(node, prefix=""):
        if node.get("type") == "file":
            name = node["name"]
            full = f"{prefix}/{name}" if prefix else name
            if full.startswith("public/images/") and (name.endswith(".webp") or name.endswith(".png") or name.endswith(".jpg") or name.endswith(".svg")):
                webp_files.append(name)  # 只保留文件名
        elif node.get("type") == "directory":
            for sub in node.get("files", []):
                new_prefix = f"{prefix}/{node['name']}" if prefix else node["name"]
                walk(sub, new_prefix)

    for top in data.get("files", []):
        walk(top, "")

    print(f"[INFO] 找到 {len(webp_files)} 个图片文件")
    return webp_files


def download_one(filename: str, dst_dir: str) -> tuple[bool, str, str]:
    """下载单个文件到目标目录"""
    url = f"{CDN_BASE}/{filename}"
    dst = os.path.join(dst_dir, filename)
    if os.path.exists(dst) and os.path.getsize(dst) > 100:
        return True, "已存在，跳过", url
    try:
        r = SESSION.get(url, timeout=20)
        if r.status_code != 200:
            return False, f"HTTP {r.status_code}", url
        if len(r.content) < 100:
            return False, f"内容过小 {len(r.content)}B", url
        with open(dst, "wb") as f:
            f.write(r.content)
        return True, f"OK ({len(r.content)} bytes)", url
    except Exception as e:
        return False, str(e), url


# ============================================================
# 文件名映射：selenestica原生文件名 -> 我们的标准文件名格式
# 例如：ar23liberator.webp -> AR-23_Liberator_Info.webp
# ============================================================

# 武器映射表（手动维护：selenestica文件名 -> 标准文件名）
WEAPON_NAME_MAP = {
    # 主武器
    "ar23liberator.webp": "AR-23_Liberator_Info.webp",
    "ar23aliberatorcarbine.webp": "AR-23A_Liberator_Carbine_Info.webp",
    "ar23cliberatorconcussive.webp": "AR-23C_Liberator_Concussive_Info.webp",
    "ar23pliberatorpenetrator.webp": "AR-23P_Liberator_Penetrator_Info.webp",
    "ar61tenderizer.webp": "AR-61_Tenderizer_Info.webp",
    "br14adjudicator.webp": "BR-14_Adjudicator_Info.webp",
    "sta52assaultrifle.webp": "StA-52_Assault_Rifle_Info.webp",
    "r2124constitution.webp": "R-2124_Constitution_Info.webp",
    "r63diligence.webp": "R-63_Diligence_Info.webp",
    "r63csdiligencecountersniper.webp": "R-63CS_Diligence_Counter_Sniper_Info.webp",
    "r63diligenceoutbreak.webp": "R-63_Diligence_Outbreak_Info.webp",
    "mp98knight.webp": "MP-98_Knight_Info.webp",
    "sta11smg.webp": "StA-11_SMG_Info.webp",
    "smg32reprimand.webp": "SMG-32_Reprimand_Info.webp",
    "smg37defender.webp": "SMG-37_Defender_Info.webp",
    "smg72pummeler.webp": "SMG-72_Pummeler_Info.webp",
    "sg8punisher.webp": "SG-8_Punisher_Info.webp",
    "sg8sslugger.webp": "SG-8S_Slugger_Info.webp",
    "sg8ppunisherplasma.webp": "SG-8P_Punisher_Plasma_Info.webp",
    "sg20halt.webp": "SG-20_Halt_Info.webp",
    "sg451cookout.webp": "SG-451_Cookout_Info.webp",
    "sa88speeddemon.webp": "SA-88_Speed_Demon_Info.webp",
    "sc37legionnaire.webp": "SC-37_Legionnaire_Info.webp",
    "sg221breaker.webp": "SG-221_Breaker_Info.webp",
    "ma45heavyinfantry.webp": "MA-45_Heavy_Infantry_Info.webp",
    "sg225breaker.webp": "SG-225_Breaker_Info.webp",
    "sg225spbreakerspraypray.webp": "SG-225SP_Breaker_Spray&Pray_Info.webp",
    "sg225iebreakerincendiary.webp": "SG-225IE_Breaker_Incendiary_Info.webp",
    "sg22bushwacker.webp": "SG-22_Bushwhacker_Info.webp",
    "r36eruptor.webp": "R-36_Eruptor_Info.webp",
    "r36blastgun.webp": "R-36_Blast_Gun_Info.webp",
    "plas39acceleratorrifle.webp": "PLAS-39_Accelerator_Rifle_Info.webp",
    "arc12blitzer.webp": "ARC-12_Blitzer_Info.webp",
    "arc12thunderbolt.webp": "ARC-12_Thunderbolt_Info.webp",
    "arc3arcthrower.webp": "ARC-3_Arc_Thrower_Info.webp",
    "plas101purifier.webp": "PLAS-101_Purifier_Info.webp",
    "plas15loyalist.webp": "PLAS-15_Loyalist_Info.webp",
    "las16sickle.webp": "LAS-16_Sickle_Info.webp",
    "las5scythe.webp": "LAS-5_Scythe_Info.webp",
    "las7dagger.webp": "LAS-7_Dagger_Info.webp",
    # 副武器
    "p19redeemer.webp": "P-19_Redeemer_Info.webp",
    "p19justice.webp": "P-19_Justice_Info.webp",
    "p4senator.webp": "P-4_Senator_Info.webp",
    "p113verdict.webp": "P-113_Verdict_Info.webp",
    "p2peacemaker.webp": "P-2_Peacemaker_Info.webp",
    "p72crisper.webp": "P-72_Crisper_Info.webp",
    # 喷射类
    "flam66torcher.webp": "FLAM-66_Torcher_Info.webp",
    "eat17flamethrower.webp": "EAT-17_Flamethrower_Info.webp",  # 注意：实际应为Flamethrower - 但原始文件名有歧义
    # 重型武器
    "mg43crusher.webp": "MG-43_Crusher_Info.webp",
    "mg206heavymachinegun.webp": "MG-206_Heavy_Machine_Gun_Info.webp",
    "m105stalwart.webp": "M-105_Stalwart_Info.webp",
    "jar5dominator.webp": "JAR-5_Dominator_Info.webp",
    # 手雷/爆炸物
    "g6fraggrenade.webp": "G-6_Frag_Info.webp",
    "g6incendiarygrenade.webp": "G-6_Incendiary_Info.webp",
    "g10incendiarygrenade.webp": "G-10_Incendiary_Info.webp",
    "g12highexplosivegrenade.webp": "G-12_High_Explosive_Info.webp",
    "g13incendiaryimpact.webp": "G-13_Incendiary_Impact_Info.webp",
    "g16impactgrenade.webp": "G-16_Impact_Info.webp",
    "g23stungrenade.webp": "G-23_Stun_Info.webp",
    "g3empgrenade.webp": "G-3_EMP_Grenade_Info.webp",
    "g3smokegrenade.webp": "G-3_Smoke_Info.webp",
    "g4gasgrenade.webp": "G-4_Gas_Info.webp",
    "g123thermitegrenade.webp": "G-123_Thermite_Info.webp",
    # 特殊装备
    "k2throwingknife.webp": "K-2_Throwing_Knife_Info.webp",
    "gsh39shield.webp": "G_SH-39_Shield_Info.webp",
    "cqc19stunlance.webp": "CQC-19_Stun_Lance_Info.webp",
    "cqc30stunbaton.webp": "CQC-30_Stun_Baton_Info.webp",
    "p11stimpistol.webp": "P-11_Stim_Pistol_Info.webp",
    "m32grenadepistol.webp": "M-32_Grenade_Pistol_Info.webp",
    "gp31grenadepistol.webp": "GP-31_Grenade_Pistol_Info.webp",
    # 支援类（重型）
    "las98lasercannon.webp": "LAS-98_Laser_Cannon_Info.webp",
    "las99quasarcannon.webp": "LAS-99_Quasar_Cannon_Info.webp",
    "b1supplypack.webp": "B-1_Supply_Pack_Info.webp",
    "ac8autocannon.webp": "AC-8_Autocannon_Info.webp",
    "apw1antimaterielrifle.webp": "APW-1_Anti-Materiel_Rifle_Info.webp",
    "gr8recoillessrifle.webp": "GR-8_Recoilless_Rifle_Info.webp",
    "faf14spear.webp": "F-1_FA-14_Spear_Info.webp",
    "rl77airburstrocketlauncher.webp": "RL-77_Airburst_Rocket_Launcher_Info.webp",
    "rs422railgun.webp": "RS-422_Railgun_Info.webp",
    "mls4xcommandorocketlauncher.webp": "MLS-4X_Commander_Rocket_Launcher_Info.webp",
    "tx41sterilizer.webp": "TX-41_Sterilizer_Info.webp",
    "cb9explodingcrossbow.webp": "CB-9_Exploding_Crossbow_Info.webp",
    "plas1scorcher.webp": "PLAS-1_Scorcher_Info.webp",
}


def try_create_aliases():
    """根据 WEAPON_NAME_MAP，为已下载的selenestica文件创建标准文件名副本"""
    created = 0
    skipped = 0
    errors = []
    for src_name, dst_name in WEAPON_NAME_MAP.items():
        src_path = os.path.join(EQUIPMENT_DIR, src_name)
        dst_path = os.path.join(EQUIPMENT_DIR, dst_name)
        if not os.path.exists(src_path):
            continue
        if os.path.exists(dst_path) and os.path.getsize(dst_path) > 100:
            skipped += 1
            continue
        try:
            with open(src_path, "rb") as fsrc:
                with open(dst_path, "wb") as fdst:
                    fdst.write(fsrc.read())
            created += 1
        except Exception as e:
            errors.append(f"{src_name} -> {dst_name}: {e}")
    print(f"[ALIAS] 创建了 {created} 个别名副本，跳过 {skipped} 个已存在，错误 {len(errors)} 个")
    if errors:
        for e in errors[:5]:
            print(f"  - {e}")
    return created, skipped, errors


def main():
    print("=" * 70)
    print("Selenestica image-helldivers2 完整图片下载器")
    print("=" * 70)

    # Step 1: 获取所有文件
    print("\n[Step 1] 获取 npm 包文件列表...")
    all_files = fetch_all_files_from_jsdelivr()
    if not all_files:
        print("[ERROR] 未获取到文件列表，使用内置缓存列表")
        # 使用默认的最小列表作为fallback
        all_files = list(WEAPON_NAME_MAP.keys())

    # 分离：图片文件统一都下到equipment目录（后续可再按类型迁移）
    print(f"\n[Step 2] 开始下载 {len(all_files)} 个文件到 {EQUIPMENT_DIR}")
    results = []
    success = 0
    fail = 0
    skip = 0
    for i, filename in enumerate(all_files, 1):
        ok, msg, url = download_one(filename, EQUIPMENT_DIR)
        results.append({"name": filename, "success": ok, "message": msg, "url": url})
        if ok and "已存在" in msg:
            skip += 1
        elif ok:
            success += 1
        else:
            fail += 1
        if i % 10 == 0 or i == len(all_files):
            print(f"  进度 {i}/{len(all_files)} - 成功 {success}, 跳过 {skip}, 失败 {fail}")
        if not ok and "HTTP" not in msg:
            time.sleep(0.5)

    # Step 3: 创建标准文件名副本
    print("\n[Step 3] 创建标准文件名别名（AR-23_Liberator_Info.webp 等）")
    try_create_aliases()

    # Step 4: 保存报告
    report = {
        "summary": {
            "total": len(results),
            "success_downloaded": success,
            "pre_existed_skipped": skip,
            "failed": fail,
        },
        "files": results,
    }
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\n[DONE] 报告已保存到: {REPORT_PATH}")
    print(f"[DONE] 总计: 新下载 {success}, 已存在 {skip}, 失败 {fail}")


if __name__ == "__main__":
    main()
