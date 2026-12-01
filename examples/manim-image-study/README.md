# Animate a completed Magic Hour image with Manim

Recover a PNG from a completed Magic Hour image project. The Manim scene places the image beside an editable caption and animates them into a short 640 × 360 MP4.

Use Linux, Python 3, and Manim Community 0.22.1. Start from a fresh private checkout. Choose a completed project with one PNG, and keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/manim-image-study
umask 077
MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  python3 ../bentoml/recover_magic_hour.py

mkdir -p input
ln output/magic-hour-image.png input/Magic-Hour-source.png
manim render -r 640,360 --fps 30 -o magic-hour-manim-study scene.py ProductImageStudy
```

Open the MP4 path printed by Manim. Edit the caption in `scene.py` to match your image. Use a fresh example directory for another project.
