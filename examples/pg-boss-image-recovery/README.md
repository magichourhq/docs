# Recover a completed Magic Hour image with pg-boss

Queue a read of a completed Magic Hour image project. The pg-boss worker saves the PNG locally and records its project ID, path, and checksum in PostgreSQL. Use the returned job ID to reopen the result.

Use Linux, Node.js 24, Python 3, and PostgreSQL 16. Start from a fresh private checkout with a short path so PostgreSQL can create its Unix socket.

```bash
cd examples/pg-boss-image-recovery
umask 077
npm ci
mkdir socket
openssl rand -hex 32 > postgres-password
initdb -D postgres-data -U postgres -A scram-sha-256 --pwfile=postgres-password
pg_ctl -D postgres-data -l postgres.log -o "-h '' -k '$PWD/socket'" -w start
```

Choose a completed Magic Hour project with one PNG. Submit it and keep the returned pg-boss job ID.

```bash
export MAGIC_HOUR_IMAGE_PROJECT_ID=YOUR_COMPLETED_PROJECT_ID
node recover_queue.mjs submit "$MAGIC_HOUR_IMAGE_PROJECT_ID"
```

Keep your Magic Hour API key in a file you own with permissions `0600`. The worker reads it from that file when it processes the queued project.

```bash
MAGIC_HOUR_API_KEY_FILE=/absolute/path/to/your/key-file \
  node recover_queue.mjs work YOUR_PG_BOSS_JOB_ID
```

Open `output/magic-hour-image.png`. Reopen the same result by job ID while using the same PostgreSQL database.

```bash
node recover_queue.mjs result YOUR_PG_BOSS_JOB_ID
pg_ctl -D postgres-data -m fast -w stop
```

Keep the image and database private. Use a fresh example directory for a different project.
