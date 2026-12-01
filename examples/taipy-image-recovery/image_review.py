import os
from pathlib import Path
import subprocess
import sys

from flask import Flask, send_file
from taipy.gui import Gui
import taipy.gui.builder as tgb


project_id = os.environ["MAGIC_HOUR_IMAGE_PROJECT_ID"]
if not project_id.isascii() or not project_id.isalnum():
    raise SystemExit("Use a Magic Hour image project ID.")

project_dir = Path.home() / ".magic-hour-taipy" / project_id
image_path = project_dir / "output" / "magic-hour-image.png"
downloader = Path(__file__).resolve().parents[1] / "bentoml" / "recover_magic_hour.py"
image_url = "/recovered-image.png" if image_path.is_file() else ""
review_status = "Ready for review." if image_url else "Recover the completed image."
app = Flask(__name__)


@app.get("/recovered-image.png")
def recovered_image():
    return send_file(image_path, mimetype="image/png", max_age=0)


def recover(state):
    if not image_path.is_file():
        project_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        result = subprocess.run(
            [sys.executable, str(downloader)], cwd=project_dir, check=False
        )
        if result.returncode:
            state.review_status = "Recovery stopped. Check the terminal."
            return
    state.image_url = "/recovered-image.png"
    state.review_status = "Image recovered. Ready for review."


def mark_reviewed(state):
    state.review_status = (
        "Reviewed" if state.image_url else "Recover the image before marking it reviewed."
    )


with tgb.Page() as page:
    tgb.text("# Magic Hour image review", mode="md")
    tgb.button("Recover image", on_action=recover)
    tgb.image("{image_url}")
    tgb.text("{review_status}")
    tgb.button("Mark reviewed", on_action=mark_reviewed)


if __name__ == "__main__":
    Gui(page=page, flask=app).run(
        host="127.0.0.1",
        port=8642,
        title="Magic Hour image review",
        run_browser=False,
        use_reloader=False,
        debug=False,
        server_config={"socketio": {"manage_session": False}},
    )
