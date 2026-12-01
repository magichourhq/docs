import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
import ray


@ray.remote(num_cpus=1)
class PreviewWorker:
    def save_preview(self, source, destination, size):
        with Image.open(source) as original:
            preview = original.convert("RGB").resize((size, size), Image.Resampling.LANCZOS)
        with Path(destination).open("xb") as output:
            preview.save(output, format="PNG")
        return {"path": str(destination), "width": size, "height": size, "pid": os.getpid()}


def make_previews(source, destination):
    destination.mkdir()
    sizes = (160, 320)
    with TemporaryDirectory(prefix="ray-media-") as session:
        ray.init(address="local", num_cpus=2, include_dashboard=False, object_store_memory=96 * 1024**2,
                 _node_ip_address="127.0.0.1", _temp_dir=session)
        try:
            workers = [PreviewWorker.remote() for _ in sizes]
            previews = ray.get([
                worker.save_preview.remote(source, destination / f"preview-{size}.png", size)
                for worker, size in zip(workers, sizes)
            ], timeout=45)
        finally:
            ray.shutdown()
    print(json.dumps({"ray_version": ray.__version__, "previews": previews}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prepare two product image sizes with Ray Core.")
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    make_previews(args.source.resolve(), args.destination.resolve())
