"""
扫描所有zh-stats JSON数据，对比images目录中的实际图片文件，
输出缺失图片的完整清单。
"""
import os
import json
import glob

# === 路径配置 ===
BASE_DIR = r"d:\Trae work\超级地球真理部"
ZH_STATS_DIR = os.path.join(BASE_DIR, "zh-stats")
EQUIPMENT_DIR = os.path.join(BASE_DIR, "images", "equipment")
STRATAGEMS_DIR = os.path.join(BASE_DIR, "images", "stratagems")
REPORT_PATH = os.path.join(BASE_DIR, "images", "missing_images_report.json")


def find_json_by_name(name_keyword: str) -> str | None:
    """按文件名关键字找zh-stats目录下的JSON"""
    for fp in glob.glob(os.path.join(ZH_STATS_DIR, "*.json")):
        if name_keyword.lower() in os.path.basename(fp).lower():
            return fp
    return None


def list_images(folder: str, extensions: tuple = (".webp", ".png", ".jpg", ".svg")) -> set[str]:
    """列出目录中所有图片文件的文件名(小写)"""
    exist = set()
    if not os.path.isdir(folder):
        return exist
    for f in os.listdir(folder):
        low = f.lower()
        if any(low.endswith(ext) for ext in extensions):
            exist.add(low)
            exist.add(f)  # 同时保留原始大小写版本
    return exist


def scan_weapons(equipment_images: set[str]) -> tuple[list, list]:
    """扫描武器JSON，返回(缺失列表, 存在列表)"""
    missing = []
    ok = []
    fp = find_json_by_name("weapon") or find_json_by_name("武器")
    if not fp:
        print(f"[WARN] 未找到武器JSON文件")
        return missing, ok
    with open(fp, "r", encoding="utf-8-sig") as f:
        data = json.load(f)
    items = data if isinstance(data, list) else data.get("data", [])
    for it in items:
        name = it.get("name") or it.get("Name") or it.get("名称", "?")
        img_url = it.get("imageUrl") or it.get("ImageURL") or it.get("图片", "")
        # 从URL提取文件名
        fname = os.path.basename(img_url.split("?")[0]) if img_url else ""
        if not fname:
            missing.append({"name": name, "category": "weapon", "expected_file": "(无imageUrl)", "imageUrl": img_url})
            continue
        if fname in equipment_images or fname.lower() in equipment_images:
            ok.append((name, fname))
        else:
            missing.append({"name": name, "category": "weapon", "expected_file": fname, "imageUrl": img_url})
    print(f"[武器] 存在 {len(ok)}, 缺失 {len(missing)}")
    return missing, ok


def scan_stratagems(stratagem_images: set[str], equipment_images: set[str]) -> tuple[list, list]:
    """扫描战备JSON"""
    missing = []
    ok = []
    fp = find_json_by_name("stratagem") or find_json_by_name("战备")
    # 战备还可能在其他json里
    if not fp:
        for cand in glob.glob(os.path.join(ZH_STATS_DIR, "*.json")):
            bn = os.path.basename(cand).lower()
            if ("stra" in bn or "战备" in bn or "支援" in bn or "call" in bn or "orbital" in bn
                or "eagle" in bn or "sentry" in bn or "backpack" in bn or "supply" in bn):
                fp = cand
                break
    if not fp:
        print(f"[WARN] 未找到战备JSON文件")
        return missing, ok
    with open(fp, "r", encoding="utf-8-sig") as f:
        data = json.load(f)
    items = data if isinstance(data, list) else data.get("data", [])
    for it in items:
        name = it.get("name") or it.get("Name") or it.get("名称", "?")
        img_url = it.get("imageUrl") or it.get("ImageURL") or it.get("图片", "")
        fname = os.path.basename(img_url.split("?")[0]) if img_url else ""
        if not fname:
            missing.append({"name": name, "category": "stratagem", "expected_file": "(无imageUrl)", "imageUrl": img_url})
            continue
        all_imgs = stratagem_images | equipment_images
        if fname in all_imgs or fname.lower() in all_imgs:
            ok.append((name, fname))
        else:
            missing.append({"name": name, "category": "stratagem", "expected_file": fname, "imageUrl": img_url})
    print(f"[战备] 存在 {len(ok)}, 缺失 {len(missing)}")
    return missing, ok


def scan_armors(equipment_images: set[str]) -> tuple[list, list]:
    """扫描护甲JSON (头盔/胸甲/腿甲)"""
    missing = []
    ok = []
    armor_files = []
    for fp in glob.glob(os.path.join(ZH_STATS_DIR, "*.json")):
        bn = os.path.basename(fp).lower()
        if ("armor" in bn or "护甲" in bn or "helmet" in bn or "头盔" in bn
            or "body" in bn or "胸甲" in bn or "cap" in bn or "leg" in bn or "腿" in bn or "cloak" in bn):
            armor_files.append(fp)
    if not armor_files:
        print(f"[WARN] 未找到护甲JSON文件")
        return missing, ok

    for fp in armor_files:
        bn = os.path.basename(fp)
        with open(fp, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
        items = data if isinstance(data, list) else data.get("data", [])
        for it in items:
            name = it.get("name") or it.get("Name") or it.get("名称", "?")
            img_url = it.get("imageUrl") or it.get("ImageURL") or it.get("图片", "")
            fname = os.path.basename(img_url.split("?")[0]) if img_url else ""
            cat = it.get("slot") or it.get("Slot") or it.get("部位", "armor")
            if not fname:
                missing.append({"name": name, "category": f"armor/{bn}", "expected_file": "(无imageUrl)", "imageUrl": img_url})
                continue
            if fname in equipment_images or fname.lower() in equipment_images:
                ok.append((name, fname))
            else:
                missing.append({"name": name, "category": f"armor/{bn}/{cat}", "expected_file": fname, "imageUrl": img_url})
    print(f"[护甲] 存在 {len(ok)}, 缺失 {len(missing)}")
    return missing, ok


def main():
    print("=" * 70)
    print("缺失图片扫描报告")
    print("=" * 70)

    equipment_images = list_images(EQUIPMENT_DIR)
    stratagem_images = list_images(STRATAGEMS_DIR)
    print(f"  equipment目录图片数: {len([x for x in equipment_images if x.lower() == x])}")
    print(f"  stratagems目录图片数: {len([x for x in stratagem_images if x.lower() == x])}")

    all_missing = []
    m_w, _ = scan_weapons(equipment_images)
    m_s, _ = scan_stratagems(stratagem_images, equipment_images)
    m_a, _ = scan_armors(equipment_images)
    all_missing.extend(m_w)
    all_missing.extend(m_s)
    all_missing.extend(m_a)

    # 分类打印前10个最严重的缺失
    cats: dict[str, list] = {}
    for m in all_missing:
        c = m["category"].split("/")[0]
        cats.setdefault(c, []).append(m)
    print("\n" + "-" * 50)
    print(f"总计缺失 {len(all_missing)} 项")
    for c, lst in cats.items():
        print(f"  {c}: {len(lst)} 项缺失")
        for m in lst[:5]:
            print(f"    - [{m['name']}] 需要: {m['expected_file']}")
        if len(lst) > 5:
            print(f"    ... 另有 {len(lst)-5} 项")

    # 保存完整报告
    report = {
        "summary": {
            "total_missing": len(all_missing),
            "by_category": {c: len(v) for c, v in cats.items()},
            "equipment_dir_images_count": len(equipment_images),
            "stratagems_dir_images_count": len(stratagem_images),
        },
        "missing": all_missing,
    }
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\n完整报告已保存到: {REPORT_PATH}")


if __name__ == "__main__":
    main()
