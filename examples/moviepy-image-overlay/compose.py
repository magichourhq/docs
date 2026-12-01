"""Compose retained Magic Hour media; this script makes no network requests."""

import argparse
from pathlib import Path

from moviepy import CompositeVideoClip, ImageClip, VideoFileClip

parser = argparse.ArgumentParser()
parser.add_argument("video")
parser.add_argument("image")
parser.add_argument("output")
args = parser.parse_args()
if Path(args.output).exists():
    parser.error("Choose a new output path; existing files are preserved.")

with VideoFileClip(args.video, audio=False) as source, ImageClip(args.image) as image:
    clip = source.subclipped(0, min(2, source.duration)).resized((640, 360))
    overlay = (
        image.resized(height=96)
        .with_duration(clip.duration)
        .with_position(("right", "bottom"))
    )
    with CompositeVideoClip(
        [clip, overlay], size=(640, 360), bg_color=(0, 0, 0)
    ) as composition:
        composition.write_videofile(
            args.output, codec="libx264", fps=source.fps,
            audio=False, threads=1, logger=None,
        )
