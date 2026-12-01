# Overlay a Magic Hour image on a video with MoviePy

Recover one PNG from a completed Magic Hour image project. Use MoviePy to place it in the bottom-right corner of the first two seconds of a video. The result is a silent 640 × 360 H.264 MP4.

Use Python 3.12 and FFmpeg on Linux. Start in a private checkout and choose a completed project with one PNG. Keep your existing Magic Hour API key in a separate file you own with permissions `0600`.

```bash
cd examples/moviepy-image-overlay
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python ../bentoml/recover_magic_hour.py &&
  FFMPEG_BINARY="$(command -v ffmpeg)" .venv/bin/python compose.py \
    /absolute/path/to/your/video.mp4 output/magic-hour-image.png output/moviepy-overlay.mp4
```

Play `output/moviepy-overlay.mp4` in your video player. Choose a new output filename for another composition.
