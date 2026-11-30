# Review a Magic Hour image in marimo

Open a completed Magic Hour image project in a local marimo notebook. The notebook retrieves the original PNG using the Magic Hour API and shows it with a download button. This reads an existing project and uses no generation credits.

Use Python 3.11 or later and a separate private checkout for each project. Choose a completed image project with one PNG and store your Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/marimo-image-recovery
umask 077
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
PYTHONPATH="$PWD/../bentoml" \
  MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  marimo run magic-hour-review.py --host 127.0.0.1 --headless --token
```

Open the local address printed by marimo and sign in using its local token. Select **Retrieve approved image**, then **Download original PNG**. The notebook keeps `output/magic-hour-image.png` in the checkout. Reopen the same notebook in that checkout and select **Retrieve approved image** to view the saved file again without another API request.

The API key stays on the host running the notebook. Keep the notebook session and downloaded image private.
