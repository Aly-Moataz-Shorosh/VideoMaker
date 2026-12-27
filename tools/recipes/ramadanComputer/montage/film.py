"""The examples film for Aly's review: a title plate, then the example, x10. python film.py <layers dir> <preview dir> <plates dir> <out .mp4>   (every sound as it was made, the voice untouched)"""
import sys, subprocess as sp
L, PV, C, OUT = sys.argv[1:5]; PLATE = 1.6
IT = [('r-intro', 0), ('r-vox', 1), ('r-abstract', 1), ('r-fix', 1), ('r-stones', 1), ('r-sep', 0), ('r-khedive', 1), ('r-gear', 1), ('r-ask', 1), ('r-outro', 0)]
def n(f): return int(sp.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(','))
inp, fl, k, t, idx = [], [], 0, 0.0, []
for i, (c, real) in enumerate(IT):
    v = f'{PV if real else L}/{c}.mp4'; N = n(v); d = N / 30; inp += ['-loop', '1', '-framerate', '30', '-t', str(PLATE), '-i', f'{C}/r-card{i + 1}_0.png', '-i', v]; a = f'{k + 1}:a'; j = k + 2
    if not real: inp += ['-i', f'{L}/{c}.wav']; a = f'{k + 2}:a'; j += 1
    fl += [f'[{k}:v]scale=1920:1080,format=yuv420p,setsar=1,fps=30,fade=in:0:6,fade=out:42:6[p{i}]', f'anullsrc=r=48000:cl=stereo,atrim=0:{PLATE}[q{i}]', f'[{k + 1}:v]format=yuv420p,setsar=1,fps=30[v{i}]', f'[{a}]aresample=48000,aformat=channel_layouts=stereo,{'' if real else 'volume=-6.5dB,'}apad,atrim=0:{d:.6f}[a{i}]']
    idx.append((i + 1, c, round(t + PLATE, 2), round(d, 2))); t += PLATE + d; k = j
fl.append(''.join(f'[p{i}][q{i}][v{i}][a{i}]' for i in range(len(IT))) + f'concat=n={2 * len(IT)}:v=1:a=1[v][a]')
sp.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-vsync', 'cfr', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT], check=True)
for r in idx: print(*r)
print('total', round(t, 2), 'frames', n(OUT), 'expected', round(t * 30))
