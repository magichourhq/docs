# Recover a Magic Hour image with BullMQ

A BullMQ worker retrieves one PNG from a completed Magic Hour image project. It saves the PNG and stores its digest and byte count in the job result. Recovering a completed project uses no generation credits.

Use a fresh checkout in a short, private path without spaces on Linux. Use Node.js 22 or later and Python 3 at `/usr/bin/python3`, and Redis. Choose a completed project in your Magic Hour account with one PNG download. Keep the API key in a separate file you own with permissions `0600`.

In the first terminal, start a local Redis instance.

```bash
cd examples/bullmq-image-recovery
umask 077
mkdir -p redis
redis-server --port 0 --unixsocket "$PWD/redis/broker.sock" --unixsocketperm 700 --dir "$PWD/redis"
```

In a second terminal from the same checkout, install BullMQ with its default Redis driver, copy the shared downloader, and queue one job. Use the ID that `submit` prints for both following commands.

```bash
cd examples/bullmq-image-recovery
npm install --prefix "$PWD" --no-save bullmq@6.7.6 ioredis@5.11.1
cp ../bentoml/recover_magic_hour.py .
node workflow.mjs submit
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
export MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file
node workflow.mjs worker YOUR_BULLMQ_JOB_ID
node workflow.mjs read YOUR_BULLMQ_JOB_ID
```

Open `output/magic-hour-image.png`. The `read` command retrieves the stored result after the worker exits. Keep Redis running while reading the result, then press Ctrl+C in the first terminal. Use a fresh checkout for another project.
