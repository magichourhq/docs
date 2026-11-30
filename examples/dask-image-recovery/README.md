# Create previews from a Magic Hour image with Dask

Retrieve one PNG from a completed Magic Hour image project. Dask opens the image once and creates a cropped 480 × 480 AVIF and a JPEG preview that fits within 384 × 384. Recovering a completed project uses no generation credits.

Use a fresh checkout with Python 3.12. Select a completed Magic Hour image project with one PNG download. Keep your API key in a separate file you own with permissions `0600`.

```bash
cd examples/dask-image-recovery
umask 077
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
PYTHONPATH="$PWD/../bentoml" python recover_previews.py
```

Open `output/magic-hour-square.avif` and `output/magic-hour-preview.jpg`. The original PNG and a manifest with each preview’s dimensions and SHA-256 are in `output/`. Use a fresh example directory for another project.
