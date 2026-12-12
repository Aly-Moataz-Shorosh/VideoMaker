#!/bin/sh
# ep03 reels: render (bundle D:/Temp/bundle_fatek3) -> loudnorm -16 LUFS + CRF 23 -> <ep>/output/reels/<name>.mp4
# run from motion-library. Skips a reel whose final file exists (delete it to redo).
EP="../projects/النشرة الأسبوعية/2026-12-12 ep03/output/reels"; RAW=D:/Temp/ep03_reels; R=../tools/recipes/fatek
mkdir -p "$EP" $RAW D:/Temp/rtmp; export TEMP=D:/Temp/rtmp TMP=D:/Temp/rtmp
one() {  # comp props name
  [ -f "$EP/$3.mp4" ] && { echo "skip $3"; return; }
  npx remotion render D:/Temp/bundle_fatek3 $1 $RAW/$3_raw.mp4 --props=$2 --concurrency=6 --log=error || { echo "FAIL $3"; return; }
  ffmpeg -v error -y -i $RAW/$3_raw.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $RAW/$3_ln.mp4 || return
  I=$(ffmpeg -hide_banner -i $RAW/$3_ln.mp4 -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | grep -o "\-[0-9.]*")   # one-pass loudnorm lands ~1 dB high on short reels
  G=$(python -c "print(round(-16-($I),2))")
  ffmpeg -v error -y -i $RAW/$3_ln.mp4 -c:v copy -af "volume=${G}dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 192k -movflags +faststart "$EP/$3.mp4" && rm -f $RAW/$3_ln.mp4 && echo "DONE $3 (gain $G)"
}
one fatek-reel $R/reel_ep03_1.json 01_gpt63_astra
one fatek-reel $R/reel_ep03_4.json 04_dynamic_thumbnails
one fatek-reel $R/reel_ep03_5.json 05_nanobanana3_cora
one fatek-reel $R/reel_ep03_6.json 06_time_claude_duet
one fatek-reel $R/reel_ep03_7.json 07_chinese_cars_update
one fatek-films-reel $R/films_reel_festival.json 03b_festival_films
one fatek-films-reel $R/films_reel_talent.json 03a_talent_contest_films
echo ALL_DONE
