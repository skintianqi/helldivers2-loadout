"""
Helldivers 2 配装系统 · 桌面自动化工具
======================================
鼠标、键盘、全屏截图、图像识别。PyAutoGUI 封装。
包含 Level 1（浏览器）和 Level 2（系统）的完整能力。

安装:
    pip install pyautogui pillow mss

使用:
    python desktop_auto.py screenshot --out desktop.png
    python desktop_auto.py click --x 500 --y 300
    python desktop_auto.py type --text "Hello"
    python desktop_auto.py hotkey --keys ctrl,c
    python desktop_auto.py open-browser
    python desktop_auto.py find-click --template icon.png
"""

import argparse
import sys
import time
import webbrowser
from pathlib import Path

try:
    import pyautogui
    pyautogui.FAILSAFE = True  # 甩到屏幕左上角立即终止
    PYAUTOGUI_OK = True
except ImportError:
    PYAUTOGUI_OK = False

try:
    import mss
    MSS_OK = True
except ImportError:
    MSS_OK = False


def check_deps():
    missing = []
    if not PYAUTOGUI_OK:
        missing.append("pyautogui")
    if missing:
        print(f"❌ 缺少依赖: {', '.join(missing)}")
        print("请运行: pip install pyautogui pillow mss")
        return False
    return True


def cmd_screenshot(args):
    if not MSS_OK:
        import pyautogui as pg
        img = pg.screenshot()
    else:
        with mss.mss() as sct:
            img = sct.grab(sct.monitors[0])
            # Convert mss screenshot to PIL-like
            import mss.tools
            mss.tools.to_png(img.rgb, img.size, output=args.out)
            print(f"✅ 截图已保存: {args.out}")
            return True

    img.save(args.out)
    print(f"✅ 截图已保存: {args.out}")


def cmd_click(args):
    pyautogui.click(x=args.x, y=args.y, button=args.button, clicks=args.clicks)
    print(f"✅ 点击 ({args.x}, {args.y}) [{args.button} x{args.clicks}]")


def cmd_double_click(args):
    pyautogui.doubleClick(x=args.x, y=args.y)
    print(f"✅ 双击 ({args.x}, {args.y})")


def cmd_right_click(args):
    pyautogui.rightClick(x=args.x, y=args.y)
    print(f"✅ 右键 ({args.x}, {args.y})")


def cmd_move(args):
    pyautogui.moveTo(x=args.x, y=args.y, duration=args.duration)
    print(f"✅ 移动到 ({args.x}, {args.y})")


def cmd_move_center(args):
    sw, sh = pyautogui.size()
    pyautogui.moveTo(sw // 2, sh // 2, duration=args.duration)
    print(f"✅ 移动到屏幕中心 ({sw//2}, {sh//2})")


def cmd_drag(args):
    pyautogui.moveTo(args.x1, args.y1)
    time.sleep(0.3)
    pyautogui.dragTo(args.x2, args.y2, duration=args.duration)
    print(f"✅ 拖拽 ({args.x1},{args.y1}) → ({args.x2},{args.y2})")


def cmd_type(args):
    pyautogui.typewrite(args.text, interval=0.02)
    print(f"✅ 输入文字: {args.text[:30]}{'...' if len(args.text) > 30 else ''}")


def cmd_hotkey(args):
    keys = [k.strip() for k in args.keys.split(",")]
    pyautogui.hotkey(*keys)
    print(f"✅ 组合键: {' + '.join(keys)}")


def cmd_scroll(args):
    pyautogui.scroll(args.amount)
    direction = "上滚" if args.amount > 0 else "下滚"
    print(f"✅ {direction} {abs(args.amount)} 格")


def cmd_open_browser(args):
    url = args.url or "http://localhost:8080/loadout-visual.html"
    print(f"🌐 打开浏览器: {url}")
    webbrowser.open(url)
    print("✅ 浏览器已启动")


def cmd_find_click(args):
    if not Path(args.template).exists():
        print(f"❌ 模板图片不存在: {args.template}")
        return False
    try:
        location = pyautogui.locateOnScreen(args.template, confidence=args.confidence)
    except TypeError:
        # pyautogui.locateOnScreen 在旧版本不支持 confidence
        location = pyautogui.locateOnScreen(args.template)

    if location:
        x, y = pyautogui.center(location)
        print(f"✅ 找到目标，位置: ({x}, {y})")
        if not args.dry_run:
            pyautogui.click(x, y)
            print("✅ 已点击")
        else:
            print("  (dry-run 模式，未实际点击)")
    else:
        print(f"❌ 未在屏幕上找到匹配的目标（尝试降低 --confidence 值）")
    return location is not None


def cmd_screen_info(args):
    sw, sh = pyautogui.size()
    mx, my = pyautogui.position()
    print(f"🖥️  屏幕: {sw}x{sh}  当前鼠标: ({mx}, {my})")


def main():
    parser = argparse.ArgumentParser(description="Helldivers 2 桌面自动化")
    sub = parser.add_subparsers(dest="command", required=True)

    ss = sub.add_parser("screenshot", help="全屏截图")
    ss.add_argument("--out", default="screenshot.png")

    cl = sub.add_parser("click", help="点击")
    cl.add_argument("--x", type=int, required=True)
    cl.add_argument("--y", type=int, required=True)
    cl.add_argument("--button", default="left", choices=["left", "right", "middle"])
    cl.add_argument("--clicks", type=int, default=1)

    dc = sub.add_parser("double-click", help="双击")
    dc.add_argument("--x", type=int, required=True)
    dc.add_argument("--y", type=int, required=True)

    rc = sub.add_parser("right-click", help="右键")
    rc.add_argument("--x", type=int, required=True)
    rc.add_argument("--y", type=int, required=True)

    mv = sub.add_parser("move", help="移动鼠标")
    mv.add_argument("--x", type=int, required=True)
    mv.add_argument("--y", type=int, required=True)
    mv.add_argument("--duration", type=float, default=0.3)

    mc = sub.add_parser("move-center", help="移动到屏幕中心")
    mc.add_argument("--duration", type=float, default=0.3)

    dr = sub.add_parser("drag", help="拖拽")
    dr.add_argument("--x1", type=int, required=True)
    dr.add_argument("--y1", type=int, required=True)
    dr.add_argument("--x2", type=int, required=True)
    dr.add_argument("--y2", type=int, required=True)
    dr.add_argument("--duration", type=float, default=0.5)

    tp = sub.add_parser("type", help="键盘输入")
    tp.add_argument("--text", required=True)

    hk = sub.add_parser("hotkey", help="组合键 (逗号分隔)")
    hk.add_argument("--keys", required=True, help="ctrl,c 或 ctrl,shift,r")

    sc = sub.add_parser("scroll", help="滚轮")
    sc.add_argument("--amount", type=int, default=3, help="正数上滚，负数下滚")

    ob = sub.add_parser("open-browser", help="打开默认浏览器")
    ob.add_argument("--url", default=None)

    fc = sub.add_parser("find-click", help="图像识别并点击")
    fc.add_argument("--template", required=True, help="模板图片路径")
    fc.add_argument("--confidence", type=float, default=0.8)
    fc.add_argument("--dry-run", action="store_true", help="只检测不点击")

    sub.add_parser("screen-info", help="屏幕分辨率 + 鼠标位置")

    args = parser.parse_args()

    if args.command not in ("screenshot", "screen-info", "open-browser") and not check_deps():
        return

    if args.command == "screenshot":
        cmd_screenshot(args)
    elif args.command == "click":
        cmd_click(args)
    elif args.command == "double-click":
        cmd_double_click(args)
    elif args.command == "right-click":
        cmd_right_click(args)
    elif args.command == "move":
        cmd_move(args)
    elif args.command == "move-center":
        cmd_move_center(args)
    elif args.command == "drag":
        cmd_drag(args)
    elif args.command == "type":
        cmd_type(args)
    elif args.command == "hotkey":
        cmd_hotkey(args)
    elif args.command == "scroll":
        cmd_scroll(args)
    elif args.command == "open-browser":
        cmd_open_browser(args)
    elif args.command == "find-click":
        cmd_find_click(args)
    elif args.command == "screen-info":
        cmd_screen_info(args)


if __name__ == "__main__":
    main()
