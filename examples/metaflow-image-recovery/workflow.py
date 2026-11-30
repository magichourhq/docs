from hashlib import sha256
import json
import os
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from metaflow import FlowSpec, step

from recover_magic_hour import recover


class AuthenticatedMagicHourAsset(FlowSpec):
    @step
    def start(self):
        try:
            recover()
        except Exception:
            raise RuntimeError("Could not recover the Magic Hour image") from None

        self.project_id = os.environ["MAGIC_HOUR_IMAGE_PROJECT_ID"]
        self.image = Path("output/magic-hour-image.png").read_bytes()
        self.source_digest = sha256(self.image).hexdigest()
        self.next(self.package)

    @step
    def package(self):
        self.manifest = {
            "project_id": self.project_id,
            "file": "magic-hour.png",
            "sha256": self.source_digest,
            "bytes": len(self.image),
        }
        output = Path("magic-hour-asset.zip")
        with ZipFile(output, "x", compression=ZIP_DEFLATED) as bundle:
            bundle.writestr(self.manifest["file"], self.image)
            bundle.writestr("manifest.json", json.dumps(self.manifest, indent=2) + "\n")
        self.bundle_name = output.name
        self.bundle_sha256 = sha256(output.read_bytes()).hexdigest()
        self.next(self.end)

    @step
    def end(self):
        print(f"Media bundle saved: {self.bundle_name}")


if __name__ == "__main__":
    AuthenticatedMagicHourAsset()
