# Review a completed Magic Hour image in Panel

Load a completed Magic Hour image directly in Panel. Preview it and download the preview PNG. The preview fits within 384 × 384 pixels.

Use Linux and Python 3.12. Start with a fresh private checkout. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/panel-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/panel serve app.py --address 127.0.0.1
```

Open the local URL Panel prints and choose **Load Magic Hour image**. When the preview appears, choose **Download preview PNG**. After restarting Panel in the same checkout, use the same button to reopen the saved image. Keep the app and saved images private.
