# look.sh <name> comp:t0:frame ...  -> G:/Temp/ram/look/<name>.jpg   (t0 = second in HIS cut where the clip stands, 0 = the clip alone; bundle first: node src/ram/render.mjs bundle)
mkdir -p G:/Temp/ram/look
cd "E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker/motion-library"; export RB=G:/Temp/ram/ram_bundle TEMP=G:/Temp/ram/tmp TMP=G:/Temp/ram/tmp; n=$1; shift
timeout 300 python src/ram/look.py G:/Temp/ram/look/$n.jpg 4 480 "$@" 2>&1 | tail -2
