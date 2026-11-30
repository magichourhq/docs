# Recover a completed Magic Hour image with Restate

Use Restate to save the result of a completed Magic Hour image project and retrieve it again with the same idempotency key. The Magic Hour API call reads an existing project and uses no generation credits.

Use a private Linux ARM64 checkout with Python 3.12, curl, jq, and [Restate Server 1.8.1](https://github.com/restatedev/restate/releases/tag/v1.8.1). Choose a completed image project with one small PNG. Store your Magic Hour API key in a separate file you own with permissions `0600`.

```bash
cd examples/restate-image-recovery
umask 077
mkdir -p input
MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID \
  MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  python3 ../bentoml/recover_magic_hour.py
ln output/magic-hour-image.png input/magic-hour-image.png

python3 -m venv .venv
.venv/bin/pip install restate-sdk==1.5.4 hypercorn==0.18.0
```

Run each command in a separate terminal from the example directory. Keep both services on loopback. Restate receives the local PNG and keeps a copy in its journal. Only the downloader uses your API key.

```bash
.venv/bin/hypercorn --bind 127.0.0.1:9080 media_service:app
```

```bash
umask 077
restate-server --bind-ip 127.0.0.1 --advertised-host 127.0.0.1 --base-dir "$PWD/restate-data"
```

After both processes start, register the service. Set the project ID to the same one you used above and recover the image. Use a fresh private checkout and journal for a different project.

```bash
curl --fail --silent --show-error --max-time 15 \
  --json '{"uri":"http://127.0.0.1:9080"}' http://127.0.0.1:9070/deployments

project_id=YOUR_COMPLETED_PROJECT_ID
set -o pipefail
curl --fail --silent --show-error --max-time 30 --request POST \
  --header "Idempotency-Key: magic-hour-image-$project_id" \
  --output recovery.json http://127.0.0.1:8080/MagicHourMedia/recover && \
  jq -er '.data' recovery.json | base64 --decode > recovered.png
```

Open `recovered.png`. To recover the same saved result, repeat the recovery command with the same project ID and journal within the service's one-day idempotency retention period. Keep the journal and downloaded images private.
