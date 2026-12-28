#!/bin/bash
# Remake style examples after his notes, only the named ones:   bash tools/recipes/ramadanComputer/montage/redo.sh r-vox r-fix ...
# Scenes: motion-library/src/ram/. Working files that must stay: <ep1>/montage_work/ (ex, luts, layers, prev, plates, tex). Everything else is temp on G (RAM_TMP).
# Look at stills BEFORE this:   (cd motion-library; RB=G:/Temp/ram/ram_bundle node src/ram/render.mjs bundle; ... stills <out.jpg> 0.5 r-vox:130 r-fix:126)
# Changed a sound? sounds.py writes it. Changed his shot inside r-vox? cut_out.py -> empty_room.py -> clean_cut.py first (docs/47).
set -eo pipefail; cd "$(dirname "$0")/../../../.."; R=tools/recipes/ramadanComputer/montage; E="projects/2026-12-07 youtube ramadanComputer/input/ep${RAM_EP:-2}"; M="${RAM_M:-$E/montage_media}"; W="$PWD/$E/montage_work"; W=$(cygpath -m "$W"); G=${RAM_TMP:-G:/Temp/ram}
mkdir -p $G/tmp; export TEMP=$G/tmp TMP=$G/tmp RB=$G/ram_bundle
[ -f $G/_voice48.wav ] || ffmpeg -v error -y -i "$E/ep${RAM_EP:-2}_LIGHT.mp4" -vn -ac 2 -ar 48000 -c:a pcm_s16le $G/_voice48.wav
declare -A N=([r-intro]=01_intro [r-vox]=02_vox_60 [r-abstract]=03_abstraction [r-fix]=04_correction [r-stones]=05_stones [r-sep]=06_separator [r-khedive]=07_khedive [r-gear]=08_gear [r-ask]=09_open_question [r-outro]=10_outro)
(cd motion-library; node src/ram/render.mjs bundle | tail -1)
for c in "$@"; do n=${N[$c]}; [ -n "$n" ] || { echo "no example $c"; exit 1; }
  case $c in r-fix|r-stones) x=mov; k=alpha;; *) x=mp4; k=opaque;; esac
  (cd motion-library; node src/ram/render.mjs clip $c "$W/layers/$c.$x" $k | tail -1); python $R/sounds.py "$W/layers" $c; cp "$W/layers/$c.wav" "$M/$n.wav"
  case $c in r-stones) python $R/behind_mov.py "$W/layers/$c.mov" "$W/ex/m_stones.npz" "$M/$n.mov";; r-fix) cp "$W/layers/$c.mov" "$M/$n.mov";;
    *) ffmpeg -v error -y -i "$W/layers/$c.mp4" -an -c:v prores_ks -profile:v 2 -vendor apl0 -pix_fmt yuv422p10le -color_primaries bt709 -color_trc bt709 -colorspace bt709 "$M/$n.mov";; esac
  case $c in r-intro|r-sep|r-outro) ;; *) python $R/preview.py "$W" "$E/20261226_180219.mp4" $G/_voice48.wav "$W/layers" "$W/prev" $c;; esac
done
python $R/film.py "$W/layers" "$W/prev" "$W/plates" $G/film.mp4      # the review film: look at it, then copy it to assets/style_tests/ as v2, v3 ...
python $R/bench.py "$E" "$E/ep${RAM_EP:-2} montage NEW.prproj"                  # then: close the project in Premiere, put NEW in the place of 'ep1 montage.prproj'
echo DONE
