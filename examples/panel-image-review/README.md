# Review a completed Magic Hour image in Panel

Recover a PNG from a completed Magic Hour image project. Use Panel to preview it and download the preview PNG. The preview fits within 384 × 384 pixels.

Use Linux and Python 3.12. Start with a fresh private checkout. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/panel-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python ../bentoml/recover_magic_hour.py

.venv/bin/panel serve app.py --address 127.0.0.1
```

Open the local URL Panel prints. Choose `output/magic-hour-image.png` in the file picker. Wait for the preview, then choose **Download preview PNG**. Keep the original and preview PNG private.
