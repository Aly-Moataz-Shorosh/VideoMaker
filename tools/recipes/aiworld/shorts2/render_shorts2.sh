#!/bin/sh
# Shorts v2 render (Aly's shorts review 2026-11-28): sh scripts/render_shorts2.sh N [N ...]   (run from work/)
# audio = the v11 final mix cut on the short's pieces (10 ms fades) + silence under a hold/end card, -16 LUFS / -1.5 dBTP
# picture = comp ai-world-vshort2 (bundle D:/Temp/bundle_s2, temp on D:), frame count checked
# then the approved skydive CTA (output/cta_skydive_v4.mp4, note 6) is appended whole -> output/shorts/v2/NN_slug.mp4 (CRF 23) + .txt
# N = 14: the delivered 14_ai_song.mp4 + the CTA only (note 31).
set -e
W="$PWD"; ML="$W/../../../motion-library"; SRC="$W/../output/audio_stems_v11/mix_rough_v11.wav"; CTA="$W/../output/cta_skydive_v4.mp4"
T=/d/Temp/s2; mkdir -p $T "$W/../output/shorts/v2"
cta() {  # $1 = short without CTA, $2 = output
  ffmpeg -v error -y -i "$1" -i "$CTA" -filter_complex \
    "[0:v]fps=25,scale=1080:1920,setsar=1,format=yuv420p[v0];[1:v]fps=25,scale=1080:1920,setsar=1,format=yuv420p[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
    -map "[v]" -map "[a]" -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"
}
for n in "$@"; do
  N=$(printf %02d $n)
  if [ "$n" = 14 ]; then
    cta "$W/../output/shorts/14_ai_song.mp4" "$W/../output/shorts/v2/14_ai_song.mp4"; echo "#14 done (song + CTA)"; continue
  fi
  J="$W/shorts2/props_$N.json"; P="$(cygpath -w "$W/shorts2/vprops_$N.json")"
  SLUG=$(python -c "import json;print(json.load(open(r'$J',encoding='utf-8'))['slug'])")
  python -I - "$(cygpath -w "$J")" "$(cygpath -w "$SRC")" "$(cygpath -w $T/a_$N.wav)" <<'PY'
import json, subprocess, sys
d = json.load(open(sys.argv[1], encoding='utf-8')); p = d['props']; src, out = sys.argv[2], sys.argv[3]
fl, ins = [], []
for i, pc in enumerate(d['pieces']):
    dd = pc['b'] - pc['a']
    fl.append(f"[0:a]atrim={pc['a']:.3f}:{pc['b']:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, dd - 0.01):.3f}:d=0.01[p{i}]"); ins.append(f"[p{i}]")
tail = p['duration'] - sum(pc['b'] - pc['a'] for pc in d['pieces'])
if tail > 0.05: fl.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{tail:.3f}[sil]"); ins.append("[sil]")
fl.append(''.join(ins) + f"concat=n={len(ins)}:v=0:a=1,aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', ';'.join(fl), '-map', '[a]', '-ar', '48000', '-ac', '2', out], check=True)
PY
  NF=$(python -c "import json;print(round(json.load(open(r'$J',encoding='utf-8'))['props']['duration']*25))")
  (cd "$ML" && TEMP='D:\Temp\s2\t' TMP='D:\Temp\s2\t' npx remotion render D:/Temp/bundle_s2 ai-world-vshort2 "$(cygpath -w $T/v_$N.mp4)" --muted --crf=18 \
     --concurrency=6 --timeout=240000 --props="$P" > $T/log_$N.txt 2>&1) || { echo "#$N render FAILED"; tail -5 $T/log_$N.txt; continue; }
  rm -rf $T/t
  got=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of default=nk=1:nw=1 $T/v_$N.mp4 | tr -cd 0-9)
  [ "$got" = "$NF" ] || echo "#$N WARNING frames $got expected $NF"
  ffmpeg -v error -y -i $T/v_$N.mp4 -i $T/a_$N.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le -shortest $T/m_$N.mov
  cta $T/m_$N.mov "$W/../output/shorts/v2/${N}_$SLUG.mp4"
  echo "#$N done -> output/shorts/v2/${N}_$SLUG.mp4 ($(du -h "$W/../output/shorts/v2/${N}_$SLUG.mp4" | cut -f1))"
done
