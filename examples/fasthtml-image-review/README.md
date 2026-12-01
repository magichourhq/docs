# Review a completed Magic Hour image in FastHTML

Use a private FastHTML page to retrieve one completed Magic Hour image, show the preview, and save the original PNG.

Use Linux and Python 3.12. Start with a fresh private checkout for each project and choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/fasthtml-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -c 'import secrets; print(secrets.token_urlsafe(24))' > review-password

FASTHTML_REVIEW_PASSWORD_FILE=review-password \
  MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python app.py
```

Open `http://127.0.0.1:8765`. Sign in as `review` with the password in `review-password`, then choose **Load Magic Hour image**. Find the original in `output/magic-hour-image.png`.

After restarting in the same checkout, sign in and use the same button to reopen the saved PNG. Keep the page on loopback and keep the checkout, password file, and output private.
