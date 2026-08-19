import http.server
import socketserver
import os
import sys
import gzip
import webbrowser
import threading
import time
from datetime import datetime, timedelta, timezone

PORT = 8080

# Change to the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)

# File types that benefit from gzip compression
GZIP_TYPES = {
    '.json', '.html', '.js', '.css', '.svg', '.txt', '.xml'
}

# Static asset types that should be cached long-term (immutable assets)
# HTML and JSON are excluded from long-term cache since they change frequently
CACHEABLE_TYPES = {
    '.png', '.jpg', '.jpeg', '.webp', '.gif', '.svg',
    '.js', '.css', '.ico', '.woff', '.woff2'
}


class BetterHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP handler with gzip compression and long-term caching for static assets."""

    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')

        # Add caching headers based on file extension (strip query params)
        clean_path = self.path.split('?')[0]
        ext = os.path.splitext(clean_path)[1].lower()
        if ext in CACHEABLE_TYPES:
            expiry = datetime.now(timezone.utc) + timedelta(days=7)
            self.send_header('Cache-Control', 'public, max-age=604800')
            self.send_header('Expires', expiry.strftime('%a, %d %b %Y %H:%M:%S GMT'))
        elif ext in ('.html', '.json'):
            # HTML and JSON are data files that change frequently — no caching
            self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
            self.send_header('Pragma', 'no-cache')
            self.send_header('Expires', '0')

        super().end_headers()

    def do_GET(self):
        """Override to apply gzip compression for text-based responses."""
        # Strip query parameters for file lookup
        clean_path = self.path.split('?')[0]
        path = self.translate_path(clean_path)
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
