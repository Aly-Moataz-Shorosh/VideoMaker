#!/bin/sh
# 4 muted chunks + work/mix.wav -> output/${OUT:-mylife_full_v2}.mp4 (decode + concat filter, CRF 23)
C=/d/Temp/ml_chunks; cd "$(dirname "$0")/.."
ffmpeg -v error -y -i $C/c_0.mp4 -i $C/c_2200.mp4 -i $C/c_4400.mp4 -i $C/c_6600.mp4 -i work/mix.wav -filter_complex "[0:v][1:v][2:v][3:v]concat=n=4:v=1[v]" -map "[v]" -map 4:a -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart output/${OUT:-mylife_full_v2}.mp4
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv=p=0 output/${OUT:-mylife_full_v2}.mp4
