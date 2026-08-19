"""
测试Fandom Wiki CDN的MD5 hash路径规则
Fandom规则：
  对完整文件名做MD5，取hash[0]为一级目录，hash[0:2]为二级目录
  例: PH-56_Jaguar_Armor_Body.png
    MD5 -> ... 开头是68... 
    路径: 6/68/PH-56_Jaguar_Armor_Body.png
"""
import hashlib
import urllib.request
import urllib.error

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

def fandom_cdn_url(filename: str) -> str:
    md5 = hashlib.md5(filename.encode("utf-8")).hexdigest()
    level1 = md5[0]
    level2 = md5[:2]
    return (
        f"https://static.wikia.nocookie.net/helldivers_gamepedia/images/"
        f"{level1}/{level2}/{filename}/revision/latest"
    )

test_filenames = [
    # 武器 _Info 后缀 (webp和png都试)
    "AR-23_Liberator_Info.webp",
    "AR-23_Liberator_Info.png",
    "BR-14_Adjudicator_Info.webp",
    "BR-14_Adjudicator_Info.png",
    "PLAS-1_Scorcher_Info.webp",
    "PLAS-1_Scorcher_Info.png",
    # 护甲 (Armor_Body后缀)
    "SC-34_Infiltrator_Armor_Body.png",
    "SC-34_Infiltrator_Body.png",
    # 战备图标
    "Eagle_Airstrike.svg",
    "Eagle_Airstrike.webp",
]

# 先输出MD5路径
print("=== Fandom CDN URL 预览 ===")
for fn in test_filenames:
    url = fandom_cdn_url(fn)
    print(f"  {fn}")
    print(f"    -> {url}")

print("\n=== 开始下载测试 ===")
for fn in test_filenames:
    url = fandom_cdn_url(fn)
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Referer": "https://helldivers.fandom.com/"
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            ct = resp.headers.get("Content-Type", "")
            data = resp.read()
            is_ok = len(data) > 200 and "html" not in ct.lower()
            status = "✓" if is_ok else "✗"
            print(f"{status} {fn}: {resp.status} CT={ct} Size={len(data)}")
    except urllib.error.HTTPError as e:
        print(f"✗ {fn}: HTTP {e.code}")
    except Exception as e:
        print(f"✗ {fn}: {type(e).__name__}: {e}")
