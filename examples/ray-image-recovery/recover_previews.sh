#!/usr/bin/env bash

set -euo pipefail
umask 077

if [[ $# != 1 || ! $1 =~ ^[A-Za-z0-9]+$ ]]; then
  printf 'Usage: %s COMPLETED_IMAGE_PROJECT_ID\n' "$0" >&2
  exit 2
fi

example=$(cd -- "$(dirname -- "$0")" && pwd)
project="$PWD/projects/$1"
output="$project/output"
mkdir -p -- "$project"

if [[ ! -f "$output/magic-hour-image.png" ]]; then
  (
    cd -- "$project"
    MAGIC_HOUR_IMAGE_PROJECT_ID="$1" python3 "$example/../bentoml/recover_magic_hour.py"
  )
fi

if [[ ! -d "$output/previews" ]]; then
  staging=$(mktemp -d "$output/.ray-preview.XXXXXX")
  docker run --rm --pull never --network none --cpus 3 --memory 6g --shm-size 512m \
    --user "$(id -u):$(id -g)" --env HOME=/tmp --env RAY_USAGE_STATS_ENABLED=0 \
    --volume "$output:/output" magic-hour-ray-preview:2.60.0 \
    /output/magic-hour-image.png "/output/$(basename -- "$staging")/previews"
  mv --no-target-directory -- "$staging/previews" "$output/previews"
fi

printf '%s\n' "$output/previews/preview-160.png" "$output/previews/preview-320.png"
