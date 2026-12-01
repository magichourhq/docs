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
