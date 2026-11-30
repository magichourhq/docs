import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    retrieve = mo.ui.run_button(label="Retrieve approved image")
    mo.vstack([mo.md("## Magic Hour image review"), retrieve])
    return mo, retrieve


@app.cell
def _(mo, retrieve):
    from io import BytesIO
    from pathlib import Path
    from recover_magic_hour import recover

    mo.stop(not retrieve.value)
    original = Path("output/magic-hour-image.png")
    if not original.exists():
        with Path(".retrieval-attempt").open("x"):
            pass
        recover()
    image_bytes = original.read_bytes()
    mo.vstack(
        [
            mo.image(BytesIO(image_bytes), alt="Magic Hour project image", width=480),
            mo.download(
                data=image_bytes,
                filename="magic-hour-project.png",
                mimetype="image/png",
                label="Download original PNG",
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
