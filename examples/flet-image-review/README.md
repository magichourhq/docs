# Review a completed Magic Hour image in Flet

Load a completed Magic Hour image from a button in a private Flet app. The app shows the preview and saves the original PNG in `output/magic-hour-image.png`.

Use Linux and Python 3.12. Start with a fresh private checkout for each project. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/flet-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

FLET_FORCE_WEB_SERVER=1 \
  MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python app.py
```

Open `http://127.0.0.1:8765` and choose **Load Magic Hour image**. Open the original PNG from the `output` folder when you need the full-size file. After restarting the app in the same checkout, use the same button to reopen the saved image. Keep the app and saved image private.
