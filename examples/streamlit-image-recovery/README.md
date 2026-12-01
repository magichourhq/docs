# Preview a completed Magic Hour image in Streamlit

Recover a PNG from a completed Magic Hour image project. Streamlit shows the image and lets you download the original PNG.

Use Linux and Python 3.12. Start from a fresh private checkout. Choose a completed project with one PNG and keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/streamlit-image-recovery
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python ../bentoml/recover_magic_hour.py &&
  ln output/magic-hour-image.png saved-magic-hour.png

.venv/bin/streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false
```

Open the local URL that Streamlit prints and choose **Download original PNG**. Restart the app in the same directory to open the saved image again. Keep the downloaded image private.
