import argparse
import hmac
import json
import re
import secrets
import subprocess
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit


class BlockbenchHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, directory, code, **kwargs):
        self.code = code
        self.root = directory
        super().__init__(*args, directory=str(directory), **kwargs)

    @property
    def host(self):
        return f"127.0.0.1:{self.server.server_port}"

    def send_head(self):
        parts = urlsplit(self.path).path.strip("/").split("/")
        allowed = {"assets", "content", "css", "dist", "font", "icons", "keymaps", "lang", "lib", "themes"}
        public_files = {"index.html", "favicon.png", "icon.png", "manifest.webmanifest"}
        path = Path(self.translate_path(self.path if parts[0] else "/index.html")).resolve()
        if self.headers.get("Host") != self.host:
            self.send_error(403)
            return None
        if (not path.is_relative_to(self.root) or not path.is_file()
                or (parts[0] and parts[0] not in allowed | public_files)):
            self.send_error(404)
            return None
        if not parts[0]:
            self.path = "/index.html"
        return super().send_head()

    def do_POST(self):
        if self.path != "/magic-hour/texture":
            self.send_error(404)
            return
        candidate = self.headers.get("X-Magic-Hour-Code", "").encode()
        if (self.headers.get("Host") != self.host
                or self.headers.get("Origin") != "http://" + self.host
                or not hmac.compare_digest(candidate, self.code)):
            self.send_error(403)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 1 <= length <= 512:
                raise ValueError()
            project_id = json.loads(self.rfile.read(length))["project_id"]
            if not isinstance(project_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", project_id):
                raise ValueError()
        except (ValueError, KeyError, TypeError, UnicodeError):
            self.send_error(400)
            return
        try:
            with TemporaryDirectory(prefix="magic-hour-texture-") as staging:
                image = Path(staging) / "image.png"
                subprocess.run(
                    ["mh", "image", "download", project_id, "--output", str(image)],
                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    timeout=90, check=True,
                )
                png = image.read_bytes()
                if not png.startswith(bytes.fromhex("89504e470d0a1a0a")):
                    raise ValueError()
        except (OSError, ValueError, subprocess.SubprocessError):
            self.send_error(502, "Could not recover one completed PNG through the Magic Hour CLI.")
            return
        self.send_response(200)
        self.send_header("Content-Type", "image/png")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(png)))
        self.end_headers()
        self.wfile.write(png)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("blockbench_build", type=Path)
    parser.add_argument("--port", type=int, default=0, help="Reuse the same loopback origin between runs.")
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("--port must be between 0 and 65535.")
    root = args.blockbench_build.resolve()
    if not (root / "index.html").is_file() or not (root / "dist/bundle.js").is_file():
        parser.error("Pass a Blockbench checkout after running npm run build-web.")
    code = secrets.token_urlsafe(24)
    handler = partial(BlockbenchHandler, directory=root, code=code.encode())
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"Open http://127.0.0.1:{server.server_port}/", flush=True)
        print(f"Local recovery code: {code}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
