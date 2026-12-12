"""ep03 media prep for comp `fatek-episode` (no credits). Run from the video-maker root:
   python tools/recipes/fatek/prep_ep03.py
- voice.wav     = S00 (hook TTS, not rendered) + the HeyGen render's voice (S01..S09) + S99 voice (from the ep02 clip)
- presenter.mp4 = 5.68 s still (hook shows no presenter in ep03) + presenter_raw.mp4 + s99_presenter_from_ep02.mp4  -> presenter time == voice time
- ep03_parts.json (key, t0, dur, trim_start=0) on that joined time; S99 words by Whisper (own folder: whisper_check overwrites words_check.json)
- QRs: ep02 minute of each update, course playlist; course video thumbnails; everything copied to public/projects/fatek/ep03."""
import json, os, shutil, subprocess, sys, urllib.request
import qrcode
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.getcwd()
EP = os.path.join(ROOT, 'projects', 'النشرة الأسبوعية', '2026-12-12 ep03')
V = os.path.join(EP, 'assets', 'voice')
PUB = os.path.join(ROOT, 'motion-library', 'public', 'projects', 'fatek', 'ep03')
os.makedirs(PUB, exist_ok=True)
def run(*a): subprocess.run(a, check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

hook = os.path.join(V, 'S00.wav'); HOOK = dur(hook)
RAW = os.path.join(PUB, 'presenter_raw.mp4'); S99 = os.path.join(PUB, 's99_presenter_from_ep02.mp4')
R0 = HOOK; RLEN = dur(RAW); S99_0 = R0 + RLEN; S99_LEN = dur(S99)
# ---- voice: hook TTS + the wav the render was made from (render audio = same, -23 ms AAC priming) + S99 audio, all 48 kHz mono ----
run('ffmpeg', '-y', '-v', 'error', '-i', hook, '-i', os.path.join(V, 'ep03_voice_render.wav'), '-i', S99, '-filter_complex',
    f'[0:a]aresample=48000,pan=mono|c0=c0,apad=whole_dur={HOOK}[a0];[1:a]aresample=48000,pan=mono|c0=c0,apad=whole_dur={RLEN}[a1];'
    f'[2:a]aresample=48000,pan=mono|c0=c0,apad=whole_dur={S99_LEN}[a2];[a0][a1][a2]concat=n=3:v=0:a=1[a]', '-map', '[a]', '-c:a', 'pcm_s16le',
    os.path.join(PUB, 'voice.wav'))
# ---- presenter video: first frame held for the hook, then the render, then S99 (25 fps, 1080p) ----
run('ffmpeg', '-y', '-v', 'error', '-i', RAW, '-i', S99, '-filter_complex',
    f'[0:v]trim=end_frame=1,loop=loop={round(HOOK * 25) - 1}:size=1:start=0,setpts=N/25/TB,fps=25[h];[0:v]fps=25,setpts=PTS-STARTPTS[r];[1:v]fps=25,setpts=PTS-STARTPTS[s];'
    '[h][r][s]concat=n=3:v=1:a=0,format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-r', '25',
    os.path.join(PUB, 'presenter.mp4'))
# ---- parts on the joined time ----
parts = [dict(key='S00', t0=0.0, dur=HOOK, trim_start=0.0)]
for p in json.load(open(os.path.join(V, 'ep03_voice_parts.json'))):
    parts.append(dict(key=p['key'], t0=round(R0 + p['t0'], 3), dur=p['dur'], trim_start=0.0))
# S99: the line inside the ep02 clip (clip starts on a silence 0.12 s before it)
s99w = os.path.join(EP, 'assets', 'voice', 's99'); os.makedirs(s99w, exist_ok=True)
run('ffmpeg', '-y', '-v', 'error', '-i', S99, '-ac', '1', '-ar', '48000', os.path.join(s99w, 'S99.wav'))
if not os.path.exists(os.path.join(s99w, 'words_check.json')):
    run(sys.executable, os.path.join(ROOT, 'tools', 'recipes', 'fatek', 'whisper_check.py'), os.path.join(s99w, 'S99.wav').replace('\\', '/'))
parts.append(dict(key='S99', t0=round(S99_0, 3), dur=S99_LEN, trim_start=0.0))
json.dump(parts, open(os.path.join(V, 'ep03_parts.json'), 'w'), indent=1)
# ---- QRs + course thumbnails ----
QR = {'qr_ep02_hf.png': 'https://youtu.be/0cpk5annqXw?t=323',        # ep02 item 11 (Higgsfield, «الفايزين 3 ديسمبر») starts 323.9 s (news.db)
      'qr_ep02_car.png': 'https://youtu.be/0cpk5annqXw?t=376',       # ep02 item 14 (US car ban) starts 376.2 s
      'qr_course_pl.png': 'https://www.youtube.com/playlist?list=PLRU4E0aOW1y0'}
for f, u in QR.items(): qrcode.make(u, border=1, box_size=12).save(os.path.join(PUB, f))
for vid in ('0cU2MTqc5VA', 'EgZ5COFhud0', '2scJ8ENJGqQ'):
    dst = os.path.join(PUB, f'crs_{vid}.jpg')
    if not os.path.exists(dst):
        try: urllib.request.urlretrieve(f'https://i.ytimg.com/vi/{vid}/maxresdefault.jpg', dst)
        except Exception: urllib.request.urlretrieve(f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg', dst)
# hook clips + winner clips/QRs + source shots
HK = os.path.join(EP, 'assets', 'higgsfield_hook')
for a, b in (('hook1_astra_1080.mp4', 'hook_astra.mp4'), ('hook2_prize_1080.mp4', 'hook_prize.mp4')): shutil.copy(os.path.join(HK, a), os.path.join(PUB, b))
W = os.path.join(EP, 'assets', 'higgsfield_winners'); os.makedirs(os.path.join(PUB, 'win'), exist_ok=True)
for n in range(1, 21):
    for s in ('clip.mp4', 'qr.png'): shutil.copy(os.path.join(W, f'{n:02d}_{s}'), os.path.join(PUB, 'win', f'{n:02d}_{s}'))
for f in os.listdir(os.path.join(EP, 'research', 'shots')):
    shutil.copy(os.path.join(EP, 'research', 'shots', f), os.path.join(PUB, 'page_' + f))
print('hook', round(HOOK, 3), 'render', round(RLEN, 3), 'S99', round(S99_LEN, 3), 'voice', round(dur(os.path.join(PUB, 'voice.wav')), 3),
      'presenter', round(dur(os.path.join(PUB, 'presenter.mp4')), 3))
