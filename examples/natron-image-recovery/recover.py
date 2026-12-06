"""Recover a completed Magic Hour image into an editable Natron composite."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_id", help="ID of a completed Magic Hour PNG project")
    parser.add_argument("output_directory", type=Path, help="A new private directory")
    parser.add_argument("--renderer", default="NatronRenderer", help="Path to NatronRenderer")
    args = parser.parse_args()
    cli = shutil.which("mh")
    renderer = shutil.which(args.renderer)
    if not cli or not renderer:
        parser.error("Install the Magic Hour CLI and NatronRenderer before running this command.")

    output = args.output_directory.expanduser().resolve()
    image = output / "magic-hour-source.png"
    project = output / "magic-hour-composite.py"
    rendered = output / "composite.png"
    try:
        output.mkdir(mode=0o700)
        subprocess.run(
            [cli, "image", "download", args.project_id, "--output", str(image)],
            check=True,
        )
        with image.open("rb") as media:
            if media.read(8) != b"\x89PNG\r\n\x1a\n":
                raise ValueError("This workflow requires a completed PNG.")

        template = Path(__file__).with_name("natron-project.py")
        shutil.copyfile(template, project)
        renderer_env = os.environ.copy()
        renderer_env.pop("MAGIC_HOUR_API_KEY", None)
        subprocess.run(
            [renderer, "--no-settings", str(project), "1"],
            env=renderer_env,
            check=True,
        )
        if not rendered.is_file() or rendered.stat().st_size == 0:
            raise RuntimeError("Natron did not produce composite.png.")
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Recovery stopped: {error}\n")
    print(project)
    print(rendered)


if __name__ == "__main__":
    main()
