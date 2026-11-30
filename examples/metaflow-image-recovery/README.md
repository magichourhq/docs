# Package a Magic Hour image with Metaflow

Retrieve one PNG from a completed Magic Hour image project and package it with its project ID and SHA-256 in a ZIP. This runs in Metaflow’s local datastore and uses no generation credits.

Use a fresh checkout with Python 3.12. Select a completed Magic Hour image project with one PNG download. Keep your API key in a separate file you own with permissions `0600`.

```bash
cd examples/metaflow-image-recovery
umask 077
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
PYTHONPATH="$PWD/../bentoml" python workflow.py --metadata local --datastore local run
```

Open `magic-hour-asset.zip` to get the original PNG and `manifest.json`. The local Metaflow run also stores the ZIP name and checksum. Keep the ZIP and local datastore private when the source project is private. Use a fresh example directory for another project.
