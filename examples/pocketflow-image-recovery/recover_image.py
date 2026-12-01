import argparse
import os
from pathlib import Path
import subprocess
import sys

from pocketflow import Flow, Node


class RecoverMagicHourImage(Node):
    def prep(self, shared):
        return shared["project_id"]

    def exec(self, project_id):
        directory = Path("projects") / project_id
        image = directory / "output" / "magic-hour-image.png"
        if not image.is_file():
            directory.mkdir(mode=0o700, parents=True, exist_ok=True)
            helper = Path(__file__).resolve().parents[1] / "bentoml" / "recover_magic_hour.py"
            subprocess.run(
                [sys.executable, str(helper)],
                cwd=directory,
                env=dict(os.environ, MAGIC_HOUR_IMAGE_PROJECT_ID=project_id),
                check=True,
            )
        return image

    def post(self, shared, prep_res, image):
        shared["image"] = image


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Recover a completed Magic Hour image.")
    parser.add_argument("project_id")
    args = parser.parse_args()
    if not args.project_id.isascii() or not args.project_id.isalnum():
        parser.error("Enter an alphanumeric Magic Hour image project ID.")
    shared = {"project_id": args.project_id}
    Flow(start=RecoverMagicHourImage()).run(shared)
    print(shared["image"])
