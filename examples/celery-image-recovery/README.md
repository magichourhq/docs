# Recover a Magic Hour image with Celery

Use a local Celery worker to download a PNG from a completed Magic Hour image project. The worker saves the file and records its SHA-256 digest and byte count. Recovering a completed project uses no generation credits.

Start with a fresh checkout in a private directory on Linux with Python 3.11 or later. Choose a completed project in your Magic Hour account with one PNG download. Keep your API key in a separate file you own with permissions `0600`.

In the first terminal, install Celery and start the worker.

```bash
cd examples/celery-image-recovery
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export PYTHONPATH="$PWD/../bentoml"
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
.venv/bin/celery -A recovery_worker worker --pool=solo --concurrency=1
```

In a second terminal, from the same checkout, queue the recovery.

```bash
cd examples/celery-image-recovery
PYTHONPATH="$PWD/../bentoml" .venv/bin/python recovery_worker.py
```

When the task reports `SUCCESS`, open `output/magic-hour-image.png`. The task result stays in `results/` on the same machine. Press Ctrl+C in the first terminal to stop the worker. Use a new private checkout for another project so each task keeps its own output.
