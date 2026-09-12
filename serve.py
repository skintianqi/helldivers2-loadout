import http.server
import socketserver
import os
import sys
import gzip
import webbrowser
import threading
import time
import json
import codecs
from datetime import datetime, timedelta, timezone

PORT = 8080

# Change to the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)

# 用户配装 JSON 文件路径
USER_LOADOUTS_FILE = os.path.join(SCRIPT_DIR, 'zh-stats', 'user-loadouts-用户配装.json')

# File types that benefit from gzip compression
GZIP_TYPES = {
    '.json', '.html', '.js', '.css', '.svg', '.txt', '.xml'
}

# Static asset types that should be cached long-term (immutable assets)
CACHEABLE_TYPES = {
    '.png', '.jpg', '.jpeg', '.webp', '.gif', '.svg', '.ico', '.woff', '.woff2'
}


class BetterHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP handler with gzip compression and long-term caching for static assets."""

    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')

        # Add caching headers based on file extension
        # Strip query string first — ?v=4.0 would otherwise make splitext return '.0'
        clean_path = self.path.split('?', 1)[0]
        ext = os.path.splitext(clean_path)[1].lower()
        if ext in CACHEABLE_TYPES and ext != '.json':
            expiry = datetime.now(timezone.utc) + timedelta(days=7)
            self.send_header('Cache-Control', 'public, max-age=604800')
            self.send_header('Expires', expiry.strftime('%a, %d %b %Y %H:%M:%S GMT'))
        elif ext in ('.json', '.html', '.js', '.css'):
            # Data/HTML/JS/CSS files: no cache, always fetch fresh
            self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
            self.send_header('Pragma', 'no-cache')
            self.send_header('Expires', '0')

        super().end_headers()

    def do_GET(self):
        """Override to apply gzip compression for text-based responses."""
        # First, let the parent handle 404s and directory listings
        path = self.translate_path(self.path)
        if not os.path.exists(path) or os.path.isdir(path):
            return super().do_GET()

        ext = os.path.splitext(path)[1].lower()
        # Only apply gzip for text-based types
        if ext not in GZIP_TYPES:
            return super().do_GET()

        # Check if client supports gzip
        accept_encoding = self.headers.get('Accept-Encoding', '')
        if 'gzip' not in accept_encoding.lower():
            return super().do_GET()

        # Read the file, compress it, and serve
        try:
            with open(path, 'rb') as f:
                content = f.read()
        except OSError:
            return super().do_GET()

        original_size = len(content)
        if original_size <= 1024:
            # Too small to benefit from compression
            return super().do_GET()

        compressed = gzip.compress(content, compresslevel=6)
        if len(compressed) >= original_size:
            # Compression didn't help; serve original
            return super().do_GET()

        # Serve compressed content
        try:
            self.send_response(200)
            ctype = self.guess_type(path)
            if ctype:
                self.send_header('Content-Type', ctype)
            self.send_header('Content-Encoding', 'gzip')
            self.send_header('Vary', 'Accept-Encoding')
            self.send_header('Content-Length', str(len(compressed)))
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(compressed)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def log_message(self, format, *args):
        # Suppress noisy request logs for images, keep errors and other requests
        if self.command == 'GET' and args and isinstance(args[0], str) and args[0].startswith('/images/'):
            return
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), format % args))

    # ===== 用户配装 API =====

    def _send_json(self, status_code, data):
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _load_user_loadouts(self):
        """读取用户配装 JSON（带 UTF-8 BOM 兼容）"""
        if not os.path.exists(USER_LOADOUTS_FILE):
            return {'terminids': [], 'automatons': [], 'illuminate': []}
        try:
            with codecs.open(USER_LOADOUTS_FILE, 'r', 'utf-8-sig') as f:
                data = json.load(f)
            # 确保三个战线都存在
            for faction in ('terminids', 'automatons', 'illuminate'):
                if faction not in data:
                    data[faction] = []
            return data
        except Exception as e:
            sys.stderr.write(f"[API] 读取用户配装失败: {e}\n")
            return {'terminids': [], 'automatons': [], 'illuminate': []}

    def _save_user_loadouts(self, data):
        """保存用户配装 JSON（带 UTF-8 BOM）"""
        try:
            os.makedirs(os.path.dirname(USER_LOADOUTS_FILE), exist_ok=True)
            with codecs.open(USER_LOADOUTS_FILE, 'w', 'utf-8-sig') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            sys.stderr.write(f"[API] 保存用户配装失败: {e}\n")
            return False

    def do_POST(self):
        """保存一套用户配装 — POST /api/user-loadouts"""
        if self.path != '/api/user-loadouts':
            return self._send_json(404, {'error': 'Not Found'})
        try:
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode('utf-8')
            payload = json.loads(body)
        except Exception as e:
            return self._send_json(400, {'error': f'Invalid JSON: {e}'})

        faction = payload.get('faction', 'terminids')
        if faction not in ('terminids', 'automatons', 'illuminate'):
            return self._send_json(400, {'error': f'Invalid faction: {faction}'})

        name = (payload.get('name') or '').strip()
        if not name:
            return self._send_json(400, {'error': '配装名称不能为空'})

        build = payload.get('build') or {}
        user_loadouts = self._load_user_loadouts()

        # 同名则覆盖
        existing_idx = next((i for i, b in enumerate(user_loadouts[faction])
                           if b.get('name') == name), -1)
        entry = {
            'name': name,
            'source': payload.get('source') or '我自己',
            'build': build,
            'notes': payload.get('notes') or ''
        }
        if existing_idx >= 0:
            user_loadouts[faction][existing_idx] = entry
            action = 'updated'
        else:
            user_loadouts[faction].append(entry)
            action = 'saved'

        if self._save_user_loadouts(user_loadouts):
            sys.stderr.write(f"[API] 配装 {action}: [{faction}] {name}\n")
            self._send_json(200, {'status': 'ok', 'action': action, 'name': name})
        else:
            self._send_json(500, {'error': '写入文件失败'})

    def do_DELETE(self):
        """删除一套用户配装 — DELETE /api/user-loadouts?faction=terminids&name=xxx"""
        if not self.path.startswith('/api/user-loadouts'):
            return self._send_json(404, {'error': 'Not Found'})

        try:
            from urllib.parse import urlparse, parse_qs
            parsed = urlparse(self.path)
            params = parse_qs(parsed.query)
            faction = (params.get('faction') or ['terminids'])[0]
            name = (params.get('name') or [''])[0]
        except Exception:
            return self._send_json(400, {'error': 'Bad request'})

        if faction not in ('terminids', 'automatons', 'illuminate'):
            return self._send_json(400, {'error': f'Invalid faction: {faction}'})
        if not name:
            return self._send_json(400, {'error': '配装名称不能为空'})

        user_loadouts = self._load_user_loadouts()
        before = len(user_loadouts.get(faction, []))
        user_loadouts[faction] = [
            b for b in user_loadouts.get(faction, [])
            if b.get('name') != name
        ]
        after = len(user_loadouts[faction])

        if before == after:
            return self._send_json(404, {'error': f'未找到配装: {name}'})

        if self._save_user_loadouts(user_loadouts):
            sys.stderr.write(f"[API] 配装删除: [{faction}] {name}\n")
            self._send_json(200, {'status': 'ok', 'action': 'deleted', 'name': name})
        else:
            self._send_json(500, {'error': '写入文件失败'})


def open_browser():
    url = f"http://localhost:{PORT}/loadout-visual.html"
    time.sleep(1.2)  # Wait a moment for server to bind
    try:
        webbrowser.open(url, new=2)
        print(f"[Auto] Opening browser at {url}")
    except Exception as e:
        print(f"[Auto] Could not open browser: {e}")


def main():
    handler = BetterHTTPRequestHandler

    # Use ThreadingHTTPServer for concurrent request handling (critical for
    # serving many image files in parallel — a single-threaded server serializes
    # every image request, making the page feel very slow).
    try:
        httpd = http.server.ThreadingHTTPServer(("", PORT), handler)
    except OSError as e:
        print(f"\n[ERROR] Port {PORT} is already in use. ({e})")
        print("Please close the program using that port and try again.")
        print(f"Or manually open: http://localhost:{PORT}/loadout-visual.html")
        input("\nPress Enter to exit...")
        sys.exit(1)

    banner = [
        "",
        "=" * 56,
        "  Helldivers 2 - 配装推荐系统  Local Server",
        "=" * 56,
        f"  Serving from: {SCRIPT_DIR}",
        f"  URL (配装页面): http://localhost:{PORT}/loadout-visual.html",
        f"  URL (战备训练): http://localhost:{PORT}/stratagem-trainer.html",
        f"  URL (根目录):   http://localhost:{PORT}/",
        "=" * 56,
        "  Features: gzip compression + 7-day cache for static assets",
        "  Press Ctrl+C to stop the server",
        "=" * 56,
        "",
    ]
    print("\n".join(banner))

    # Auto-open browser in background thread
    threading.Thread(target=open_browser, daemon=True).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n[Server] Stopped by user. For liberty!")
        httpd.server_close()


if __name__ == "__main__":
    main()
