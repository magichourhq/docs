# Recover a Magic Hour image with RQ

Retrieve a PNG from a completed Magic Hour image project on the host. A stock RQ worker saves the image and records its size and checksum in Redis. Retrieving a completed project uses no generation credits.

Start with a fresh, private checkout on Linux with Python 3.12 and Redis. In a terminal, start Redis on a Unix socket in the example directory.

```bash
cd examples/rq-image-recovery
umask 077
redis-server --port 0 --unixsocket "$PWD/redis.sock" --unixsocketperm 700 --dir "$PWD" --appendonly yes
```

In another terminal, run the example from the same directory. Choose a completed project with one PNG download and keep your existing Magic Hour API key in a separate file you own with permissions `0600`.

```bash
cd examples/rq-image-recovery
umask 077
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  python ../bentoml/recover_magic_hour.py
python recover_media.py enqueue image-review
rq worker --url "unix://$PWD/redis.sock" --serializer rq.serializers.JSONSerializer --burst magic-hour-media
python recover_media.py result image-review
```

Open `output/magic-hour-rq-recovered.png`. While the job result is retained, run `python recover_media.py result image-review` again to read the same job ID, file path and checksum. The Magic Hour key is scoped to the host download command. Keep the image and Redis state private, and use a fresh example directory for another project.
