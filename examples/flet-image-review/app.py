import os
from pathlib import Path
import subprocess
import sys
from threading import Lock

import flet as ft

OUTPUT = Path("output/magic-hour-image.png")
RECOVER = Path(__file__).resolve().parents[1] / "bentoml" / "recover_magic_hour.py"
recovery_lock = Lock()


def main(page: ft.Page):
    page.title = "Magic Hour in Flet"
    status = ft.Text("Load a completed Magic Hour image.")
    preview = ft.Image(
        src=b"",
        width=320,
        height=320,
        fit=ft.BoxFit.CONTAIN,
        semantics_label="Magic Hour preview image",
        visible=False,
    )

    def load_image(_event):
        try:
            with recovery_lock:
                if not OUTPUT.is_file():
                    subprocess.run(
                        [sys.executable, str(RECOVER)],
                        check=True,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                preview.src = OUTPUT.read_bytes()
        except (OSError, subprocess.CalledProcessError):
            status.value = "Couldn't load the completed Magic Hour image."
            page.update()
            return

        preview.visible = True
        status.value = "Image ready. The original PNG is saved in output."
        page.update()

    page.add(ft.Button("Load Magic Hour image", on_click=load_image), status, preview)


ft.run(
    main,
    host="127.0.0.1",
    port=int(os.environ.get("FLET_SERVER_PORT", "8765")),
    view=None,
    no_cdn=True,
)
