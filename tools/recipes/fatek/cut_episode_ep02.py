"""Remove spoken phrases from a rendered «فاتك إيه؟» episode WITHOUT a full re-render (ep02 review 1, Aly 2026-12-05:
«اظبط بس النطقتين دول و متعيدش ريندر الفيديو كله»).
How: cut [a, b) frames out of the old video + its audio (cut points on silence), and re-render only the few frames next to each cut
where the burned captions differ (captions lead the voice ~0.2 s, so the removed words would flash). Everything else = old frames.
Usage (from motion-library): python ../tools/recipes/fatek/cut_episode_ep02.py <props.json> <old.mp4> <out.mp4>
Pattern for next time: CUTS (frames, on silence) + CAP_EDIT (caption blocks) + PATCH (frame ranges to re-render)."""
import json, os, shutil, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
props, old, out = sys.argv[1:4]
FPS = 30
# 1) week date said in S01: «وأخبار الأسبوع من 29 نوفمبر لـ 4 ديسمبر.» -> keep «ده عدد 2،» + 0.25 s, then the sting (frame 860)
# 2) S04 Buffett: «واللي كانوا بيسموه عرّاف Omaha،» -> «… أشهر مستثمر في العالم، مات يوم التلات»
# review 2 (Aly «شيلها بدون ما تبوظ حاجة»): also «ده عدد 2» -> the whole S01 studio shot goes, open clip -> sting (cut ON both edges)
# + the Nosohy item (S06) re-rendered with REAL video clips (Aly «مش مجرد صور»)
CUTS = [(710, 860), (3414, 3467)]
PATCH = [(3400, 3414), (3467, 3480), (5895, 6773)]        # [a, b) frames re-rendered with the edited captions / new shots

P = json.load(open(props, encoding='utf-8'))
caps = []
for c in P['caps']:
    f = c['from_']
    if f in (710, 717, 807, 857, 3408):                      # blocks of the removed words
        continue
    if f == 3363: c['to'] = 3414                             # «أشهر مستثمر في العالم،» stays to the cut
    if f == 3478:                                            # «مات يوم التلات،» shows from the join
        c['from_'] = 3467
        for w in c['words']: w['t'] = max(w['t'], 3467)
    caps.append(c)
assert len(caps) == len(P['caps']) - 5, 'caption blocks moved: check the frame numbers'
P['caps'] = caps
work = 'D:/Temp/fatek_patch'; os.makedirs(work, exist_ok=True)       # ASCII path: npx runs through cmd.exe
p2 = os.path.join(work, '_cut_props.json'); json.dump(P, open(p2, 'w', encoding='utf-8'), ensure_ascii=False)

B, T = 'D:/Temp/bundle_fatek', 'D:/Temp/fatek_tmp'
shutil.rmtree(B, ignore_errors=True)                         # a stale bundle (stopped run) makes the bundle step fail
os.makedirs(T, exist_ok=True)
env = dict(os.environ, TEMP=T.replace('/', '\\'), TMP=T.replace('/', '\\'))
subprocess.run('npx remotion bundle --out-dir ' + B, shell=True, check=True, env=env, stdout=subprocess.DEVNULL)
parts = []
for i, (a, b) in enumerate(PATCH):
    o = os.path.join(work, f'_patch_{i}.mp4'); parts.append(o)
    subprocess.run(f'npx remotion render {B} fatek-episode "{o}" --props="{p2}" --frames={a}-{b - 1} --concurrency=6 --crf=12 --muted',
                   shell=True, check=True, env=env)

# video = old with PATCH ranges replaced, CUTS removed; audio = old audio with CUTS removed (10 ms fades at the joins)
total = P['total']
keep = []; s = 0
for a, b in CUTS: keep.append((s, a)); s = b
keep.append((s, total))
pieces = []                                                    # (input index, start frame in that input, end)
for ka, kb in keep:
    f = ka
    while f < kb:
        hit = [(i, pa, pb) for i, (pa, pb) in enumerate(PATCH) if pa <= f < pb]
        if hit:
            i, pa, pb = hit[0]; e = min(pb, kb); pieces.append((i + 1, f - pa, e - pa)); f = e
        else:
            nxt = min([pa for pa, pb in PATCH if pa > f] + [kb]); pieces.append((0, f, nxt)); f = nxt
fc = []
for j, (src, a, b) in enumerate(pieces):
    fc.append(f'[{src}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{j}]')
for j, (a, b) in enumerate(keep):
    d = (b - a) / FPS
    fc.append(f'[0:a]atrim={a / FPS}:{b / FPS},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={d - 0.01:.4f}:d=0.01[a{j}]')
fc.append(''.join(f'[v{j}]' for j in range(len(pieces))) + f'concat=n={len(pieces)}:v=1:a=0[v]')
fc.append(''.join(f'[a{j}]' for j in range(len(keep))) + f'concat=n={len(keep)}:v=0:a=1[a]')
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', old] + sum([['-i', p] for p in parts], []) + [
    '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium',
    '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
new_total = total - sum(b - a for a, b in CUTS)
print('pieces', pieces); print('frames', total, '->', new_total, f'({new_total / FPS:.2f} s)')
for d in (work, B, T): shutil.rmtree(d, ignore_errors=True)
