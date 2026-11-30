from hashlib import sha256
import json
from pathlib import Path

from dask import compute, delayed
from PIL import Image, ImageOps

from recover_magic_hour import recover


@delayed(pure=False)
def recover_source():
    recover()
    return Path("output/magic-hour-image.png")


@delayed
def open_asset(path):
    with Image.open(path, formats=("PNG",)) as image:
        return ImageOps.exif_transpose(image).convert("RGB")


@delayed
def export(image, path, size, encoding, quality, crop):
    preview = ImageOps.fit(image, size, Image.Resampling.LANCZOS) if crop else ImageOps.contain(
        image, size, Image.Resampling.LANCZOS
    )
    preview.save(path, format=encoding, quality=quality)
    with Image.open(path) as saved:
        saved.load()
        return {
            "name": path.name,
            "format": saved.format,
            "width": saved.width,
            "height": saved.height,
            "bytes": path.stat().st_size,
            "sha256": sha256(path.read_bytes()).hexdigest(),
        }


def main():
    output = Path("output")
    square_path = output / "magic-hour-square.avif"
    preview_path = output / "magic-hour-preview.jpg"
    manifest_path = output / "preview-manifest.json"
    if any(path.exists() for path in (square_path, preview_path, manifest_path)):
        raise FileExistsError("This output folder already has previews")

    image = open_asset(recover_source())
    square = export(image, square_path, (480, 480), "AVIF", 82, True)
    preview = export(image, preview_path, (384, 384), "JPEG", 88, False)
    files = compute(square, preview, scheduler="threads", num_workers=2)
    with manifest_path.open("x") as manifest:
        json.dump(files, manifest, indent=2)
        manifest.write("\n")
    print(json.dumps(files))


if __name__ == "__main__":
    main()
