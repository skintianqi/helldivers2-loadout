"""
解析 loadout-visual.html 中的 weaponImageMap 和 stratagemImageMap，
对比 images/equipment 和 images/stratagems 目录，
输出缺失图片的完整清单，然后自动补全。
"""
import os
import re
import json
import shutil
import requests

BASE_DIR = r"d:\Trae work\超级地球真理部"
HTML_PATH = os.path.join(BASE_DIR, "loadout-visual.html")
EQUIP_DIR = os.path.join(BASE_DIR, "images", "equipment")
STRAT_DIR = os.path.join(BASE_DIR, "images", "stratagems")
REPORT_PATH = os.path.join(BASE_DIR, "images", "html_mapping_missing.json")

os.makedirs(EQUIP_DIR, exist_ok=True)
os.makedirs(STRAT_DIR, exist_ok=True)


def extract_map_from_html(html_text: str, var_name: str) -> dict[str, str | None]:
    """从HTML源码中提取 const xxxMap = { ... } 的字典"""
    # 找 const varName = { ... } 的块（到匹配的分号结束，这里简化）
    pattern = rf"const\s+{var_name}\s*=\s*\{{(.*?)\n\s*\}}\s*;"
    m = re.search(pattern, html_text, re.DOTALL)
    if not m:
        print(f"[WARN] 未找到 {var_name}")
        return {}
    body = m.group(1)
    # 逐行解析： 'key': 'value', 或 'key': null,
    result: dict[str, str | None] = {}
    line_pat = re.compile(r"^\s*'([^']+)'\s*:\s*(null|'([^']+)')\s*,?\s*$")
    for line in body.splitlines():
        lm = line_pat.match(line)
        if not lm:
            continue
        key = lm.group(1)
        if lm.group(2) == "null":
            result[key] = None
        else:
            result[key] = lm.group(3)
    return result


def list_all_files(folder: str) -> set[str]:
    """返回目录下所有文件名的 set（小写形式和原形式都加）"""
    s = set()
    if not os.path.isdir(folder):
        return s
    for f in os.listdir(folder):
        fp = os.path.join(folder, f)
        if os.path.isfile(fp):
            s.add(f)
            s.add(f.lower())
    return s


def check_weapons(wmap: dict[str, str | None], equip_files: set[str]) -> list[dict]:
    """检查武器映射：每个 value 对应 images/equipment/{value}.webp"""
    missing: list[dict] = []
    for zh, base in wmap.items():
        if base is None:
            missing.append({"zh": zh, "baseName": None, "expected": None, "reason": "映射为null"})
            continue
        # 找扩展名文件
        candidates = [base + ".webp", base + ".png", base + ".jpg", base + ".svg"]
        found = any((c in equip_files or c.lower() in equip_files) for c in candidates)
        if not found:
            missing.append({
                "zh": zh, "baseName": base,
                "expected": f"{base}.webp",
                "candidates": candidates,
                "reason": "equipment目录找不到对应文件"
            })
    return missing


def check_stratagems(smap: dict[str, str | None], equip_files: set[str], strat_files: set[str]) -> list[dict]:
    """检查战备映射：
    - value在equipment里找 .webp 或 .png
    - 或者在stratagems/** 下找 .svg (子文件夹结构 Hangar, Orbital Cannons 等)
    """
    missing: list[dict] = []
    # 展开 stratagems 下所有子目录的文件
    all_strat_files = set()
    for root, _, files in os.walk(STRAT_DIR):
        for f in files:
            all_strat_files.add(f)
            all_strat_files.add(f.lower())
    combined = equip_files | strat_files | all_strat_files

    for zh, base in smap.items():
        if base is None:
            missing.append({"zh": zh, "baseName": None, "expected": None, "reason": "映射为null"})
            continue
        # 尝试多种文件名/扩展名组合
        candidates = [
            base + ".webp", base + ".png", base + ".svg", base + ".jpg",
            base.replace("_", " ") + ".svg",
            base.replace("_", " ") + ".webp",
        ]
        found = False
        for c in candidates:
            if c in combined or c.lower() in combined:
                found = True
                break
        # 额外检查：nvigneux 仓库的 svg 文件名是空格分隔（如 Eagle Airstrike.svg）
        if not found:
            for c in candidates:
                # 按实际内容查找
                for fn in all_strat_files:
                    if fn.lower() == c.lower() or os.path.splitext(fn)[0].lower() == base.lower().replace("_", " "):
                        found = True
                        break
                if found:
                    break
        if not found:
            missing.append({
                "zh": zh, "baseName": base,
                "expected": f"{base}.webp/.svg",
                "candidates": candidates,
                "reason": "两个目录都找不到对应文件"
            })
    return missing


def try_guess_selenestica_alias(base_name: str) -> str | None:
    """根据标准文件名(如AR-23_Liberator_Info)反推 selenestica 的全小写无符号文件名
    返回 selenestica 文件名（含.web），找不到返回None
    """
    # 去掉 _Info 后缀
    core = base_name
    if core.endswith("_Info"):
        core = core[:-5]
    # 去除所有非字母数字字符，转小写
    simple = re.sub(r"[^a-zA-Z0-9]", "", core).lower()
    selenestica_name = simple + ".webp"
    equip_src = os.path.join(EQUIP_DIR, selenestica_name)
    if os.path.exists(equip_src) and os.path.getsize(equip_src) > 100:
        return selenestica_name
    return None


def create_missing_weapon_aliases(w_missing: list[dict], equip_files: set[str]) -> tuple[int, int]:
    """对于武器缺失的图片，如果能在selenestica下载的文件中找到对应，就复制一份作为标准文件名"""
    created = 0
    skipped = 0
    for m in w_missing:
        base = m["baseName"]
        if base is None:
            continue
        expected = base + ".webp"
        expected_path = os.path.join(EQUIP_DIR, expected)
        if os.path.exists(expected_path) and os.path.getsize(expected_path) > 100:
            skipped += 1
            continue
        # 找 selenestica 别名
        alias = try_guess_selenestica_alias(base)
        if alias:
            src = os.path.join(EQUIP_DIR, alias)
            try:
                shutil.copy2(src, expected_path)
                created += 1
                print(f"  [武器已补] {m['zh']}: {alias} -> {expected}")
            except Exception as e:
                print(f"  [ERR] {m['zh']}: {e}")
    return created, skipped


def create_missing_stratagem_aliases(s_missing: list[dict]) -> tuple[int, int]:
    """对于战备缺失的图片，从selenestica复制webp，或从svg目录查找"""
    created = 0
    skipped = 0
    all_strat_svgs: dict[str, str] = {}  # 小写文件名 -> 完整路径
    for root, _, files in os.walk(STRAT_DIR):
        for f in files:
            if f.lower().endswith((".svg", ".webp", ".png")):
                key = os.path.splitext(f)[0].lower().replace(" ", "_")
                if key not in all_strat_svgs:
                    all_strat_svgs[key] = os.path.join(root, f)

    for m in s_missing:
        base = m["baseName"]
        if base is None:
            continue
        expected = base + ".webp"
        # 预期放在 stratagems/ 或 equipment/ 目录
        expected_path = os.path.join(STRAT_DIR, expected)
        expected_equip_path = os.path.join(EQUIP_DIR, expected)
        if (os.path.exists(expected_path) and os.path.getsize(expected_path) > 100) or \
           (os.path.exists(expected_equip_path) and os.path.getsize(expected_equip_path) > 100):
            skipped += 1
            continue

        # 策略1：从 equipment 中的 selenestica webp 找对应
        core_for_sel = base
        # 战备通常没有 _Info 后缀；但有些我们约定俗成加的去掉
        for suf in ["_Info", "_Strike", "_Barrage", "_Sentry", "_Pack", "_Pod", "_Bomb", "_Emplacement"]:
            if core_for_sel.endswith(suf):
                core_for_sel = core_for_sel
        sel = re.sub(r"[^a-zA-Z0-9]", "", core_for_sel).lower() + ".webp"
        src_candidates = []
        sel_path = os.path.join(EQUIP_DIR, sel)
        if os.path.exists(sel_path) and os.path.getsize(sel_path) > 100:
            src_candidates.append(sel_path)
        # 策略2：从 stratagems svg 中查找
        base_low = base.lower().replace(" ", "_")
        if base_low in all_strat_svgs:
            src_candidates.append(all_strat_svgs[base_low])
        # 模糊匹配：如 Orbital_Precision_Strike 找 orbital_precision_strike
        for k, v in all_strat_svgs.items():
            if base_low == k or base_low in k or k in base_low:
                if v not in src_candidates:
                    src_candidates.append(v)
                break

        if not src_candidates:
            continue

        src = src_candidates[0]
        try:
            # 都复制到 stratagems/ 和 equipment/ 各一份（保证HTML找得到）
            shutil.copy2(src, expected_path)
            if not os.path.exists(expected_equip_path):
                try:
                    shutil.copy2(src, expected_equip_path)
                except Exception:
                    pass
            created += 1
            print(f"  [战备已补] {m['zh']}: {os.path.basename(src)} -> {expected}")
        except Exception as e:
            print(f"  [ERR] {m['zh']}: {e}")
    return created, skipped


def main():
    print("=" * 70)
    print("loadout-visual.html 映射表图片完整性检查 & 自动补全")
    print("=" * 70)

    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    wmap = extract_map_from_html(html, "weaponImageMap")
    smap = extract_map_from_html(html, "stratagemImageMap")
    print(f"\n解析到 weaponImageMap: {len(wmap)} 项")
    print(f"解析到 stratagemImageMap: {len(smap)} 项")

    equip_files = list_all_files(EQUIP_DIR)
    strat_files = list_all_files(STRAT_DIR)
    print(f"equipment图片文件: {len(os.listdir(EQUIP_DIR))} 个")
    print(f"stratagems图片文件: {len(os.listdir(STRAT_DIR))} 个（不含子目录）")

    # ============== 检查缺失 ==============
    print("\n" + "=" * 50)
    print("【武器】缺失检查：")
    w_missing = check_weapons(wmap, equip_files)
    if w_missing:
        print(f"  缺失 {len(w_missing)} 项：")
        for m in w_missing[:15]:
            print(f"    - [{m['zh']}] -> {m['baseName']}")
        if len(w_missing) > 15:
            print(f"    ... 另有 {len(w_missing)-15} 项")
    else:
        print("  ✓ 无缺失")

    print("\n" + "=" * 50)
    print("【战备】缺失检查：")
    s_missing = check_stratagems(smap, equip_files, strat_files)
    if s_missing:
        print(f"  缺失 {len(s_missing)} 项：")
        for m in s_missing[:15]:
            print(f"    - [{m['zh']}] -> {m['baseName']}")
        if len(s_missing) > 15:
            print(f"    ... 另有 {len(s_missing)-15} 项")
    else:
        print("  ✓ 无缺失")

    # ============== 自动补全 ==============
    print("\n" + "=" * 50)
    print("开始自动补全（从selenestica下载的文件创建别名副本）...")
    wc, ws = create_missing_weapon_aliases(w_missing, equip_files)
    print(f"\n[武器] 补全 {wc} 个，已存在跳过 {ws} 个")
    sc, ss = create_missing_stratagem_aliases(s_missing)
    print(f"[战备] 补全 {sc} 个，已存在跳过 {ss} 个")

    # ============== 补全后再次检查 ==============
    print("\n" + "=" * 50)
    print("【二次检查】补全后是否仍有缺失：")
    equip_files2 = list_all_files(EQUIP_DIR)
    strat_files2 = list_all_files(STRAT_DIR)
    w_missing2 = check_weapons(wmap, equip_files2)
    s_missing2 = check_stratagems(smap, equip_files2, strat_files2)
    print(f"  武器仍缺失：{len(w_missing2)} 项")
    print(f"  战备仍缺失：{len(s_missing2)} 项")
    for m in w_missing2 + s_missing2:
        print(f"    - [{m['zh']}] -> {m['baseName']}  ({m['reason']})")

    # 保存报告
    report = {
        "weaponImageMap_count": len(wmap),
        "stratagemImageMap_count": len(smap),
        "before_fix": {
            "weapons_missing": len(w_missing),
            "stratagems_missing": len(s_missing),
        },
        "after_fix": {
            "weapons_missing": len(w_missing2),
            "stratagems_missing": len(s_missing2),
            "weapon_list": w_missing2,
            "stratagem_list": s_missing2,
        },
        "created_aliases": {
            "weapons": wc,
            "stratagems": sc,
        },
    }
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\n报告已保存: {REPORT_PATH}")


if __name__ == "__main__":
    main()
