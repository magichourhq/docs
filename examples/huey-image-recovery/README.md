# Recover a Magic Hour image with Huey

Use a local Huey worker and SQLite queue to retrieve a PNG from a completed Magic Hour image project. The job ID lets you read the same result after the worker exits. Recovering a completed project uses no generation credits.

Use a fresh checkout in a private directory on Linux with Python 3.11 or later. Choose a completed project in your Magic Hour account with one PNG download. Keep the API key in a file you own with permissions `0600`.

In the first terminal, install Huey and start the worker.

```bash
cd examples/huey-image-recovery
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export PYTHONPATH="$PWD/../bentoml"
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
.venv/bin/huey_consumer recovery_queue.huey -w 1 -k thread
```

In a second terminal from the same checkout, submit once. The command prints the job ID.

```bash
cd examples/huey-image-recovery
export PYTHONPATH="$PWD/../bentoml"
.venv/bin/python recovery_cli.py submit
.venv/bin/python recovery_cli.py result YOUR_JOB_ID
```

Open `output/magic-hour-image.png`. You can stop the worker with Ctrl+C, then run the same `result` command to read the saved digest and path from `recovery.sqlite3`. Use a fresh checkout for another project.
