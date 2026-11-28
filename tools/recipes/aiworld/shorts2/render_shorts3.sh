#!/bin/sh
# Shorts v3 render (Aly's v2 review 2026-11-28, review_shorts_v2_notes.md): sh scripts/render_shorts3.sh N [N ...]   (run from work/)
# audio = scripts/shorts3_audio.py: pieces of the v11 mix / the voice stem ('voice') / another file, + sfx (stamp thud ...), -16 LUFS,
#         padded/trimmed to EXACTLY the picture length (v2 note 9: the CTA voice was early by the audio/picture gap of the short)
# picture = comp ai-world-vshort2 (bundle D:/Temp/bundle_s3, temp on D:), frame count checked
# then the approved skydive CTA (output/cta_skydive_v4.mp4) whole, its sound padded to its own picture -> output/shorts/v3/NN_slug.mp4 (CRF 23)
set -e
W="$PWD"; ML="$W/../../../motion-library"; SRC="$W/../output/audio_stems_v11/mix_rough_v11.wav"; VOI="$W/../output/audio_stems_v11/voice_full_timeline.wav"
CTA="$W/../output/cta_skydive_v4.mp4"
T=/d/Temp/s3; mkdir -p $T "$W/../output/shorts/v3"
cta() {  # $1 = short without CTA (audio already = picture length), $2 = output
  D0=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of default=nk=1:nw=1 "$1" | tr -cd "0-9.")
  ffmpeg -v error -y -i "$1" -i "$CTA" -filter_complex \
    "[0:v]fps=25,scale=1080:1920,setsar=1,format=yuv420p[v0];[1:v]fps=25,scale=1080:1920,setsar=1,format=yuv420p[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:$D0[a0];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:8.6[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
    -map "[v]" -map "[a]" -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"
}
for n in "$@"; do
  N=$(printf %02d $n)
  if [ "$n" = 14 ]; then
    cta "$W/../output/shorts/14_ai_song.mp4" "$W/../output/shorts/v3/14_ai_song.mp4"; echo "#14 done (song + CTA)"; continue
  fi
  J="$(cygpath -w "$W/shorts2/props_$N.json")"; P="$(cygpath -w "$W/shorts2/vprops_$N.json")"
  SLUG=$(python -c "import json;print(json.load(open(r'$J',encoding='utf-8'))['slug'])")
  python -I "$(cygpath -w "$W/scripts/shorts3_audio.py")" "$J" "$(cygpath -w "$SRC")" "$(cygpath -w "$VOI")" "$(cygpath -w $T/a_$N.wav)" "$(cygpath -w "$W/..")"
  NF=$(python -c "import json;print(round(json.load(open(r'$J',encoding='utf-8'))['props']['duration']*25))")
  (cd "$ML" && TEMP='D:\Temp\s3\t' TMP='D:\Temp\s3\t' npx remotion render D:/Temp/bundle_s3b ai-world-vshort2 "$(cygpath -w $T/v_$N.mp4)" --muted --crf=18 \
     --concurrency=6 --timeout=240000 --props="$P" > $T/log_$N.txt 2>&1) || { echo "#$N render FAILED"; tail -5 $T/log_$N.txt; continue; }
  rm -rf $T/t
  got=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of default=nk=1:nw=1 $T/v_$N.mp4 | tr -cd 0-9)
  [ "$got" = "$NF" ] || echo "#$N WARNING frames $got expected $NF"
  ffmpeg -v error -y -i $T/v_$N.mp4 -i $T/a_$N.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s16le $T/m_$N.mov
  cta $T/m_$N.mov "$W/../output/shorts/v3/${N}_$SLUG.mp4"
  echo "#$N done -> output/shorts/v3/${N}_$SLUG.mp4 ($(du -h "$W/../output/shorts/v3/${N}_$SLUG.mp4" | cut -f1))"
done
