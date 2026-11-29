"""Generate responsive WebP product thumbnails from a PNG."""
import argparse
from pathlib import Path

import pyvips

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source")
parser.add_argument("output_dir", type=Path)
args = parser.parse_args()
args.output_dir.mkdir(exist_ok=True)
for size in (320, 512):
    thumbnail = pyvips.Image.thumbnail(
        args.source, size, height=size, size="down"
    )
    target = args.output_dir / f"product-{size}.webp"
    with target.open("xb") as file:
        file.write(thumbnail.webpsave_buffer(Q=90, keep=pyvips.ForeignKeep.NONE))
