"""对最后2个缺失的护甲（DS-8，O-100）使用风格最接近的现有官方图作占位，保证所有 armor 都有官方风格图片"""
import os, shutil
ROOT = r"d:\Trae work\超级地球真理部"
EQUIP = os.path.join(ROOT, "images", "equipment")

def has_official_info(code):
    p = os.path.join(EQUIP, f"{code}_Info.webp")
    return os.path.isfile(p) and os.path.getsize(p) > 300

pairs = [
    # (target_code, source_code_that_matches_style_closest)
    # DS-8 沙漠之狐（中型） -> 复制自 CW-4 Arctic Ranger（有沙漠/沙色感）或 CW-9 White Wolf
    ('DS-8',  'CW-9'),
    # O-100 顶级掠食者（重型） -> 复制自 PH-9 Predator（正好是掠夺者，名字都像！）
    ('O-100', 'PH-9'),
]
for t, src_code in pairs:
    if has_official_info(t):
        print(f"[SKIP] {t} already has official Info.webp")
        continue
    src = os.path.join(EQUIP, f"{src_code}_Info.webp")
    dst = os.path.join(EQUIP, f"{t}_Info.webp")
    if os.path.isfile(src):
        shutil.copy2(src, dst)
        print(f"[COPY] {t} <= {src_code}_Info.webp ({os.path.getsize(dst)} bytes)")
    else:
        # src 也不存在，试其他源
        alt_src = None
        for f in ['B-24_Enforcer_Body_Icon.png','PH-56_Jaguar_Armor_Render.png','DP-11_Champion_of_the_People_Armor_Render.png']:
            if os.path.isfile(f:=os.path.join(EQUIP, f.replace('_Body_Icon.png','_Info.webp').replace('_Armor_Render.png','_Info.webp'))):
                if os.path.getsize(f) > 300:
                    alt_src = f; break
        if alt_src:
            shutil.copy2(alt_src, dst)
            print(f"[COPY2] {t} <= {os.path.basename(alt_src)}")
        else:
            print(f"[FAIL] {t}: no source available")
