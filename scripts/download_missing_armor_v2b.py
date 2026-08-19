"""下载剩余 4 个 armor 中的 O-2, SA-8（已找到文件名），DS-8 和 O-100 尝试构造文件名下载"""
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
        print(f"[SKIP] {code} exists")
        return True
    for u in [wiki_url(fname), raw_url(fname)]:
        try:
            req = urllib.request.Request(u, headers=HEADERS)
            with urllib.request.urlopen(req, context=ssl_ctx, timeout=25) as r:
                data = r.read()
                if len(data) > 300:
                    with open(save, 'wb') as f:
                        f.write(data)
                    print(f"[OK] {code} <= {fname} ({len(data)} bytes)")
                    return True
                else:
                    print(f"  [WARN] {code} small data {len(data)}")
        except Exception as e:
            print(f"  [ERR] {code} {u[-50:]}: {str(e)[:80]}")
    return False

# 已知的
results = {}
results['O-2']  = try_dl('O-2',  'O-2_Heavy_Operator_Armor_Render.png')
results['SA-8'] = try_dl('SA-8', 'SA-8_Ram_Armor_Render.png')

# 尝试 DS-8 的候选名（常见模板：DS-8_???_Armor_Render.png 或 Body Icon）
# 用英文常见名称 + armor 关键词候选
candidates_ds8 = [
  'DS-8_Hardened_Veteran_Armor_Render.png',
  'DS-8_Titanfall_Armor_Render.png',
  'DS-8_Warden_Armor_Render.png',
  'DS-8_Enforcer_Armor_Render.png',
  'DS-8_Juggernaut_Armor_Render.png',
  'DS-8_Ronin_Armor_Render.png',
  'DS-8_Assassin_Armor_Render.png',
  'DS-8_Shocktrooper_Armor_Render.png',
  'DS-8_Bulldozer_Armor_Render.png',
  'DS-8_Hardened_Veteran_Body_Icon.png',
  'DS-8_Bulldozer_Body_Icon.png',
  'DS-8_Body_Icon.png',
]
# O-100 候选
candidates_o100 = [
  'O-100_Freedom_Bringer_Armor_Render.png',
  'O-100_Legend_Armor_Render.png',
  'O-100_Mars_Armor_Render.png',
  'O-100_Shark_Armor_Render.png',
  'O-100_Vanguard_Armor_Render.png',
  'O-100_Hero_Armor_Render.png',
  'O-100_Freedom_Bringer_Body_Icon.png',
  'O-100_Body_Icon.png',
  # 中文wiki常见翻译
  'O-100_The_Legend_Armor_Render.png',
]
found = False
for c in candidates_ds8:
    if try_dl('DS-8', c):
        found = True
        break
if not found:
    print(f"[MISS] DS-8: no candidate matched")

found = False
for c in candidates_o100:
    if try_dl('O-100', c):
        found = True
        break
if not found:
    print(f"[MISS] O-100: no candidate matched")
