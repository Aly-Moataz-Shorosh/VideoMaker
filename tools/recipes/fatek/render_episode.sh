#!/bin/sh
# Render a «فاتك إيه؟» episode. Usage (from motion-library): sh ../tools/recipes/fatek/render_episode.sh <props.json> <out.mp4>
# Bundle + TEMP on D: (C:/E: fill up during renders), concurrency 6 (page-file rule).
set -e
P="$1"; O="$2"; B=D:/Temp/bundle_fatek; T=D:/Temp/fatek_tmp
mkdir -p "$T"; rm -rf "$B"
export TEMP="$(cygpath -w "$T")" TMP="$(cygpath -w "$T")"
npx remotion bundle --out-dir "$B" > /dev/null 2>&1
npx remotion render "$B" fatek-episode "$O" --props="$P" --concurrency=6 --crf=18 --timeout=240000
rm -rf "$T" "$B"
echo "DONE $O"
