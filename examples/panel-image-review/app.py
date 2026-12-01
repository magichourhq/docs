from io import BytesIO
from pathlib import Path
import subprocess
import sys

import panel as pn
from PIL import Image, ImageOps, UnidentifiedImageError

pn.config.inline = True
pn.extension()

SOURCE = Path("output/magic-hour-image.png")
RECOVER = Path(__file__).resolve().parents[1] / "bentoml" / "recover_magic_hour.py"

load_image = pn.widgets.Button(name="Load Magic Hour image", button_type="primary")
preview = pn.pane.PNG(None, width=384, alt_text="Magic Hour image preview")
status = pn.pane.Str("Load the completed Magic Hour image.")
download = pn.widgets.FileDownload(
    label="Download preview PNG",
    filename="magic-hour-panel-preview.png",
    callback=lambda: BytesIO(preview.object),
    disabled=True,
)


def update_preview(_event):
    preview.object = None
    download.disabled = True
    status.object = "Loading the completed Magic Hour image."
    try:
        if not SOURCE.exists():
            subprocess.run(
                [sys.executable, str(RECOVER)],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        with Image.open(SOURCE, formats=("PNG",)) as original:
            image = ImageOps.exif_transpose(original).convert("RGBA")
            image.thumbnail((384, 384), Image.Resampling.LANCZOS)
            with BytesIO() as buffer:
                image.save(buffer, format="PNG")
                preview.object = buffer.getvalue()
    except (subprocess.CalledProcessError, UnidentifiedImageError, OSError, Image.DecompressionBombError):
        status.object = "Couldn't load the completed Magic Hour PNG. Check the project and your API key."
        return
    status.object = f"Preview ready: {image.width} × {image.height}"
    download.disabled = False


load_image.on_click(update_preview)
pn.Column(
    "## Review a completed Magic Hour image",
    load_image,
    status,
    preview,
    download,
).servable(title="Magic Hour image review")
