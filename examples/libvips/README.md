# Make WebP thumbnails from a Magic Hour image

Use a completed single-image PNG project. libvips fits WebP copies inside 320- and 512-pixel squares without enlarging the image.

Install Python 3 and [libvips with WebP support](https://www.libvips.org/install.html). From this folder, install pyvips in the Python environment you’ll use for the example.

```sh
python3 -m pip install pyvips==3.2.0
```

Save your [Magic Hour API key](https://magichour.ai/developer?tab=api-keys) in a private file you own with permissions `0600`. Set the completed project’s ID and the path to that file before running the scripts.

```sh
export MAGIC_HOUR_IMAGE_PROJECT_ID="YOUR_IMAGE_PROJECT_ID"
export MAGIC_HOUR_API_KEY_FILE="$HOME/.config/magic-hour/key"
python3 ../digdag/recover_magic_hour.py
python3 thumbnails.py output/magic-hour-image.png output
```

The thumbnails are saved as `output/product-320.webp` and `output/product-512.webp`. Move the previous `output` folder before running this on another image.
