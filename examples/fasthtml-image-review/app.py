from base64 import b64encode
from hmac import compare_digest
import os
from pathlib import Path
from secrets import token_hex
import subprocess
import sys
from threading import Lock

from fasthtml.common import Beforeware, Button, FastHTML, Form, H1, Img, Main, Title
from starlette.responses import FileResponse, RedirectResponse, Response
from uvicorn import run

OUTPUT = Path("output/magic-hour-image.png")
RECOVER = Path(__file__).resolve().parents[1] / "bentoml" / "recover_magic_hour.py"
PASSWORD = Path(os.environ["FASTHTML_REVIEW_PASSWORD_FILE"]).read_bytes().strip()
AUTHORIZATION = "Basic " + b64encode(b"review:" + PASSWORD).decode("ascii")
recovery_lock = Lock()


def require_review_access(req):
    if not compare_digest(req.headers.get("authorization", ""), AUTHORIZATION):
        return Response(status_code=401, headers={"WWW-Authenticate": 'Basic realm="Private image review"'})


app = FastHTML(
    before=Beforeware(require_review_access),
    default_hdrs=False,
    secret_key=token_hex(32),
    sess_cls=None,
)


@app.get("/")
def home():
    return Title("Magic Hour image review"), Main(
        H1("Magic Hour image review"),
        Form(Button("Load Magic Hour image", type="submit"), method="post", action="/recover"),
    )


@app.post("/recover")
def recover(req):
    if req.headers.get("origin") != str(req.base_url).rstrip("/"):
        return Response(status_code=403)
    try:
        with recovery_lock:
            if not OUTPUT.is_file():
                subprocess.run([sys.executable, str(RECOVER)], check=True)
    except (OSError, subprocess.CalledProcessError):
        return Response("Couldn't load the completed Magic Hour image.", status_code=502)
    return RedirectResponse("/image", status_code=303)


@app.get("/image")
def preview():
    if not OUTPUT.is_file():
        return Response(status_code=404)
    return Title("Recovered Magic Hour image"), Main(
        H1("Recovered Magic Hour image"),
        Img(src="/image.png", alt="Recovered Magic Hour image", width=320, height=320),
    )


@app.get("/image.png")
def original():
    if not OUTPUT.is_file():
        return Response(status_code=404)
    return FileResponse(OUTPUT, media_type="image/png", headers={"Cache-Control": "no-store"})


if __name__ == "__main__":
    run(app, host="127.0.0.1", port=int(os.environ.get("FASTHTML_REVIEW_PORT", "8765")))
