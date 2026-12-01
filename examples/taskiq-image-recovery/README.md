# Recover a completed Magic Hour image with Taskiq

Retrieve a PNG from a completed Magic Hour image project. A Taskiq worker records the project ID, file path, and checksum in Redis. Reopen the same result by its Taskiq task ID. Reading an existing project uses no generation credits.

Use Linux with Redis and Python 3.12. Start from a fresh, private checkout. From the example directory, start Redis on a private Unix socket.

```bash
cd examples/taskiq-image-recovery
umask 077
redis-server --port 0 --unixsocket "$PWD/redis.sock" --unixsocketperm 700 --dir "$PWD" --appendonly yes
```

In another terminal, install and start the worker from the same example directory.

```bash
cd examples/taskiq-image-recovery
umask 077
python3.12 -m venv .venv
.venv/bin/pip install taskiq==0.13.0 taskiq-redis==1.2.4
.venv/bin/taskiq worker recover_media:broker --workers 1 --max-async-tasks 1
```

In a third terminal, use the same example directory. Choose a completed image project with one PNG. Keep your existing Magic Hour API key in a separate file you own with permissions `0600`.

```bash
cd examples/taskiq-image-recovery
umask 077
project_id=YOUR_COMPLETED_PROJECT_ID
MAGIC_HOUR_IMAGE_PROJECT_ID="$project_id" \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  .venv/bin/python ../bentoml/recover_magic_hour.py &&
  .venv/bin/python recover_media.py enqueue "$project_id"
```

Open `output/magic-hour-image.png`. During the next 24 hours, read the saved result again against the same Redis instance.

```bash
.venv/bin/python recover_media.py result YOUR_TASKIQ_TASK_ID
```

Keep the image and Redis state private. The API key stays with the host download command. Use a new example directory for a different project.
