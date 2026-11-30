# Recover a Magic Hour image with Apache Burr

Recover a single PNG from a completed Magic Hour project. The workflow saves a Burr checkpoint, then resumes from it in a second process and renders a preview up to 480 pixels on either side.

Use a fresh checkout on Linux with Python 3.12 and the `timeout` command. Choose a completed project in your Magic Hour account with one PNG download. Keep your API key in a separate file you own with permissions `0600`.

```bash
cd examples/apache-burr-image-recovery
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
./review-image.sh YOUR_COMPLETED_PROJECT_ID /absolute/path/to/your/key-file
```

Open `output/Magic-Hour-Burr-preview.png`. The original download remains at `output/magic-hour-image.png`, and the Burr checkpoint remains in `tracking/`. The script reuses the download code in `examples/bentoml`.

If a run stops partway through, inspect the output and checkpoint before retrying. The script records an attempt so a second run in the same directory cannot replace the first result.
