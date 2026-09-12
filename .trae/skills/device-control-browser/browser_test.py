"""
Helldivers 2 配装系统 · 浏览器自动化测试工具
==============================================
使用 Playwright 实现：冒烟测试、404 检查、视觉回归截图、Tab 切换测试。
零 AI 依赖，纯 Python CLI，从零配置用户直接可用。

安装:
    pip install playwright
    playwright install chromium

使用:
    python browser_test.py smoke           # 三 Tab 冒烟测试
    python browser_test.py check404        # 检查图片 404
    python browser_test.py fullshot        # 完整截图
    python browser_test.py tabtest         # Tab 切换测试
    python browser_test.py screenshot --url http://localhost:8080/loadout-visual.html --out shot.png
"""

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent.parent  # 项目根


def check_playwright():
    """检查 Playwright 是否可用"""
    try:
        from playwright.sync_api import sync_playwright
        return True, None
    except ImportError:
        return False, "Playwright 未安装。请运行: pip install playwright && playwright install chromium"


def start_server(port=8080):
    """启动 serve.py（如果端口未占用）"""
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.bind(("localhost", port))
        sock.close()
    except OSError:
        return None  # 端口已被占用，假设服务器已在运行
    proc = subprocess.Popen(
        [sys.executable, str(ROOT / "serve.py")],
        cwd=str(ROOT),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(2)
    return proc


def stop_server(proc):
    """停止服务器"""
    if proc:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def smoke_test(port=8080, out_dir=None):
    """冒烟测试：打开页面 → 切换三个 Tab → 截图"""
    ok, err = check_playwright()
    if not ok:
        print(f"❌ {err}")
        return False

    server_proc = start_server(port)
    base_url = f"http://localhost:{port}"
    tabs = ["配装推荐", "战备训练", "敌人情报"]
    results = {}

    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 900})

            print(f"🔗 打开 {base_url}/loadout-visual.html ...")
            resp = page.goto(f"{base_url}/loadout-visual.html", timeout=15000)
            results["主页面"] = resp.status if resp else "NO_RESPONSE"

            # 等待 SPA 渲染
            page.wait_for_load_state("networkidle", timeout=10000)
            time.sleep(1)

            if out_dir:
                os.makedirs(out_dir, exist_ok=True)
                page.screenshot(path=os.path.join(out_dir, "01_main.png"))

            # 找 Tab 按钮并切换
            for i, tab_name in enumerate(tabs):
                selector = f"button:has-text('{tab_name}'), .tab-item:has-text('{tab_name}'), [data-tab='{i}']"
                try:
                    page.click(selector, timeout=3000)
                    page.wait_for_load_state("networkidle", timeout=5000)
                    results[tab_name] = "OK"
                    if out_dir:
                        page.screenshot(path=os.path.join(out_dir, f"{i+1}_{tab_name}.png"))
                    print(f"  ✅ Tab {tab_name}: OK")
                except Exception as e:
                    results[tab_name] = f"FAIL: {e}"
                    print(f"  ❌ Tab {tab_name}: FAIL - {e}")

            browser.close()
    finally:
        stop_server(server_proc)

    print(f"\n📊 结果: {json.dumps(results, ensure_ascii=False, indent=2)}")
    all_ok = all(v == "OK" or (isinstance(v, int) and 200 <= v < 400) for v in results.values())
    print(f"{'✅ 全部通过' if all_ok else '⚠️ 存在问题'}")
    return all_ok


def check_404(port=8080):
    """检查 Network 请求中失败的资源"""
    ok, err = check_playwright()
    if not ok:
        print(f"❌ {err}")
        return

    server_proc = start_server(port)
    base_url = f"http://localhost:{port}"
    failures = []

    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()

            def on_response(resp):
                if resp.status >= 400:
                    failures.append({"url": resp.url, "status": resp.status})

            page.on("response", on_response)
            page.goto(f"{base_url}/loadout-visual.html", timeout=15000)
            page.wait_for_load_state("networkidle", timeout=15000)
            time.sleep(2)
            browser.close()
    finally:
        stop_server(server_proc)

    if not failures:
        print("✅ 未发现 404 资源，所有图片和脚本加载正常！")
    else:
        print(f"⚠️ 发现 {len(failures)} 个失败请求：")
        for f in failures:
            print(f"  {f['status']}  {f['url'][:80]}")


def fullshot(port=8080, out_dir="./screenshots"):
    """完整视觉回归截图"""
    return smoke_test(port=port, out_dir=out_dir)


def tabtest(port=8080):
    """Tab 切换专项测试"""
    return smoke_test(port=port)


def screenshot(url, out="screenshot.png", port=8080):
    """单页截图"""
    ok, err = check_playwright()
    if not ok:
        print(f"❌ {err}")
        return

    server_proc = None
    if port in url:
        server_proc = start_server(port)

    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.goto(url, timeout=15000)
            page.wait_for_load_state("networkidle", timeout=10000)
            time.sleep(1)
            page.screenshot(path=out, full_page=True)
            print(f"✅ 截图已保存: {out}")
            browser.close()
    finally:
        stop_server(server_proc)


def main():
    parser = argparse.ArgumentParser(description="Helldivers 2 配装系统浏览器测试")
    parser.add_argument("--port", type=int, default=8080, help="服务器端口")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("smoke", help="三 Tab 冒烟测试")
    sub.add_parser("check404", help="检查 404 资源")

    fs = sub.add_parser("fullshot", help="完整截图")
    fs.add_argument("--out", default="./screenshots", help="输出目录")

    ts = sub.add_parser("tabtest", help="Tab 切换测试")

    ss = sub.add_parser("screenshot", help="单页截图")
    ss.add_argument("--url", default="http://localhost:8080/loadout-visual.html", help="目标 URL")
    ss.add_argument("--out", default="screenshot.png", help="输出文件")

    args = parser.parse_args()

    print("=" * 50)
    print("🛡️  Helldivers 2 配装系统 · 浏览器自动化")
    print("=" * 50)
    print()

    if args.command == "smoke":
        smoke_test(port=args.port)
    elif args.command == "check404":
        check_404(port=args.port)
    elif args.command == "fullshot":
        fullshot(port=args.port, out_dir=args.out)
    elif args.command == "tabtest":
        tabtest(port=args.port)
    elif args.command == "screenshot":
        screenshot(url=args.url, out=args.out, port=args.port)


if __name__ == "__main__":
    main()
