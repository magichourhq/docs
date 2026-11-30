# Open Magic Hour images in Phaser, PixiJS, and Konva

Retrieve a PNG from a completed Magic Hour image project. Use it as a Phaser background, an animated PixiJS sprite, or an editable Konva canvas, then export your result as a PNG. Retrieving a completed project uses no generation credits.

Start from a fresh checkout on Linux with Python 3 and a browser. Enable WebGL for PixiJS. Choose a completed image project from your Magic Hour account with a PNG download. Keep your API key in a separate file you own with permissions `0600`.

## Install the stock client

Run one of these blocks from the repository root. Then keep working from that example directory.

Phaser 3.90.0

```bash
cd examples/webgl-image-recovery/phaser
mkdir -p site/vendor
curl --fail --location --output phaser.tgz https://registry.npmjs.org/phaser/-/phaser-3.90.0.tgz
tar -xzOf phaser.tgz package/dist/phaser.min.js > site/vendor/phaser.min.js
```

PixiJS 8.23.0

```bash
cd examples/webgl-image-recovery/pixijs
mkdir -p site/vendor
curl --fail --location --output pixijs.tgz https://registry.npmjs.org/pixi.js/-/pixi.js-8.23.0.tgz
tar -xzOf pixijs.tgz package/dist/pixi.min.js > site/vendor/pixi.min.js
```

Konva 10.9.1

```bash
cd examples/webgl-image-recovery/konva
mkdir -p site/vendor
curl --fail --location --output konva.tgz https://registry.npmjs.org/konva/-/konva-10.9.1.tgz
tar -xzOf konva.tgz package/konva.min.js > site/vendor/konva.min.js
```

## Retrieve and export the image

```bash
umask 077
review_password="$(mktemp)"
python3 -c 'import secrets; print(secrets.token_hex(16), end="")' > "$review_password"
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
PYTHONPATH="$PWD/../../bentoml" python3 ../server.py "$review_password"
```

Open `http://127.0.0.1:PORT/` using the port from `port.txt`. Sign in as `review` using the password stored in the file at `$review_password`. Click **Retrieve approved image**. The downloaded original is stored at `output/magic-hour-image.png` in the example directory.

- In Phaser, choose **Fit** or **Fill**, then click **Save PNG**.
- In PixiJS, click **Play** to preview the animation. Pause and use the **Frame** slider to choose a frame, then click **Export PNG**.
- In Konva, drag the image into position and click **Save project** or **Export PNG**. Use **Open project** to restore the saved canvas. The saved JSON includes the original image.

Press Ctrl+C to stop the server. Use a fresh checkout for another project so each review keeps its own files.
