#!/bin/sh
# pilot windows (0.4 s dark between them) + mix -> output/pilot_01.mp4
cd work/pilot; ffmpeg -v error -y -i a.mp4 -i b.mp4 -i c.mp4 -i pilot.wav -filter_complex "color=0x050436:s=1080x1920:r=30:d=0.4,format=yuv420p,setsar=1,split[g1][g2];[0:v]setsar=1,format=yuv420p,fps=30[a];[1:v]setsar=1,format=yuv420p,fps=30[b];[2:v]setsar=1,format=yuv420p,fps=30[c];[a][g1][b][g2][c]concat=n=5:v=1[v]" -map "[v]" -map 3:a -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "../../output/${1:-pilot_01}.mp4"
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv=p=0 "../../output/${1:-pilot_01}.mp4"
