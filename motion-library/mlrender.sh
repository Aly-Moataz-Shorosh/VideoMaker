#!/bin/sh
# muted frame range of the 'story' look: sh mlrender.sh <out.mp4> <first> <last>
export TEMP="$(cygpath -w "$PWD/out/tmp")" TMP="$(cygpath -w "$PWD/out/tmp")"; mkdir -p out/tmp "$(dirname "$1")"
npx remotion render out/mlbundle mylife "$1" --frames=$2-$3 --muted --crf=14 --concurrency=6 --timeout=180000 --log=error && ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 "$1"
