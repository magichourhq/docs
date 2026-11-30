# Recover a Magic Hour image with Dramatiq

Queue an image recovery through a local Dramatiq worker. The worker retrieves one completed Magic Hour PNG and saves its digest and byte count with the result. Recovering a completed project uses no generation credits.

Use a fresh checkout in a private directory on Linux with Python 3.11 or later and Redis installed. Choose a completed project in your Magic Hour account with one PNG download. Keep the API key in a file you own with permissions `0600`.

In the first terminal, start a local Redis instance with a private Unix socket.

```bash
cd examples/dramatiq-image-recovery
umask 077
mkdir -p redis
redis-server --port 0 --unixsocket "$PWD/redis/broker.sock" --unixsocketperm 700 --dir "$PWD/redis"
```

In a second terminal from the same checkout, install the dependencies and start the worker.

```bash
cd examples/dramatiq-image-recovery
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export PYTHONPATH="$PWD/../bentoml"
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
.venv/bin/python -m dramatiq recovery_actor --processes 1 --threads 1
```

From a third terminal, queue the recovery and wait for the result.

```bash
cd examples/dramatiq-image-recovery
PYTHONPATH="$PWD/../bentoml" .venv/bin/python - <<'PY'
from recovery_actor import backend, recover_image

message = recover_image.send()
print(message.get_result(backend=backend, block=True, timeout=45000))
PY
```

Open `output/magic-hour-image.png`. Press Ctrl+C in the worker terminal and then in the Redis terminal when you finish. Use a fresh checkout for another project to keep both results.
