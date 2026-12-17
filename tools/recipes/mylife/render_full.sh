#!/bin/sh
# full video in 4 muted chunks (skip a chunk that already has its full frame count)
cd "$(dirname "$0")/.."
for c in "0 2199" "2200 4399" "4400 6599" "6600 8761"; do set -- $c; o=/d/Temp/ml_chunks/c_$1.mp4; n=$(($2-$1+1))
  if [ -f "$o" ] && [ "$(ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 "$o" 2>/dev/null)" = "$n" ]; then echo "skip $1"; continue; fi
  date +%H:%M; timeout 14400 sh mlrender.sh "$(cygpath -w $o)" $1 $2 || echo "FAIL $1"; done
rm -rf out/tmp; date +%H:%M; echo ALLDONE
