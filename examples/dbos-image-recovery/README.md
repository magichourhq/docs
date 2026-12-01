# Recover a completed Magic Hour image with DBOS

Use DBOS to recover a PNG from a completed Magic Hour image project. DBOS saves the project ID, file path, and checksum in SQLite. You can reopen the same workflow result after restarting the process.

Use Linux and Python 3.12. Start from a fresh private checkout. Choose a completed project with one PNG, and keep your existing Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/dbos-image-recovery
umask 077
python3.12 -m venv .venv
.venv/bin/pip install dbos==3.6.0

export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  PYTHONPATH=../bentoml .venv/bin/python recover_workflow.py
```

Open `output/magic-hour-image.png`. To reopen the saved result, use the same project ID and SQLite database without the key file.

```bash
env -u MAGIC_HOUR_API_KEY_FILE PYTHONPATH=../bentoml \
  .venv/bin/python recover_workflow.py
```

Keep the image and database private. Use a fresh example directory for a different project. If the first read stops before finishing, check the workflow state and saved image before starting another run.
