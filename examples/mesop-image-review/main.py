from base64 import b64encode
from hmac import compare_digest
import os
from pathlib import Path
import subprocess
import sys
from threading import Lock

import mesop as me

OUTPUT = Path("output/magic-hour-image.png")
RECOVER = Path(__file__).resolve().parents[1] / "bentoml" / "recover_magic_hour.py"
PASSWORD = Path(os.environ["MESOP_REVIEW_PASSWORD_FILE"]).read_bytes().strip()
AUTHORIZATION = b"Basic " + b64encode(b"review:" + PASSWORD)
recovery_lock = Lock()


@me.stateclass
class Review:
    loaded: bool = False
    error: str = ""


def load_image(event: me.ClickEvent):
    view = me.state(Review)
    try:
        with recovery_lock:
            if not OUTPUT.is_file():
                subprocess.run([sys.executable, str(RECOVER)], check=True)
    except (OSError, subprocess.CalledProcessError):
        view.error = "Couldn't load the completed Magic Hour image."
        return
    view.loaded = True
    view.error = ""


@me.page(title="Magic Hour image review")
def review():
    view = me.state(Review)
    me.text("Magic Hour image review", type="headline-4")
    me.button("Load Magic Hour image", on_click=load_image, type="flat")
    if view.error:
        me.text(view.error)
    if view.loaded:
        me.image(
            src="/static/magic-hour-image.png",
            alt="Recovered Magic Hour image",
            style=me.Style(width="100%", max_width=640),
        )


mesop_app = me.create_wsgi_app()


def application(environ, start_response):
    authorization = environ.get("HTTP_AUTHORIZATION", "").encode("latin-1")
    if not compare_digest(authorization, AUTHORIZATION):
        start_response(
            "401 Unauthorized",
            [("WWW-Authenticate", 'Basic realm="Private image review"')],
        )
        return []
    return mesop_app(environ, start_response)
