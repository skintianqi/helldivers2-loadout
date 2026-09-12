"""
Helldivers 2 配装系统 · 系统级运维工具
======================================
图片检查、自动备份、打包、端口管理、清理临时文件、JSON 校验。
零 AI 依赖，纯 Python CLI，从零配置用户直接可用。

安装:
    pip install pillow

使用:
    python system_ops.py check-images     # 图片分辨率检查
    python system_ops.py backup           # 自动备份
    python system_ops.py pack --out out.zip  # 打包
    python system_ops.py port-check       # 端口排查
    python system_ops.py cleanup          # 清理临时文件
    python system_ops.py json-verify      # JSON 校验
"""

import argparse
import datetime
import json
import os
import socket
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent.parent  # 项目根


def check_images():
    """PIL 检查 images/ 下所有图片的实际分辨率"""
    try:
        from PIL import Image
    except ImportError:
        print("❌ Pillow 未安装: pip install pillow")
        return False

    img_dirs = ["images/equipment", "images/stratagems"]
    bad = []
    total = 0
    min_px = 400

    for subdir in img_dirs:
        d = ROOT / subdir
        if not d.exists():
            print(f"⚠️  跳过不存在的目录: {subdir}")
            continue
        for f in d.iterdir():
            if f.suffix.lower() not in (".webp", ".png", ".jpg", ".svg", ".gif"):
                continue
            total += 1
            if f.suffix.lower() == ".svg":
                continue  # SVG 是矢量，跳过
            try:
                img = Image.open(f)
                w, h = img.size
                size_kb = f.stat().st_size / 1024
                if w < min_px or h < min_px or size_kb < 15:
                    bad.append((f.name, w, h, f"{size_kb:.1f}KB"))
            except Exception as e:
                bad.append((f.name, "ERR", str(e), f"{f.stat().st_size/1024:.1f}KB"))

    print(f"📷 共扫描 {total} 张图片，发现 {len(bad)} 张疑似缩略图/破损:")
    if bad:
        for name, w, h, sz in bad:
            print(f"  ⚠️  {name}  {w}x{h}  {sz}")
        print(f"\n💡 建议删除或替换以上低质量图片")
    else:
        print("  ✅ 全部图片分辨率正常")
    return len(bad) == 0


def backup(exclude=None):
    """创建时间戳备份"""
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    dst = ROOT / f"backup_{ts}"
    dst.mkdir()

    excludes = exclude or [
        "backup_*", "_release_package", ".git", ".trae-memory",
        "_*.py", "fix_plan.txt", "scan_result.txt",
        ".agents", ".claude", ".qoder", ".vscode",
    ]

    import shutil
    for item in ROOT.iterdir():
        name = item.name
        skip = False
        for pat in excludes:
            if "*" in pat:
                import fnmatch
                if fnmatch.fnmatch(name, pat):
                    skip = True
                    break
            elif name == pat:
                skip = True
                break
        if skip:
            print(f"  ⏭️  跳过: {name}")
            continue

        try:
            if item.is_dir():
                shutil.copytree(item, dst / name)
            else:
                shutil.copy2(item, dst / name)
            print(f"  ✅ 复制: {name}")
        except Exception as e:
            print(f"  ❌ 失败: {name} — {e}")

    total = sum(f.stat().st_size for f in dst.rglob("*") if f.is_file())
    count = sum(1 for f in dst.rglob("*") if f.is_file())
    print(f"\n✅ 备份完成: backup_{ts} ({count} files, {total/1024/1024:.1f} MB)")
    return True


def pack(out="release.zip", exclude=None):
    """打包项目为 zip"""
    excludes = exclude or [
        "backup_*", "_release_package", ".git", ".trae-memory",
        "_*.py", "fix_plan.txt", "scan_result.txt", "Helldivers2-Loadout*.zip",
        ".agents", ".claude", ".qoder", ".vscode", ".trae/skills/agent-browser",
        ".trae/skills/find-skills", ".trae/skills/frontend-design",
    ]

    import fnmatch

    print(f"📦 正在打包到 {out} ...")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for item in ROOT.iterdir():
            name = item.name
            skip = False
            for pat in excludes:
                if "*" in pat:
                    if fnmatch.fnmatch(name, pat):
                        skip = True
                        break
                elif name == pat:
                    skip = True
                    break
            if skip:
                continue

            if item.is_dir():
                for f in item.rglob("*"):
                    if f.is_file():
                        arcname = f.relative_to(ROOT)
                        # 也检查文件级排除
                        fskip = False
                        for pat in excludes:
                            if "*" in pat and fnmatch.fnmatch(f.name, pat):
                                fskip = True
                                break
                        if not fskip:
                            zf.write(f, arcname)
            else:
                zf.write(item, item.name)

    size = os.path.getsize(out) / 1024 / 1024
    print(f"✅ 打包完成: {out} ({size:.1f} MB)")
    return True


def port_check(port=8080):
    """检查端口是否被占用"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        result = s.connect_ex(("localhost", port))
        if result == 0:
            # 尝试找占用进程
            try:
                out = subprocess.check_output(["netstat", "-ano"], text=True, stderr=subprocess.DEVNULL)
                for line in out.splitlines():
                    if f":{port}" in line and "LISTENING" in line:
                        pid = line.split()[-1]
                        print(f"⚠️  端口 {port} 被 PID {pid} 占用")
                        # 尝试查进程名
                        try:
                            proc = subprocess.check_output(["tasklist", "/FI", f"PID eq {pid}"], text=True)
                            print(proc.splitlines()[3] if len(proc.splitlines()) > 3 else "")
                        except Exception:
                            pass
                        return pid
            except Exception:
                pass
            print(f"⚠️  端口 {port} 被占用（无法确定进程）")
            return True
        else:
            print(f"✅ 端口 {port} 空闲")
            return None


def kill_port(port=8080):
    """强制释放端口"""
    pid = port_check(port)
    if pid and str(pid).isdigit():
        try:
            subprocess.run(["taskkill", "/F", "/PID", str(pid)], check=True)
            print(f"✅ 已终止进程 PID {pid}")
        except Exception as e:
            print(f"❌ 终止失败: {e}")
    elif pid:
        print("❌ 无法确定进程 PID，请手动处理")
    else:
        print("✅ 端口未被占用，无需操作")


def cleanup():
    """清理临时文件"""
    patterns = ["_*.py", "fix_plan.txt", "scan_result.txt", "skills-lock.json"]
    removed = 0
    for pat in patterns:
        for f in ROOT.glob(pat):
            try:
                f.unlink()
                print(f"  🗑️  {f.name}")
                removed += 1
            except Exception as e:
                print(f"  ❌ {f.name}: {e}")

    old_backups = sorted([d for d in ROOT.iterdir() if d.is_dir() and d.name.startswith("backup_")])
    if len(old_backups) > 1:
        to_remove = old_backups[:-1]  # 保留最新一个
        for d in to_remove:
            try:
                import shutil
                shutil.rmtree(d)
                print(f"  🗑️ {d.name}")
                removed += 1
            except Exception as e:
                print(f"  ❌ {d.name}: {e}")

    print(f"\n✅ 清理完成，共删除 {removed} 项")


def json_verify():
    """校验 zh-stats/ 下所有 JSON"""
    stats_dir = ROOT / "zh-stats"
    if not stats_dir.exists():
        print(f"❌ 目录不存在: {stats_dir}")
        return False

    ok = True
    for f in sorted(stats_dir.glob("*.json")):
        try:
            with open(f, "r", encoding="utf-8-sig") as fp:
                data = json.load(fp)
            # 检查 BOM
            raw = open(f, "rb").read(3)
            bom = "✅" if raw == b"\xef\xbb\xbf" else "⚠️ 无 BOM"
            print(f"  ✅ {f.name}  {bom}")
        except Exception as e:
            print(f"  ❌ {f.name}: {e}")
            ok = False

    print(f"\n{'✅ 全部通过' if ok else '⚠️ 存在问题'}")
    return ok


def serve(port=8080):
    """启动服务器（前台）"""
    print(f"🚀 启动服务器 http://localhost:{port}/loadout-visual.html (Ctrl+C 停止)")
    os.chdir(ROOT)
    sys.path.insert(0, str(ROOT))
    # 直接 import serve.py 的 PORT
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("serve", ROOT / "serve.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        # serve.py 的 PORT 是模块级变量
        mod.PORT = port
        # 重新绑定并启动
        import http.server
        handler = http.server.SimpleHTTPRequestHandler
        with mod.socketserver.TCPServer(("", port), handler) as httpd:
            print(f"✅ 服务器已在端口 {port} 运行...")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")


def main():
    parser = argparse.ArgumentParser(description="Helldivers 2 配装系统运维工具")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("check-images", help="PIL 图片分辨率检查")
    sub.add_parser("backup", help="自动备份")

    p_pack = sub.add_parser("pack", help="打包 zip")
    p_pack.add_argument("--out", default="release.zip", help="输出文件名")

    p_pc = sub.add_parser("port-check", help="端口占用检查")
    p_pc.add_argument("--port", type=int, default=8080)

    p_kp = sub.add_parser("kill-port", help="释放被占用的端口")
    p_kp.add_argument("--port", type=int, default=8080)

    sub.add_parser("cleanup", help="清理临时文件")
    sub.add_parser("json-verify", help="JSON 语法 + BOM 校验")

    p_serve = sub.add_parser("serve", help="启动服务器")
    p_serve.add_argument("--port", type=int, default=8080)

    args = parser.parse_args()

    print("=" * 50)
    print("🛡️  Helldivers 2 配装系统 · 系统运维")
    print("=" * 50)
    print()

    cmds = {
        "check-images": lambda: check_images(),
        "backup": lambda: backup(),
        "pack": lambda: pack(args.out),
        "port-check": lambda: port_check(args.port),
        "kill-port": lambda: kill_port(args.port),
        "cleanup": lambda: cleanup(),
        "json-verify": lambda: json_verify(),
        "serve": lambda: serve(args.port),
    }
    cmds[args.command]()


if __name__ == "__main__":
    main()
