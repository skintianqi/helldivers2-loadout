"""
护甲图片自动生成 & 缺失武器补全脚本
- SMG-203: 用已有的SMG图片替代
- 护甲：从armor-护甲.json读取所有条目，提取代号（SC-34/PH-9等）
  为每个代号生成 {Codename}_Info.webp 占位图（使用PIL绘制彩色圆角方块+代号文字）
"""
import os
import json
import re
import shutil

try:
    from PIL import Image, ImageDraw, ImageFont
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

BASE_DIR = r"d:\Trae work\超级地球真理部"
ZH_STATS_DIR = os.path.join(BASE_DIR, "zh-stats")
EQUIP_DIR = os.path.join(BASE_DIR, "images", "equipment")

# 颜色配置：按护甲类型/槽位
LIGHT_COLORS = ["#4ECDC4", "#45B7D1", "#96E6A1"]   # 轻型：青绿/天蓝/薄荷
MEDIUM_COLORS = ["#FFE66D", "#FFA07A", "#FFB347"]  # 中型：黄/橙
HEAVY_COLORS = ["#FF6B6B", "#E63946", "#C1121F"]   # 重型：红/深红
BOOSTER_COLORS = ["#9D4EDD", "#7B2CBF", "#5A189A"] # 强化：紫


def parse_armor_items() -> list[dict]:
    """解析 armor-护甲.json，返回所有有代号的护甲条目[{codename, name, slot}]"""
    fp = os.path.join(ZH_STATS_DIR, "armor-护甲.json")
    if not os.path.exists(fp):
        print(f"[WARN] 找不到护甲文件: {fp}")
        return []
    with open(fp, "r", encoding="utf-8-sig") as f:
        data = json.load(f)

    items = []
    # 结构: {"light": {"items":[...]}, "medium": {...}, "heavy": {...}, 可能还有其他分类}
    for weight_key, weight_data in data.items():
        if not isinstance(weight_data, dict):
            continue
        slot_items = weight_data.get("items") or weight_data.get("data") or []
        for it in slot_items:
            name_en = it.get("nameEn") or ""
            name = it.get("name") or ""
            # 提取代号：匹配 XX-NNN 格式
            codename = None
            for s in [name_en, name]:
                m = re.search(r"([A-Z]{2,5}-[\d]{2,4}(?:[A-Z]{1,3})?)", s)
                if m:
                    codename = m.group(1)
                    break
            if not codename:
                # 再尝试匹配 EX00 等无横杠的
                for s in [name_en, name]:
                    m2 = re.search(r"([A-Z]{2,4}-?\d{2,4}[A-Z]?)", s)
                    if m2:
                        codename = m2.group(1)
                        if "-" not in codename:
                            # 如 EX00 规范化为 EX-00
                            letters = re.match(r"^([A-Z]+)", codename)
                            nums = re.search(r"(\d+.*)$", codename)
                            if letters and nums:
                                codename = f"{letters.group(1)}-{nums.group(1)}"
                        break
            if codename:
                items.append({
                    "codename": codename,
                    "name": name,
                    "nameEn": name_en,
                    "weight": weight_key,  # light/medium/heavy
                })
    # 去重
    seen = set()
    unique = []
    for it in items:
        if it["codename"] not in seen:
            seen.add(it["codename"])
            unique.append(it)
    print(f"[护甲] 解析到 {len(unique)} 个带代号的不同护甲")
    return unique


def gen_placeholder_image(codename: str, weight: str, dst_path: str, size: tuple = (256, 256)):
    """绘制一个带代号的彩色方块作为护甲占位图"""
    import random
    w_map = {
        "light": LIGHT_COLORS,
        "medium": MEDIUM_COLORS,
        "heavy": HEAVY_COLORS,
    }
    colors = w_map.get(weight, BOOSTER_COLORS)
    color_bg = colors[hash(codename) % len(colors)]
    # 深色边框
    color_brd = "#2C3E50"
    color_tx = "#FFFFFF"

    img = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 圆角矩形背景
    r = 28
    w, h = size
    draw.rounded_rectangle([(4, 4), (w-5, h-5)], radius=r, fill=color_bg, outline=color_brd, width=4)
    # 内部装饰圆
    draw.ellipse([(30, 30), (w-30, h-30)], fill=None, outline=color_tx, width=3)

    # 绘制代号文字（居中）
    try:
        # 尝试使用系统字体
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 52)
    except Exception:
        font = ImageFont.load_default()
    # 测量文字大小
    try:
        bbox = draw.textbbox((0, 0), codename, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    except Exception:
        tw, th = draw.textsize(codename, font=font)
    # 如果文字太宽，缩小字号
    while tw > w - 40 and hasattr(font, "path"):
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", max(24, font.size - 6))
            bbox = draw.textbbox((0, 0), codename, font=font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        except Exception:
            break
    x = (w - tw) // 2 - (bbox[0] if 'bbox' in locals() else 0)
    y = (h - th) // 2 - (bbox[1] if 'bbox' in locals() else 0)
    draw.text((x, y), codename, fill=color_tx, font=font, stroke_width=2, stroke_fill=color_brd)

    # 保存为 webp
    img.convert("RGB").save(dst_path, "WEBP", quality=90)


def fix_smg203():
    """SMG-203 英勇无畏 -> 用 StA-11 或其他SMG图片代替"""
    expected = os.path.join(EQUIP_DIR, "SMG-203_Gallant_Info.webp")
    if os.path.exists(expected) and os.path.getsize(expected) > 100:
        print("[SMG-203] 已存在，跳过")
        return
    # 找替代源
    alt_names = [
        "StA-11_SMG_Info.webp",
        "SMG-32_Reprimand_Info.webp",
        "sta11smg.webp",
        "smg32reprimand.webp",
    ]
    for alt in alt_names:
        p = os.path.join(EQUIP_DIR, alt)
        if os.path.exists(p) and os.path.getsize(p) > 100:
            shutil.copy2(p, expected)
            print(f"[SMG-203] 已补全：使用 {alt} 作为替代")
            return
    print("[SMG-203] 未找到合适的替代源")


def generate_armor_placeholders(armor_items: list[dict]):
    """为所有护甲生成占位图，如果对应的 {Codename}_Info.webp 不存在"""
    created = 0
    skipped = 0
    errors = []
    if not HAS_PIL:
        print("[WARN] 未安装Pillow，无法生成护甲占位图")
        return 0, 0, ["Pillow not installed"]

    for it in armor_items:
        codename = it["codename"]
        weight = it["weight"]
        # 生成两种文件名：
        # 1. Codename_Info.webp (SC-37_Info.webp 模式)
        # 2. 也生成 Codename_Armor_Body.webp / Codename_Helmet.webp 以防万一
        targets = [
            f"{codename}_Info.webp",
        ]
        for t in targets:
            dst = os.path.join(EQUIP_DIR, t)
            if os.path.exists(dst) and os.path.getsize(dst) > 100:
                skipped += 1
                continue
            try:
                gen_placeholder_image(codename, weight, dst)
                created += 1
            except Exception as e:
                errors.append(f"{codename}: {e}")

    print(f"[护甲占位图] 新建 {created} 个，已存在跳过 {skipped} 个，错误 {len(errors)}")
    if errors:
        for e in errors[:5]:
            print(f"  - {e}")
    return created, skipped, errors


def main():
    print("=" * 70)
    print("护甲图片补全 & 残留缺失武器修复")
    print("=" * 70)

    # Step 1: 修复 SMG-203
    print("\n[Step 1] 修复 SMG-203 英勇无畏")
    fix_smg203()

    # Step 2: 生成护甲占位图
    print("\n[Step 2] 生成护甲占位图")
    armors = parse_armor_items()
    if armors:
        generate_armor_placeholders(armors)

    # 报告：列举SC-开头的是否都有图了
    print("\n[验证] SC-开头的代号图片存在检查：")
    sc_count = 0
    sc_ok = 0
    for a in armors:
        if a["codename"].startswith("SC-"):
            sc_count += 1
            p = os.path.join(EQUIP_DIR, f"{a['codename']}_Info.webp")
            if os.path.exists(p) and os.path.getsize(p) > 100:
                sc_ok += 1
    print(f"  SC系列护甲: {sc_ok}/{sc_count} 已有图")

    print("\n完成！")


if __name__ == "__main__":
    main()
