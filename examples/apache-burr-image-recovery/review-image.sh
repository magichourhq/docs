#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
if [ "$#" -ne 2 ]; then
    printf 'Usage: %s COMPLETED_IMAGE_PROJECT_ID PRIVATE_API_KEY_FILE\n' "$0" >&2
    exit 2
fi
if ! mkdir .retrieval-attempt; then
    printf 'A previous attempt exists. Inspect the saved files and Burr checkpoint before retrying.\n' >&2
    exit 1
fi
env -i PATH=/usr/bin:/bin LANG=C.UTF-8 HOME="$HOME" \
    MAGIC_HOUR_IMAGE_PROJECT_ID="$1" MAGIC_HOUR_API_KEY_FILE="$2" \
    timeout 45s .venv/bin/python -I -S -B ../bentoml/recover_magic_hour.py
mkdir -p input
ln output/magic-hour-image.png input/Magic-Hour-source.png
python3 -B run.py prepare
python3 -B run.py resume
