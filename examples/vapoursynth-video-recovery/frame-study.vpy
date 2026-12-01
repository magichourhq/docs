from pathlib import Path

import vapoursynth as vs

source = Path(__file__).resolve().with_name("input.mp4")
clip = vs.core.bs.VideoSource(source=str(source), threads=2, cachemode=0, showprogress=False)
clip = vs.core.std.Crop(clip, left=16, right=16, top=16, bottom=16)
clip.set_output()
