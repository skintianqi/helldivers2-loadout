"""根据中文名称翻译后的候选名，尝试下载 DS-8 和 O-100 的 armor 图"""
import os, ssl, urllib.request, hashlib, time

ROOT = r"d:\Trae work\超级地球真理部"
EQUIP = os.path.join(ROOT, "images", "equipment")

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE
HEADERS = {
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/122.0 Safari/537.36",
  "Referer": "https://helldivers.wiki.gg/wiki/Armor",
}

def wiki_url(fname, px='123px'):
    m = hashlib.md5(fname.encode('utf-8')).hexdigest()
    h1, h12 = m[0], m[0:2]
    return f"https://helldivers.wiki.gg/images/thumb/{h1}/{h12}/{fname}/{px}-{fname}"
def raw_url(fname):
    m = hashlib.md5(fname.encode('utf-8')).hexdigest()
    h1, h12 = m[0], m[0:2]
    return f"https://helldivers.wiki.gg/images/{h1}/{h12}/{fname}"

def try_dl(code, fname):
    save = os.path.join(EQUIP, f"{code}_Info.webp")
    if os.path.isfile(save) and os.path.getsize(save) > 300:
        return True, 'exists'
    for u in [wiki_url(fname), raw_url(fname)]:
        try:
            req = urllib.request.Request(u, headers=HEADERS)
            with urllib.request.urlopen(req, context=ssl_ctx, timeout=25) as r:
                data = r.read()
                if len(data) > 300:
                    with open(save, 'wb') as f:
                        f.write(data)
                    return True, f"ok({len(data)})"
        except Exception:
            pass
    return False, '404'

# DS-8 沙漠之狐 = Desert Fox
ds8_candidates = [
  'DS-8_Desert_Fox_Armor_Render.png',
  'DS-8_Desert_Fox_Body_Icon.png',
  'DS-8_DesertFox_Armor_Render.png',
  'DS-8_Sand_Fox_Armor_Render.png',
  'DS-8_Sand_Fox_Body_Icon.png',
  'DS-8_Dune_Fox_Armor_Render.png',
  'DS-8_Desert_Wolf_Armor_Render.png',
  'DS-8_Desert_Wolf_Body_Icon.png',
]
# O-100 顶级掠食者 = Apex Predator
o100_candidates = [
  'O-100_Apex_Predator_Armor_Render.png',
  'O-100_Apex_Predator_Body_Icon.png',
  'O-100_Top_Predator_Armor_Render.png',
  'O-100_Alpha_Predator_Armor_Render.png',
  'O-100_Ultimate_Predator_Armor_Render.png',
  'O-100_ApexPredator_Armor_Render.png',
  'O-100_Super_Predator_Armor_Render.png',
]

print("=== DS-8 candidates ===")
for c in ds8_candidates:
    ok, info = try_dl('DS-8', c)
    print(f"  {c[-40:]:40s} -> {info}")
    if ok and info != 'exists': break

print("\n=== O-100 candidates ===")
for c in o100_candidates:
    ok, info = try_dl('O-100', c)
    print(f"  {c[-40:]:40s} -> {info}")
    if ok and info != 'exists': break
