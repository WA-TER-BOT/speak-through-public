#!/usr/bin/env python3
"""生成本地配置并启动静态文件服务。"""

from __future__ import annotations

import argparse
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"
SCRIPTS_DIR = Path(__file__).resolve().parent

sys.path.insert(0, str(SCRIPTS_DIR))
from apply_config import load_dotenv, main as apply_config  # noqa: E402


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


class SpeakHandler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "text/javascript",
        ".mjs": "text/javascript",
        ".json": "application/json",
        ".webmanifest": "application/manifest+json",
        ".wasm": "application/wasm",
        ".gz": "application/gzip",
        ".css": "text/css",
        ".html": "text/html",
        ".svg": "image/svg+xml",
        ".ico": "image/x-icon",
        ".png": "image/png",
        ".txt": "text/plain",
    }

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, format: str, *args) -> None:
        sys.stderr.write("%s - %s\n" % (self.address_string(), format % args))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="在本地启动 Speak through")
    parser.add_argument("--host", default=None, help="监听地址，默认 127.0.0.1")
    parser.add_argument("--port", type=int, default=None, help="监听端口，默认 8080")
    return parser.parse_args()


def main() -> None:
    configure_stdio()
    args = parse_args()
    load_dotenv(ROOT / ".env")
    apply_config()

    index_file = SITE_DIR / "index.html"
    if not index_file.is_file():
        raise SystemExit(f"找不到站点文件：{index_file}")

    host = args.host or os.environ.get("SPEAK_HOST", "127.0.0.1")
    try:
        port = args.port if args.port is not None else int(os.environ.get("SPEAK_PORT", "8080"))
    except ValueError as exc:
        raise SystemExit("SPEAK_PORT 必须是数字端口。") from exc

    if not (1 <= port <= 65535):
        raise SystemExit("端口必须在 1 到 65535 之间。")

    handler = partial(SpeakHandler, directory=str(SITE_DIR))
    try:
        server = ThreadingHTTPServer((host, port), handler)
    except OSError as exc:
        raise SystemExit(
            f"无法监听 {host}:{port}。请换一个端口，例如 --port 9000。原始错误：{exc}"
        ) from exc

    url_host = "127.0.0.1" if host in {"0.0.0.0", "::"} else host
    print(f"Speak through 已启动：http://{url_host}:{port}/")
    print("按 Ctrl+C 停止服务。")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
