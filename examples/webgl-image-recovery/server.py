from base64 import b64encode
from hmac import compare_digest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from sys import argv

from recover_magic_hour import recover


token = Path(argv[1]).read_text(encoding="ascii")
authorization = "Basic " + b64encode(("review:" + token).encode("ascii")).decode("ascii")
assets = {
    "/": ("site/index.html", "text/html; charset=utf-8"),
    "/scene.js": ("site/scene.js", "text/javascript; charset=utf-8"),
    "/scene.css": ("site/scene.css", "text/css; charset=utf-8"),
    "/vendor/phaser.min.js": ("site/vendor/phaser.min.js", "text/javascript; charset=utf-8"),
    "/vendor/pixi.min.js": ("site/vendor/pixi.min.js", "text/javascript; charset=utf-8"),
    "/canvas.js": ("site/canvas.js", "text/javascript; charset=utf-8"),
    "/canvas.css": ("site/canvas.css", "text/css; charset=utf-8"),
    "/vendor/konva.min.js": ("site/vendor/konva.min.js", "text/javascript; charset=utf-8"),
    "/source.png": ("output/magic-hour-image.png", "image/png"),
}


class ReviewHandler(BaseHTTPRequestHandler):
    def send(self, status, body=b"", mime="text/plain"):
        self.send_response(status)
        if status == 401:
            self.send_header("WWW-Authenticate", 'Basic realm="Magic Hour image review"')
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def accepted(self):
        if compare_digest(self.headers.get("Authorization", "").encode(), authorization.encode()):
            return True
        self.send(401)
        return False

    def do_GET(self):
        if not self.accepted():
            return
        if self.path not in assets:
            self.send(404)
            return
        filename, mime = assets[self.path]
        try:
            data = Path(filename).read_bytes()
        except FileNotFoundError:
            self.send(404)
            return
        self.send(200, data, mime)

    def do_POST(self):
        if not self.accepted():
            return
        if self.path != "/retrieve" or self.headers.get("Origin") != f"http://127.0.0.1:{self.server.server_port}":
            self.send(403)
            return
        try:
            with Path(".retrieval-attempt").open("x"):
                pass
        except FileExistsError:
            self.send(409)
            return
        try:
            recover()
        except (KeyError, OSError, ValueError):
            self.send(502)
            return
        self.send(204)

    def log_message(self, *args):
        pass


with ThreadingHTTPServer(("127.0.0.1", 0), ReviewHandler) as server:
    Path("port.txt").write_text(str(server.server_port), encoding="ascii")
    server.serve_forever()
