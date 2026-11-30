import argparse
import hashlib
import json
from pathlib import Path

from burr.core import ApplicationBuilder, State, action
from burr.tracking import LocalTrackingClient
from PIL import Image


INPUT = Path("input/Magic-Hour-source.png")
OUTPUT = Path("output/Magic-Hour-Burr-preview.png")
APP_ID = "magic-hour-image-preview"


def checksum(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@action(reads=[], writes=["source_sha256", "source_size"])
def prepare_image(state: State) -> State:
    with Image.open(INPUT) as image:
        image.load()
        return state.update(source_sha256=checksum(INPUT), source_size=list(image.size))


@action(reads=["source_sha256"], writes=["preview_sha256", "preview_size"])
def render_preview(state: State) -> State:
    if checksum(INPUT) != state["source_sha256"]:
        raise ValueError("The input changed after the checkpoint was saved.")

    with Image.open(INPUT) as image:
        preview = image.convert("RGB")
        preview.thumbnail((480, 480), Image.Resampling.LANCZOS)
        with OUTPUT.open("xb") as file:
            preview.save(file, "PNG")

    with Image.open(OUTPUT) as reopened:
        reopened.load()
        return state.update(preview_sha256=checksum(OUTPUT), preview_size=list(reopened.size))


def main():
    parser = argparse.ArgumentParser(description="Create a Magic Hour image preview with Apache Burr.")
    parser.add_argument("phase", choices=("prepare", "resume"))
    args = parser.parse_args()

    tracker = LocalTrackingClient(project="magic-hour", storage_dir="tracking")
    builder = (
        ApplicationBuilder()
        .with_actions(prepare_image=prepare_image, render_preview=render_preview)
        .with_transitions(("prepare_image", "render_preview"))
        .with_identifiers(app_id=APP_ID)
        .with_tracker(tracker)
    )

    if args.phase == "prepare":
        app = builder.with_state().with_entrypoint("prepare_image").build()
        expected = "prepare_image"
        fields = ("source_sha256", "source_size")
    else:
        checkpoint = tracker.load(partition_key=None, app_id=APP_ID)
        if not checkpoint or checkpoint["position"] != "prepare_image" or checkpoint["status"] != "completed":
            raise ValueError("A completed image preparation checkpoint is required.")

        app = builder.initialize_from(
            tracker,
            resume_at_next_action=True,
            default_state={},
            default_entrypoint="prepare_image",
        ).build()
        expected = "render_preview"
        fields = ("source_sha256", "preview_sha256", "preview_size")

    step, _, state = app.run(halt_after=[expected])
    if step.name != expected:
        raise RuntimeError(f"Expected Burr to complete {expected}.")

    print(json.dumps({"step": step.name, **{name: state[name] for name in fields}}))


if __name__ == "__main__":
    main()
