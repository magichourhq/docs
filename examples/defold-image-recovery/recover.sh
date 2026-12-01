#!/usr/bin/env bash
set -euo pipefail
umask 077

if [[ $# -ne 1 || ! ${1-} =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$ ]]; then
  printf 'Usage: bash recover.sh COMPLETED_IMAGE_PROJECT_ID\n' >&2
  exit 2
fi

project_id=$1
example_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
project_dir="$PWD/defold-magic-hour-$project_id"
mkdir -p -- "$project_dir/assets" "$project_dir/main" "$project_dir/input"

for source in game.project main/main.collection main/product.go main/product.atlas main/product.sprite input/game.input_binding; do
  cp -n -- "$example_dir/$source" "$project_dir/$source"
done

texture="$project_dir/assets/magic-hour-source.png"
if [[ ! -f "$texture" ]]; then
  mh image download "$project_id" --output "$texture" --timeout 60s
fi
printf '%s\n' "$project_dir/game.project"
