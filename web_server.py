"""
web_server.py
Zero-dependency HTTP server for serving the Udo Bot (autobot - Copy) static page
and health/info JSON endpoints on Railway or locally.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

BASE_DIR = Path(__file__).resolve().parent
INDEX_HTML_PATH = BASE_DIR / "index.html"


class AutobotHandler(BaseHTTPRequestHandler):
    server_version = "AutobotCopyWeb/1.0"

    def _send_bytes(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _send_json(self, status: int, payload: dict) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self._send_bytes(status, "application/json; charset=utf-8", raw)

    def do_HEAD(self) -> None:
        self.do_GET()

    def do_GET(self) -> None:
        path = urlparse(self.path).path.rstrip("/") or "/"

        if path == "/health":
            self._send_json(
                200,
                {
                    "ok": True,
                    "app": "autobot-copy",
                    "name": "Udo WhatsApp Assistant",
                    "login_required": False,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                },
            )
            return

        if path == "/api/info":
            self._send_json(
                200,
                {
                    "ok": True,
                    "app": "autobot-copy",
                    "bot_name": "Udo Bot",
                    "engine": "Selenium (undetected-chromedriver) + Gemini Multi-Model Failover",
                    "typing_wpm": 85,
                    "database": "SQLite 3 (WAL mode)",
                    "login_required": False,
                    "commands": [
                        "udo stop running",
                        "udo wake up",
                        "udo i dey <location>",
                    ],
                },
            )
            return

        if path in ("/", "/index.html"):
            if INDEX_HTML_PATH.exists():
                self._send_bytes(200, "text/html; charset=utf-8", INDEX_HTML_PATH.read_bytes())
                return
            self._send_bytes(404, "text/plain; charset=utf-8", b"index.html not found")
            return

        self._send_json(404, {"ok": False, "error": "Not found"})

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    port = int(os.getenv("PORT", "8080"))
    host = "0.0.0.0"
    httpd = ThreadingHTTPServer((host, port), AutobotHandler)
    print(f"Autobot Copy web server listening on http://{host}:{port}", flush=True)
    httpd.serve_forever()


if __name__ == "__main__":
    main()
