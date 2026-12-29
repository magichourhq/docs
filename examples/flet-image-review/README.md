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

## Linux desktop

Use a graphical Ubuntu 24.04 ARM64 session with GTK 3, libsecret, EGL, and OpenGL ES. On a minimal Ubuntu installation, make sure the `libgtk-3-0t64`, `libsecret-1-0`, `libegl1`, and `libgles2` packages are installed. For Mesa software rendering, also install `libegl-mesa0` and `libgl1-mesa-dri`.

Add the official desktop packages to the same Python environment.

```bash
.venv/bin/pip install flet-cli==1.1.2 flet-desktop==1.1.2
```

Use the image-only desktop client. The options after `--` go to the Python app. Pass the path to your key file here and keep the key itself in that file.

```bash
umask 077
FLET_DESKTOP_FLAVOR=light FLET_SERVER_PORT=0 .venv/bin/flet run --no-impeller app.py -- \
  --project-id YOUR_COMPLETED_PROJECT_ID \
  --key-file /absolute/path/to/your/key-file
```

Choose **Load Magic Hour image** in the desktop window. To reopen an image already saved in this checkout, omit the project and key options and run the same command through `app.py`.
