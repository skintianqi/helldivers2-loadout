"""快速测试几个下载URL是否有效"""
import urllib.request
import urllib.error

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

test_urls = [
    # Selenestica (从报告看，之前成功了142个，URL格式应该是对的)
    "https://cdn.jsdelivr.net/gh/Selenestica/image-helldivers2@main/public/images/ar-23_liberator_info.webp",
    "https://cdn.jsdelivr.net/gh/Selenestica/image-helldivers2@main/public/images/AR-23_Liberator_Info.webp",
    # Fandom Special:FilePath (可能会重定向到CDN，但可能需要处理Cloudflare)
    "https://helldivers.fandom.com/wiki/Special:FilePath/AR-23_Liberator_Info.webp",
    "https://helldivers.fandom.com/wiki/Special:FilePath/AR-23_Liberator_Info.png",
    # Fandom 直接 CDN 格式
    "https://static.wikia.nocookie.net/helldivers_gamepedia/images/a/ar/AR-23_Liberator_Info.webp/revision/latest",
    "https://static.wikia.nocookie.net/helldivers_gamepedia/images/a/ar/AR-23_Liberator_Info.png/revision/latest",
]

for url in test_urls:
    print(f"\n测试: {url}")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            ct = resp.headers.get("Content-Type", "")
            cl = resp.headers.get("Content-Length", "?")
            data = resp.read(500)
            print(f"  ✓ Status: {resp.status} | CT: {ct} | Size: {cl} | first-bytes: {len(data)}")
    except urllib.error.HTTPError as e:
        print(f"  ✗ HTTP {e.code}")
    except Exception as e:
        print(f"  ✗ Error: {e}")
