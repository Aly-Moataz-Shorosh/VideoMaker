#!/bin/sh
# still sheets for the shorts v2 (run from work/): sh scripts/shorts2_stills.sh N [N ...]   -> D:/Temp/s2/sheetNN.jpg (8 frames spread over the short)
ML="$PWD/../../../motion-library"; W="$(cygpath -w "$PWD/shorts2")"
for n in "$@"; do
  N=$(printf %02d $n)
  FR=$(python -c "import json;d=json.load(open('shorts2/vprops_$N.json',encoding='utf-8'))['duration'];print(' '.join(str(int(d*25*(i+0.5)/6)) for i in range(6)))")
  (cd "$ML" && BUNDLE=D:/Temp/bundle_s2 SCALE=0.33 sh stills_cli.sh ai-world-vshort2 "$W\vprops_$N.json" D:/Temp/s2/sheet$N.jpg $FR)
done
