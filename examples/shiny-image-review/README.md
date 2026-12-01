# Approve a completed Magic Hour image in Shiny

Recover a PNG from a completed Magic Hour image project. Use Shiny to preview it, approve it, and download the approved PNG. The preview fits within 448 × 448 pixels.

Use Linux and Python 3.12. Start with a fresh private checkout. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/shiny-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python ../bentoml/recover_magic_hour.py

.venv/bin/shiny run --host 127.0.0.1 app.py
```

Open the local URL Shiny prints. In **Saved Magic Hour PNG**, choose `output/magic-hour-image.png`. Check the preview, choose **Approve preview**, then choose **Download approved PNG**. Keep the original and approved PNG private.
