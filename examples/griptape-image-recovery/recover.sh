#!/usr/bin/env bash
set -euo pipefail
umask 077

if [[ $# -ne 1 ]] || [[ ! "$1" =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$ ]]; then
  printf 'Usage: bash recover.sh COMPLETED_IMAGE_PROJECT_ID\n' >&2
  exit 2
fi

project_id="$1"
example_dir=$(cd -- "$(dirname -- "$0")" && pwd)
output="$PWD/magic-hour-$project_id.png"
if [[ -f "$output" ]]; then
  printf '%s\n' "$output"
  exit 0
fi

work_dir=$(mktemp -d "$PWD/.magic-hour-griptape.XXXXXXXX")
trap 'rm -f -- "$work_dir/source.png" "$work_dir/artifact.png"; rmdir -- "$work_dir"' EXIT
mh image download "$project_id" --output "$work_dir/source.png" --timeout 60s
(
  unset MAGIC_HOUR_API_KEY MAGICHOUR_API_KEY MAGIC_HOUR_TOKEN
  python3 "$example_dir/save_image.py" "$work_dir/source.png" "$work_dir/artifact.png"
)
chmod 600 -- "$work_dir/artifact.png"
ln -- "$work_dir/artifact.png" "$output"
printf '%s\n' "$output"
