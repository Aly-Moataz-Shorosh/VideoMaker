import json, subprocess, sys
d = json.load(open(sys.argv[1], encoding='utf-8')); p = d['props']; mix, voice, out, root = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
ins = [mix, voice]; srcidx = {}
fl, cat = [], []
for i, pc in enumerate(d['pieces']):
    src = pc.get('src'); k = 0 if src is None else 1 if src == 'voice' else None
    if k is None:
        if src not in srcidx: srcidx[src] = len(ins); ins.append(root + '/' + src)
        k = srcidx[src]
    dd = pc['b'] - pc['a']
    fl.append(f"[{k}:a]aformat=channel_layouts=stereo,aresample=48000,atrim={pc['a']:.3f}:{pc['b']:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, dd - 0.01):.3f}:d=0.01[p{i}]"); cat.append(f"[p{i}]")
tail = p['duration'] - sum(pc['b'] - pc['a'] for pc in d['pieces'])
if tail > 0.05: fl.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{tail:.3f}[sil]"); cat.append("[sil]")
fl.append(''.join(cat) + f"concat=n={len(cat)}:v=0:a=1[v0]")
mixin = ['[v0]']
for j, s in enumerate(d.get('sfx', [])):
    ins.append(root + '/../../motion-library/public/' + s['f']); k = len(ins) - 1
    fl.append(f"[{k}:a]aformat=channel_layouts=stereo,aresample=48000,volume={s.get('g', 0.8)},adelay={int(s['t'] * 1000)}:all=1[s{j}]"); mixin.append(f'[s{j}]')
if len(mixin) > 1: fl.append(''.join(mixin) + f"amix=inputs={len(mixin)}:duration=first:normalize=0[m]")
else: fl.append('[v0]anull[m]')
fl.append(f"[m]atrim=0:{p['duration']:.3f},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad,atrim=0:{round(p['duration'] * 25) / 25:.3f}[a]")
cmd = ['ffmpeg', '-v', 'error', '-y']
for x in ins: cmd += ['-i', x]
subprocess.run(cmd + ['-filter_complex', ';'.join(fl), '-map', '[a]', '-ar', '48000', '-ac', '2', out], check=True)
