#!/usr/bin/env bash
set -euo pipefail
umask 077

if [[ $# -ne 1 || ! ${1-} =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$ ]]; then
  printf 'Usage: bash recover.sh COMPLETED_IMAGE_PROJECT_ID\n' >&2
  exit 2
fi

project_id="$1"
example_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
output="$PWD/magic-hour-$project_id.png"
if [[ -f "$output" ]]; then
  printf '%s\n' "$output"
  exit 0
fi

work_dir=$(mktemp -d "$PWD/.magic-hour-chatdev.XXXXXXXX")
trap 'rm -f -- "$work_dir/input.png" "$work_dir/output.png"; rmdir -- "$work_dir"' EXIT
mh image download "$project_id" --output "$work_dir/input.png" --timeout 60s

(
  unset MAGIC_HOUR_API_KEY MAGICHOUR_API_KEY MAGIC_HOUR_TOKEN
  export CHATDEV_MAGIC_HOUR_INPUT="$work_dir/input.png"
  export CHATDEV_MAGIC_HOUR_OUTPUT="$work_dir/output.png"
  python3 - "$example_dir/magic-hour-image-recovery.yaml" "$project_id" <<'PYTHON'
import os
import sys
from pathlib import Path

from runtime.sdk import run_workflow

run_workflow(
    sys.argv[1],
    task_prompt="Save the original Magic Hour PNG for " + sys.argv[2],
)
original = Path(os.environ["CHATDEV_MAGIC_HOUR_INPUT"]).read_bytes()
saved = Path(os.environ["CHATDEV_MAGIC_HOUR_OUTPUT"]).read_bytes()
if original != saved or not saved.startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("ChatDev did not save the original PNG.")
PYTHON
)
if ! ln -- "$work_dir/output.png" "$output" && [[ ! -f "$output" ]]; then
  exit 1
fi
printf '%s\n' "$output"
