# Review a completed Magic Hour image with Graphile Worker

Retrieve a completed Magic Hour image with the API, then use a stock Graphile Worker job to save the file's project ID, byte size and checksum. The API call reads an existing image and uses no generation credits.

Use Node.js 24, Python 3, and a dedicated local PostgreSQL database for this example. Start from a private checkout. Keep the Magic Hour API key in a file you own with permissions `0600`.

```bash
cd examples/graphile-worker-image-recovery
umask 077
npm ci
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  python3 ../bentoml/recover_magic_hour.py
DATABASE_URL=YOUR_LOCAL_POSTGRES_URL node recover_media.cjs
cat output/graphile-image.json
```

Open `output/magic-hour-image.png` to review the image. The result file records the project and job that produced its checksum. Reopen those saved files to review the same image again. Use a fresh checkout for a different project.

The key is read by the API helper on the host. The worker receives the project ID and reads the saved PNG.
