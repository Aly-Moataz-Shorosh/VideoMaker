# rq.sh <worker name> id:kind ...   -> montage_media/new/<id>.mov  (skips what is already there)
cd "E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/motion-library"; export RB=${RBB:-G:/Temp/ram/rb_a} CONC=${CONC:-5}; w=$1; shift; mkdir -p G:/Temp/ram/tmp/$w; export TEMP=G:/Temp/ram/tmp/$w TMP=G:/Temp/ram/tmp/$w; O="G:/Temp/ram/clips"; mkdir -p $O
for q in "$@"; do c=${q%%:*}; k=${q##*:}; [ -f $O/$c.mov ] && continue; s=$(date +%s)
  if [ $k = alpha ]; then node src/ram/render.mjs clip $c $O/_$c.mov alpha > $O/$c.log 2>&1 && mv $O/_$c.mov $O/$c.mov
  else node src/ram/render.mjs clip $c $O/_$c.mp4 opaque > $O/$c.log 2>&1 && ffmpeg -v error -y -i $O/_$c.mp4 -an -c:v prores_ks -profile:v 2 -vendor apl0 -pix_fmt yuv422p10le -color_primaries bt709 -color_trc bt709 -colorspace bt709 $O/__$c.mov && mv $O/__$c.mov $O/$c.mov; fi
  [ -f $O/$c.mov ] && echo "$c $(($(date +%s)-s)) s $(du -m $O/$c.mov | cut -f1) MB" || echo "$c FAILED: $(grep -m1 -iE 'error|404' $O/$c.log | cut -c1-200)"; done; echo "$w DONE"
