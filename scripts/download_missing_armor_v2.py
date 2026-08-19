"""
从 wiki.gg Armor 页面抓取的 205 个护甲图片 URL，下载缺失的 28 个护甲
保存为 images/equipment/{CODE}_Info.webp (或.png，保留原后缀后转webp)
"""
import os, re, io, ssl, urllib.request, time, json

# 用之前 evaluate 拿到的 img 数组（我把 alt/src 抄到这里作为基础 MAP）
# 如果 alt/CODE 匹配就用
ALL_IMG_DATA = [
  # (alt_filename_guess, code, src_url) - 我从 alt 里提取 code
]
# 实际上，我直接在下面根据 evaluate 的输出写 MAP
# 为了简单，我直接写 CODE -> (page_file_basename, 原始URL) 映射
URL_MAP = {}
RAW = [
  # 格式: (CODE, wiki_gg_file_basename)
  ('A-35', 'A-35_Recon_Body_Icon.png'),
  ('A-9', 'A-9_Helljumper_Armor_Render.png'),
  ('AC-1', 'AC-1_Dutiful_Armor_Render.png'),
  ('AC-2', 'AC-2_Obedient_Armor_Render.png'),
  ('B-01', 'B-01_Tactical_v1_Armor_Render.png'),
  ('B-08', 'B-08_Light_Gunner_Armor_Render.png'),
  ('B-22', 'B-22_Model_Citizen_Armor_Render.png'),
  ('B-24', 'B-24_Enforcer_Body_Icon.png'),
  ('B-27', 'B-27_Fortified_Commando_Armor_Render.png'),
  ('CW-4', 'CW-4_Arctic_Ranger_Armor_Render.png'),
  ('CW-9', 'CW-9_White_Wolf_Armor_Render.png'),
  ('DP-8', 'DP-8_Mountain-Scaled_Armor_Render.png'),
  ('DS-8', ''),  # 待填
  ('I-09', 'I-09_Heatseeker_Armor_Render.png'),
  ('I-102', 'I-102_Draconaught_Armor_Render.png'),
  ('I-44', 'I-44_Salamander_Armor_Render.png'),
  ('I-92', 'I-92_Fire_Fighter_Armor_Render.png'),
  ('IE-3', 'IE-3_Martyr_Armor_Render.png'),
  ('O-100', ''),  # 待填
  ('O-2', ''),   # 待填
  ('O-3', 'O-3_Free_Spirit_Armor_Render.png'),
  ('O-44', 'O-44_Bonded_Pilot_Armor_Render.png'),
  ('PH-9', 'PH-9_Predator_Body_Icon.png'),
  ('RS-6', 'RS-6_Fiend_Destroyer_Armor_Render.png'),
  ('SA-7', 'SA-7_Headfirst_Armor_Render.png'),
  ('SA-8', ''),  # 待填
  ('TR-7', 'TR-7_Ambassador_of_the_Brand_Armor_Render.png'),
  ('TR-9', 'TR-9_Cavalier_of_Democracy_Armor_Render.png'),
]
# wiki.gg 的 thumbnail 根目录
BASE_THUMB = "https://helldivers.wiki.gg/images/thumb/"
# 对于每个文件名，我们得知道它的 2 级 hash 目录（MD5前缀）。MediaWiki 命名规则：
# hash = md5(filename), 子目录 = hash[0] / hash[0:2]
# 所以 URL = f"https://helldivers.wiki.gg/images/thumb/{h1}/{h12}/{filename}/123px-{filename}"
import hashlib
def wiki_url(fname, px='123px'):
    if not fname: return None
    m = hashlib.md5(fname.encode('utf-8')).hexdigest()
    h1, h12 = m[0], m[0:2]
    return f"https://helldivers.wiki.gg/images/thumb/{h1}/{h12}/{fname}/{px}-{fname}"

ROOT = r"d:\Trae work\超级地球真理部"
EQUIP = os.path.join(ROOT, "images", "equipment")

ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE
HEADERS = {
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/122.0 Safari/537.36",
  "Accept": "image/avif,image/webp,image/apng,image/png,image/*,*/*;q=0.8",
  "Referer": "https://helldivers.wiki.gg/wiki/Armor",
  "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
}

results = {}
for code, fname in RAW:
    save = os.path.join(EQUIP, f"{code}_Info.webp")
    if os.path.isfile(save) and os.path.getsize(save) > 300:
        results[code] = ('exists', save)
        print(f"[SKIP] {code} already exists")
        continue
    if not fname:
        results[code] = ('no_fname', None)
        print(f"[MISS] {code}: no filename in MAP, skip")
        continue
    url = wiki_url(fname)
    # 同时尝试不带 px 的原图（/images/{h1}/{h12}/{fname}）
    raw_url = None
    try:
        m = hashlib.md5(fname.encode('utf-8')).hexdigest()
        h1, h12 = m[0], m[0:2]
        raw_url = f"https://helldivers.wiki.gg/images/{h1}/{h12}/{fname}"
    except: pass
    ok = False
    for u in [url, raw_url]:
        if u is None: continue
        try:
            req = urllib.request.Request(u, headers=HEADERS)
            with urllib.request.urlopen(req, context=ssl_ctx, timeout=25) as r:
                data = r.read()
                if len(data) < 300: 
                    print(f"  [WARN] {code} url={u[-60:]} too small ({len(data)}) skip")
                    continue
                # 写入（如果原始是png就先以webp后缀保存，后面再转；浏览器可以读png内容即使后缀是webp）
                with open(save, 'wb') as f:
                    f.write(data)
                results[code] = ('ok', len(data))
                print(f"[OK] {code} <= {os.path.basename(fname)} ({len(data)} bytes)")
                ok = True
                break
        except Exception as e:
            print(f"  [ERR] {code}: {type(e).__name__}: {str(e)[:100]}")
            time.sleep(1)
    if not ok and code not in results:
        results[code] = ('fail', None)
    time.sleep(0.2)

# 输出总结
print("\n==== SUMMARY ====")
ok_count = sum(1 for v in results.values() if v[0] in ('ok','exists'))
for code, (status, info) in sorted(results.items()):
    print(f"  {code:6s}: {status:8s} {info}")
print(f"\n{ok_count}/{len(RAW)} armors downloaded or exists")

# DS-8, O-100, O-2, SA-8 等未映射的，后面处理
missing_codes = [c for c,(s,_) in results.items() if s in ('no_fname','fail')]
if missing_codes:
    print(f"\nRemaining missing: {missing_codes}")
