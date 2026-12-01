# Review a completed Magic Hour image in Taipy

Open a completed Magic Hour PNG in Taipy. The app retrieves it through the Magic Hour API and keeps a local copy under the original project ID. Reading an existing project uses no generation credits.

Use Python 3.12 and a private checkout of this repository. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a separate file you own with permissions `0600`.

```bash
cd examples/taipy-image-recovery
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python image_review.py
```

Open `http://127.0.0.1:8642` and click **Recover image**. When the PNG appears, click **Mark reviewed**. Restart with the same project ID to reopen the saved image. The review label lasts for the current browser session.

The app listens on local loopback. Keep the downloaded file in your private `~/.magic-hour-taipy` directory.
