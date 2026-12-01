#!/usr/bin/env bash
set -euo pipefail
umask 077

if [[ $# -ne 1 || ! ${1-} =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$ ]]; then
  printf 'Usage: bash recover.sh COMPLETED_IMAGE_PROJECT_ID\n' >&2
  exit 2
fi

project_id=$1
example_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
scene_name="magic-hour-$project_id.scn"
scene_path="$example_dir/$scene_name"

if [[ -f $scene_path ]]; then
  printf '%s\n' "$scene_path"
  exit 0
fi

work_dir=$(mktemp -d "$example_dir/.magic-hour.XXXXXXXX")
trap 'rm -f -- "$work_dir/image.png" "$work_dir/scene.scn"; rmdir -- "$work_dir"' EXIT

mh image download "$project_id" --output "$work_dir/image.png" --timeout 60s
godot --headless --path "$example_dir" --script res://recover.gd -- \
  "$project_id" "$work_dir/image.png" "$work_dir/scene.scn"

# Publish the scene only after Godot finishes saving it. Keep any existing scene.
if ! ln -- "$work_dir/scene.scn" "$scene_path" && [[ ! -f $scene_path ]]; then
  exit 1
fi
printf '%s\n' "$scene_path"
