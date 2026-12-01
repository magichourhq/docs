#!/usr/bin/env bash
set -euo pipefail
umask 077

if [[ $# -ne 2 || ! -f "$1" || -e "$2" ]]; then
  printf 'Usage: bash transcode.sh INPUT_MP4 NEW_OUTPUT_WEBM\n' >&2
  exit 2
fi

input="$1"
output="$2"
temporary=$(mktemp "$output.part.XXXXXXXX")
trap 'rm -f -- "$temporary"' EXIT

gst-launch-1.0 -e filesrc "location=$input" ! decodebin name=media \
  media. ! video/x-raw ! queue ! videoconvert ! video/x-raw,format=I420 \
  ! vp8enc deadline=1 cpu-used=5 threads=1 ! webmmux ! filesink "location=$temporary"

ln -- "$temporary" "$output"
printf '%s\n' "$output"
