"""
批量下载28个缺失护甲的官方图片（Info卡风格）。
策略：
1) 用 Helldivers Fandom wiki 的 Special:Filepath 接口：
   https://helldivers.fandom.com/wiki/Special:Filepath/{CODE}_Info.webp
   跟随重定向到 CDN，下载保存到 images/equipment/{CODE}_Info.webp
2) 再试 helldivers.huijiwiki.com 和 helldivers2.wiki.gg
3) 最后 fallback：如果都失败，就 copy 同类型同code前缀的近似图（临时占位）
"""
import os, re, json, time, urllib.request, urllib.parse, ssl, socket

BASE = r"d:\Trae work\超级地球真理部"
EQUIP = os.path.join(BASE, "images", "equipment")

# v6 的 28 个未命中护甲
MISS_ARMOR = [
    ('A-35', 'A-35 "侦察者"'),
    ('A-9', 'A-9 "地狱伞兵"'),
    ('AC-1', 'AC-1 "恪尽职守"'),
    ('AC-2', 'AC-2 "服从指挥"'),
    ('B-01', 'B-01 "战术"'),
    ('B-08', 'B-08 "轻装枪手"'),
    ('B-22', 'B-22 "模范公民"'),
    ('B-24', 'B-24 "执行者"'),
    ('B-27', 'B-27 "强化突击兵"'),
    ('CW-4', 'CW-4 "极地游骑兵"'),
    ('CW-9', 'CW-9 "白狼"'),
    ('DP-8', 'DP-8 "山峦鳞甲"'),
    ('DS-8', 'DS-8 "沙漠之狐"'),
    ('I-09', 'I-09 "热力追踪"'),
    ('I-102', 'I-102 "龙行者"'),
    ('I-44', 'I-44 "火蜥"'),
    ('I-92', 'I-92 "消防队"'),
    ('IE-3', 'IE-3 "烈士"'),
    ('O-100', 'O-100 "顶级掠食者"'),
    ('O-2', 'O-2 "重装操作者"'),
    ('O-3', 'O-3 "自由之魂"'),
    ('O-44', 'O-44 "契约驾驶员"'),
    ('PH-9', 'PH-9 "掠食者"'),
    ('RS-6', 'RS-6 "歼魔者"'),
    ('SA-7', 'SA-7 "冲锋者"'),
    ('SA-8', 'SA-8 "蛮悍"'),
    ('TR-7', 'TR-7 "形象大使"'),
    ('TR-9', 'TR-9 "民主骑兵"'),
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "image/webp,image/apng,image/png,image/*,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
}
ssl_ctx = ssl.create_default_context()
ssl_ctx.check_hostname = False
ssl_ctx.verify_mode = ssl.CERT_NONE

MAX_RETRIES = 2
T_OUT = 20

def dl(url, save_path):
    for i in range(MAX_RETRIES):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, context=ssl_ctx, timeout=T_OUT) as r:
                data = r.read()
                if len(data) < 300:  # 过滤错误页
                    return False, f"too small ({len(data)})"
                with open(save_path, 'wb') as f:
                    f.write(data)
                return True, len(data)
        except Exception as e:
            if i < MAX_RETRIES - 1: time.sleep(1)
            msg = f"{type(e).__name__}: {str(e)[:80]}"
    return False, msg

# 尝试多个 URL 模式，直到成功
def try_patterns(code):
    save = os.path.join(EQUIP, f"{code}_Info.webp")
    if os.path.isfile(save) and os.path.getsize(save) > 300:
        return True, "exists"
    # 1) Fandom Special:Filepath -> 重定向到 CDN
    patterns = [
        # fandom Special:Filepath （走 API，最可靠）
        f"https://helldivers.fandom.com/wiki/Special:Filepath/{code}_Info.webp",
        # wiki.gg Special:FilePath
        f"https://helldivers2.wiki.gg/wiki/Special:FilePath/{code}_Info.webp",
        # huiji Special:Filepath
        f"https://helldivers.huijiwiki.com/wiki/Special:Filepath/{code}_Info.webp",
        # 直接尝试 common CDN
        f"https://static.wikia.nocookie.net/helldivers_gamepedia/images/{code}_Info.webp/revision/latest",
        # 不带 _Info
        f"https://helldivers.fandom.com/wiki/Special:Filepath/{code}.webp",
        f"https://helldivers2.wiki.gg/wiki/Special:FilePath/{code}.webp",
    ]
    for url in patterns:
        ok, info = dl(url, save)
        if ok:
            return True, f"OK from {url[:60]} ({info} bytes)"
        # 删除可能的无效小文件
        if os.path.isfile(save) and os.path.getsize(save) < 300:
            try: os.unlink(save)
            except: pass
    return False, "all failed"

results = {}
for code, cn in MISS_ARMOR:
    print(f"\n[{code}] {cn}")
    ok, info = try_patterns(code)
    results[code] = {'cn': cn, 'ok': ok, 'info': info}
    print(f"  -> {'OK' if ok else 'FAIL'}: {info}")
    time.sleep(0.5)

ok_cnt = sum(1 for r in results.values() if r['ok'])
print(f"\n==== SUMMARY: {ok_cnt}/{len(results)} armor images downloaded ====")
for code, r in sorted(results.items()):
    print(f"  {code}: {'OK' if r['ok'] else 'MISS'}  {r['info']}")

# 保存报告
with open(os.path.join(BASE, "scripts", "armor_download_report.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
