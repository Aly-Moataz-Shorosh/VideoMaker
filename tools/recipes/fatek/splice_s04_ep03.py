"""ep03 review 1 (Aly 2026-12-12): new hook line S00b («مِتين») + new S04 (both contests: Talent Contest + Global Film Festival, «كسب»).
Run from the video-maker root AFTER the HeyGen render of S04 is saved as assets/voice/s04v4/S04_presenter.mp4:
   python tools/recipes/fatek/splice_s04_ep03.py && python tools/recipes/fatek/prep_ep03.py
- S00.wav = S00a + 0.3 s + numfix/S00b_v2.wav (old kept as S00_v1.wav), Whisper again
- ep03_voice_render.wav / presenter_raw.mp4: [A, B) of the old render (old S04, cut in the silences, multiples of 0.2 s = whole frames at 25 and 30 fps)
  replaced by S04_pad.wav (40.6 s) and its presenter render (trimmed/padded to the same length). Old files kept as *_v1.
- ep03_voice_parts.json: S04 = new, parts after it shifted; words_check.json S00 + S04 replaced; tts_sections.txt S00b + S04 text."""
import json, os, shutil, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.getcwd(); EP = os.path.join(ROOT, 'projects', 'النشرة الأسبوعية', '2026-12-12 ep03'); V = os.path.join(EP, 'assets', 'voice')
PUB = os.path.join(ROOT, 'motion-library', 'public', 'projects', 'fatek', 'ep03'); NEW = os.path.join(V, 's04v4')
A, B = 36.8, 65.0                                   # old S04 = 36.83 .. 64.88 inside the render (S03 ends 36.58, S05 starts 65.13)
def run(*a): subprocess.run(a, check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def keep(f):
    b = f.replace('.wav', '_v1.wav').replace('.mp4', '_v1.mp4').replace('.json', '_v1.json').replace('.txt', '_v1.txt')
    if not os.path.exists(b): shutil.copy(f, b)
    return b
# ---- hook voice ----
s00_old = keep(os.path.join(V, 'S00.wav'))
run('ffmpeg', '-y', '-v', 'error', '-i', os.path.join(V, 'S00a.wav'), '-i', os.path.join(V, 'numfix', 'S00b_v2.wav'), '-filter_complex',
    '[0:a]aresample=48000,pan=mono|c0=c0,apad=pad_dur=0.3[a];[1:a]aresample=48000,pan=mono|c0=c0[b];[a][b]concat=n=2:v=0:a=1[o]', '-map', '[o]',
    '-c:a', 'pcm_s16le', os.path.join(V, 'S00.wav'))
# ---- render voice + presenter ----
rw = keep(os.path.join(V, 'ep03_voice_render.wav')); rv = keep(os.path.join(PUB, 'presenter_raw.mp4'))
spad = os.path.join(NEW, 'S04_pad.wav'); L = dur(spad)                 # 40.6
run('ffmpeg', '-y', '-v', 'error', '-i', rw, '-i', spad, '-filter_complex',
    f'[0:a]aresample=48000,pan=mono|c0=c0,asplit[x][y];[x]atrim=0:{A},asetpts=N/SR/TB[p];[y]atrim={B},asetpts=N/SR/TB[q];'
    f'[1:a]aresample=48000,pan=mono|c0=c0,apad=whole_dur={L},atrim=0:{L}[n];[p][n][q]concat=n=3:v=0:a=1[o]', '-map', '[o]', '-c:a', 'pcm_s16le',
    os.path.join(V, 'ep03_voice_render.wav'))
nf = round(L * 25)
run('ffmpeg', '-y', '-v', 'error', '-i', rv, '-i', os.path.join(NEW, 'S04_presenter.mp4'), '-filter_complex',
    f'[0:v]fps=25,split[x][y];[x]trim=end_frame={round(A * 25)},setpts=N/25/TB[p];[y]trim=start_frame={round(B * 25)},setpts=N/25/TB[q];'
    f'[1:v]fps=25,scale=1920:1080,setsar=1,tpad=stop_mode=clone:stop=100,trim=end_frame={nf},setpts=N/25/TB[n];'
    '[p][n][q]concat=n=3:v=1:a=0,format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-r', '25',
    os.path.join(PUB, 'presenter_raw.mp4'))
# ---- parts, words, text ----
pj = os.path.join(V, 'ep03_voice_parts.json'); parts = json.load(open(keep(pj)))
shift = L - (B - A); s04 = os.path.join(NEW, 'S04.wav')
for p in parts:
    if p['key'] == 'S04': p['t0'], p['dur'] = A, round(dur(s04), 3)
    elif p['t0'] > A: p['t0'] = round(p['t0'] + shift, 3)
json.dump(parts, open(pj, 'w'), indent=1)
shutil.copy(os.path.join(V, 'S04.wav'), os.path.join(V, 'S04_v1.wav')) if not os.path.exists(os.path.join(V, 'S04_v1.wav')) else None
shutil.copy(s04, os.path.join(V, 'S04.wav'))
wj = os.path.join(V, 'words_check.json'); W = json.load(open(keep(wj), encoding='utf-8'))
W['S04'] = json.load(open(os.path.join(NEW, 'words_check.json'), encoding='utf-8'))['S04']
h = os.path.join(V, 'hookcheck'); os.makedirs(h, exist_ok=True); shutil.copy(os.path.join(V, 'S00.wav'), os.path.join(h, 'S00.wav'))
run(sys.executable, os.path.join(ROOT, 'tools', 'recipes', 'fatek', 'whisper_check.py'), os.path.join(h, 'S00.wav').replace('\\', '/'))
W['S00'] = json.load(open(os.path.join(h, 'words_check.json'), encoding='utf-8'))['S00']
json.dump(W, open(wj, 'w', encoding='utf-8'), ensure_ascii=False)
TXT = {'S00b': 'وفيلم معمول بالـ AI كسب مِتين ألف دولار.',
       'S04': ('في الحلقة اللي فاتت قلنا إن Higgsfield هتعلن الفايزين في مسابقة الـ Talent Contest، والنتيجة طلعت. المركز الأول فيلم Anthropy، وكسب مِتين ألف دولار. '
               'التاني Googly، وكسب مِيّة وخمسين ألف. والتالت فيلم ساخر عن مسابقات أفلام الـ AI نفسها، وكسب ميت ألف. والأول والتالت الاتنين من ريجا، في لاتفيا. '
               'وكمان Higgsfield كانت أعلنت في أكتوبر الفايزين في مسابقة تانية بمليون دولار، اسمها Global Film Festival. المركز الأول Listen to Meh، وكسب نُص مليون دولار، '
               'والتاني Fukushima، والتالت The Field Agent. وحطّيتلكم مقطع من كل فيلم كسب في المسابقتين و QR علشان تتفرجوا عليه كامل. ولو عايز تجرّب، '
               'Higgsfield عاملة مسابقة جديدة اسمها Runtime، والتقديم لحد بكرة الساعة اتنين الضهر بتوقيت مصر.')}
tf = os.path.join(V, 'tts_sections.txt'); keep(tf)
lines = [(TXT[l.split('|')[0]] and l.split('|')[0] + '|' + TXT[l.split('|')[0]]) if l.split('|')[0] in TXT else l for l in open(tf, encoding='utf-8').read().splitlines()]
open(tf, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('S00', round(dur(os.path.join(V, 'S00.wav')), 3), 'render', round(dur(os.path.join(V, 'ep03_voice_render.wav')), 3),
      'presenter_raw', round(dur(os.path.join(PUB, 'presenter_raw.mp4')), 3), 'shift', round(shift, 3))
