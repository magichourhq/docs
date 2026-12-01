from io import BytesIO

import panel as pn
from PIL import Image, ImageOps, UnidentifiedImageError

pn.config.inline = True
pn.extension()

source = pn.widgets.FileInput(accept=".png")
preview = pn.pane.PNG(None, width=384, alt_text="Magic Hour image preview")
status = pn.pane.Str("Choose a saved Magic Hour PNG.")
download = pn.widgets.FileDownload(
    label="Download preview PNG",
    filename="magic-hour-panel-preview.png",
    callback=lambda: BytesIO(preview.object),
    disabled=True,
)


def update_preview(event):
    preview.object = None
    download.disabled = True
    if not event.new:
        status.object = "Choose a saved Magic Hour PNG."
        return
    try:
        with Image.open(BytesIO(event.new), formats=("PNG",)) as original:
            image = ImageOps.exif_transpose(original).convert("RGBA")
            image.thumbnail((384, 384), Image.Resampling.LANCZOS)
            with BytesIO() as buffer:
                image.save(buffer, format="PNG")
                preview.object = buffer.getvalue()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        status.object = "Choose a readable PNG."
        return
    status.object = f"Preview ready: {image.width} × {image.height}"
    download.disabled = False


source.param.watch(update_preview, "value")
pn.Column(
    "## Review a saved Magic Hour image",
    source,
    status,
    preview,
    download,
).servable(title="Magic Hour image review")
