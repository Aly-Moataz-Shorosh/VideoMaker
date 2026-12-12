#!/bin/sh
# Render only frame ranges of a «فاتك إيه؟» episode (Aly 2026-12-12: «صلح من غير ما تعيد الفيديو من الاول»).
# Usage (from motion-library): sh ../tools/recipes/fatek/render_ranges.sh <props.json> <out dir> a-b [c-d ...]   (b, d inclusive) -> <out dir>/part_a-b.mp4
set -e
P="$1"; O="$2"; shift 2; B=D:/Temp/bundle_fatek; T=D:/Temp/fatek_tmp
mkdir -p "$T" "$O"; rm -rf "$B"
export TEMP="$(cygpath -w "$T")" TMP="$(cygpath -w "$T")"
npx remotion bundle --out-dir "$B" > /dev/null 2>&1
for R in "$@"; do
  npx remotion render "$B" fatek-episode "$O/part_$R.mp4" --props="$P" --frames="$R" --concurrency=6 --crf=18 --timeout=240000
done
rm -rf "$T" "$B"
echo "DONE $O"
