# Open a Magic Hour image in p5.js

Retrieve a PNG from a completed Magic Hour image project, open it in a private p5.js canvas, and export the sketch as a PNG. Recovering a completed project uses no generation credits.

Start with a fresh checkout on Linux with Python 3. Choose a completed project in your Magic Hour account with one PNG download. Keep your Magic Hour API key in a separate file you own with permissions `0600`.

```bash
cd examples/p5js-image-recovery
curl --fail --location --output site/p5.min.js https://github.com/processing/p5.js/releases/download/v2.4.0/p5.min.js
umask 077
python3 -c 'import secrets; print(secrets.token_hex(16), end="")' > .review-password
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
PYTHONPATH="$PWD/../bentoml" python3 server.py .review-password
```

Open `http://127.0.0.1:PORT/` with the port from `port.txt`. Sign in as `review` using the password from `.review-password`. Click **Retrieve approved image**, then **Save PNG**. The export is `magic-hour-sketch.png`, and the original is at `output/magic-hour-image.png`.

Press Ctrl+C to stop the local server. Use a fresh checkout for another project so each review keeps its own files.
