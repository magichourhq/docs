from io import BytesIO
from tempfile import NamedTemporaryFile

from PIL import Image, ImageOps, UnidentifiedImageError
from shiny import App, reactive, render, req, ui

app_ui = ui.page_fluid(
    ui.h2("Approve a saved Magic Hour image"),
    ui.input_file("source", "Saved Magic Hour PNG", accept=[".png"]),
    ui.output_text("review_state"),
    ui.output_image("preview", height="448px"),
    ui.input_action_button("approve", "Approve preview"),
    ui.download_button("download_approved", "Download approved PNG"),
)


def server(input, output, session):
    approved = reactive.value(None)

    @reactive.calc
    def preview_png():
        uploads = input.source()
        req(uploads)
        try:
            with Image.open(uploads[0]["datapath"], formats=("PNG",)) as original:
                image = ImageOps.exif_transpose(original).convert("RGBA")
                image.thumbnail((448, 448), Image.Resampling.LANCZOS)
                with BytesIO() as buffer:
                    image.save(buffer, format="PNG")
                    return buffer.getvalue()
        except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
            return None

    @render.image(delete_file=True)
    def preview():
        png = preview_png()
        req(png)
        with NamedTemporaryFile(suffix=".png", delete=False) as file:
            file.write(png)
        return {"src": file.name, "alt": "Magic Hour image preview"}

    @reactive.effect
    @reactive.event(input.approve)
    def approve_current():
        approved.set(preview_png())

    @render.text
    def review_state():
        if not input.source():
            return "Choose a saved Magic Hour PNG."
        png = preview_png()
        if png is None:
            return "Choose a readable PNG."
        return "Preview approved." if approved.get() == png else "Preview ready for review."

    @render.download(filename="magic-hour-shiny-approved.png", media_type="image/png")
    def download_approved():
        png = preview_png()
        req(png and approved.get() == png)
        yield png


app = App(app_ui, server)
