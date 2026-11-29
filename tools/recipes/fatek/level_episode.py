"""Even the episode's loudness: two-pass loudnorm to -16 LUFS, true peak -1 dBTP; the picture is copied untouched.
Usage: python level_episode.py <in.mp4> <out.mp4>"""
import json, re, subprocess, sys
src, dst = sys.argv[1:3]
T = 'I=-16:TP=-1.0:LRA=11'
e = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', f'loudnorm={T}:print_format=json', '-vn', '-f', 'null', '-'],
                   capture_output=True, text=True, errors='ignore').stderr
m = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', e, re.S).group(0))
af = (f"loudnorm={T}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v', '-map', '0:a', '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '256k',
                '-movflags', '+faststart', dst], check=True)
print('leveled', src, '->', dst, '| input', m['input_i'], 'LUFS', m['input_tp'], 'dBTP')
