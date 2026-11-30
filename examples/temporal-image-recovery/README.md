# Recover a Magic Hour image with Temporal

Use Temporal to fetch one completed PNG from your Magic Hour account and save it to `output/magic-hour-image.png`. The workflow records the project ID, file size, and checksum so you can reopen the same run after restarting Temporal.

Use a fresh checkout of this repository on Linux with Python 3.12 and the [Temporal CLI 1.10.1](https://github.com/temporalio/cli/releases/tag/v1.10.1). Use a completed Magic Hour project with one PNG download. Keep your Magic Hour API key in a separate `0600` file owned by your user. This example reuses the Magic Hour download code from `examples/bentoml`.

Open `examples/temporal-image-recovery` and start the local Temporal development server.

```bash
temporal server start-dev --headless --ip 127.0.0.1 --db-filename temporal.sqlite
```

In another terminal, open the same directory. Replace the key file path and project ID with your own.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install temporalio==1.36.1
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
export MAGIC_HOUR_IMAGE_PROJECT_ID=replaceWithProjectId
PYTHONPATH=../bentoml .venv/bin/python recover_workflow.py run 127.0.0.1:7233 "$MAGIC_HOUR_IMAGE_PROJECT_ID"
```

Open `output/magic-hour-image.png`. The command also prints the Temporal run ID and the file checksum.

To reopen the run, restart the same server with `temporal.sqlite` and run the following command. It reads the stored result from Temporal and uses the PNG already on disk.

```bash
.venv/bin/python recover_workflow.py result 127.0.0.1:7233 "$MAGIC_HOUR_IMAGE_PROJECT_ID"
```
