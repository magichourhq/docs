# Review a completed Magic Hour image in Mesop

Use a private Mesop app to retrieve a completed Magic Hour image and reopen the original PNG.

Use Linux and Python 3.12. Start with a fresh private checkout for each project and choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/mesop-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -c 'import secrets; print(secrets.token_urlsafe(24))' > review-password

MESOP_REVIEW_PASSWORD_FILE=review-password \
  MESOP_STATIC_FOLDER=output \
  MESOP_STATIC_URL_PATH=/static \
  MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/gunicorn --workers 1 --threads 2 --bind 127.0.0.1:8080 main:application
```

Open `http://127.0.0.1:8080`, sign in as `review` with the password in `review-password`, and choose **Load Magic Hour image**. The original is saved to `output/magic-hour-image.png`. After restarting the app in the same checkout, use the same button to reopen it.
