#!/bin/sh
# pilot windows (12 dark frames between windows; the 2nd pad needs 13: concat ate one frame there, checked frame by frame) + mix -> output/<name>.mp4 ; frame-exact (tpad, not a color source)
cd work/pilot; ffmpeg -v error -y -i a.mp4 -i b.mp4 -i c.mp4 -i pilot.wav -filter_complex "[0:v]setsar=1,format=yuv420p,tpad=stop=12:color=0x050436[a];[1:v]setsar=1,format=yuv420p,tpad=stop=13:color=0x050436[b];[2:v]setsar=1,format=yuv420p[c];[a][b][c]concat=n=3:v=1[v]" -map "[v]" -map 3:a -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "../../output/${1:-pilot_01}.mp4"
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv=p=0 "../../output/${1:-pilot_01}.mp4"
