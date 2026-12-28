# heavy transparent clips -> 7x smaller (docs/47). Runs until told; each clip once, the small one replaces the big one only when the frame count is the same
cd G:/Temp/ram/clips
for f in m*.mov i-*.mov r-fix.mov r-stones.mov; do [ -f "$f" ] || continue; s=$(stat -c %s "$f"); [ $s -gt 260000000 ] || continue; [ -f "small/$f.done" ] && continue
  p=$(ffprobe -v error -select_streams v -show_entries stream=pix_fmt,nb_frames -of csv=p=0 "$f"); case "$p" in yuva*) ;; *) continue;; esac; mkdir -p small
  ffmpeg -v error -y -threads 6 -i "$f" -c:v prores_ks -profile:v 4 -q:v 13 -alpha_bits 8 -vendor apl0 -pix_fmt yuva444p10le -color_primaries bt709 -color_trc bt709 -colorspace bt709 "small/$f" && n=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "small/$f" | tr -d ',\r') && [ "$n" = "$(echo $p | cut -d, -f2 | tr -d '\r')" ] && mv "small/$f" "$f" && touch "small/$f.done" && echo "$f $((s/1000000)) -> $(($(stat -c %s "$f")/1000000)) MB"; done; echo SHRUNK
