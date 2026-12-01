# Crop a Magic Hour video in VapourSynth

Retrieve a completed video with the Magic Hour CLI and crop each frame with an editable VapourSynth script.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases/tag/v0.0.16) and [VapourSynth R82](https://github.com/vapoursynth/vapoursynth/releases). Load [BestSource 23](https://github.com/vapoursynth/bestsource/releases) as the `bs` plugin, and install FFmpeg with H.264 encoding. Sign in with `mh login`.

From a new folder with `frame-study.vpy`, run this in Bash:

```sh
set -o pipefail
mh video download COMPLETED_VIDEO_PROJECT_ID --output input.mp4 &&
vspipe --container y4m frame-study.vpy - |
  ffmpeg -hide_banner -f yuv4mpegpipe -i - -c:v libx264 -pix_fmt yuv420p Magic-Hour-crop.mp4
```

Use the ID of your completed project with one MP4. The script removes 16 pixels from each edge and saves a video-only MP4. Keep `input.mp4` beside `frame-study.vpy` to adjust the crop or open the same source again.
