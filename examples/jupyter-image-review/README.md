# Review a completed Magic Hour image in JupyterLab

Run the notebook, load a completed Magic Hour image, and choose a size. The **Save PNG preview** button writes a PNG you can reopen from JupyterLab.

Use Linux and Python 3.12. Start with a fresh private checkout for each project. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/jupyter-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  PYTHONPATH="$PWD/../bentoml" \
  .venv/bin/jupyter lab --ip=127.0.0.1 --no-browser
```

Open the local URL JupyterLab prints, then open `image-review.ipynb` and run the cell. Choose **Load Magic Hour image**, set the maximum side, and choose **Save PNG preview**. Open the saved PNG from the `exports` folder in JupyterLab. That checkout retains the original image for reopening.

## Run as a Voilà dashboard

Use the same private checkout and Python environment. Voilà opens the notebook as a dashboard with the image controls ready to use.

```bash
.venv/bin/pip install voila==0.5.13

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  PYTHONPATH="$PWD/../bentoml" \
  .venv/bin/voila image-review.ipynb --Voila.ip=127.0.0.1 --Voila.auto_token=True --no-browser
```

Open the local URL printed by Voilà. Keep its sign-in token private. Choose **Load Magic Hour image**, select a size, and choose **Save PNG preview**. Find the exported PNG in `exports`. After restarting Voilà in the same checkout, use **Load Magic Hour image** to reopen the original.
