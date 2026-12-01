# Review a completed Magic Hour image in Chainlit

Send a message in your private Chainlit app to recover a completed Magic Hour image and show it in the chat.

Use Linux and Python 3.12. Start with a fresh private checkout for each project. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/chainlit-image-review
umask 077
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  PYTHONPATH="$PWD/../bentoml" \
  .venv/bin/chainlit run app.py --host 127.0.0.1 --headless
```

Open the local URL Chainlit prints. Send **Show the completed Magic Hour image**. The image appears in the chat. Send the same message after restarting to reopen the saved image in that checkout. Keep the local app and saved image private.
