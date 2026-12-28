"""Second round on HIS OWN saved file (he cuts, moves and trims in Premiere himself: S121 S122 S128 ...). His cuts, his moves and his markers stay exactly as he left them.
python edit_ep1.py <his saved .prproj> <new .prproj>      reads REPLACE (same place, same length, new picture / sound) and NEW (clips that go out, clips that come in) from round2.py
New files go to montage_media/r2 under new paths, so Premiere never plays an old cached sound, and the old project file still works."""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from ep import EP
import sys, os, re, json, gzip, shutil, subprocess, uuid, hashlib, soundfile as sf
H_ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(H_ + '/../../../..'); sys.path[:0] = [H_, V + '/tools']; sys.stdout.reconfigure(encoding='utf-8')
from premiere_layers import build; from round2 import SUB, OUT_, IN_
E = os.path.join(V, 'projects', '2026-12-07 youtube ramadanComputer', 'input', EP); M = os.path.join(E, 'montage_media'); R2 = os.path.join(M, SUB); T = 254016000000; F60 = T // 60; CL, SN = 'G:/Temp/ram/clips/', 'G:/Temp/ram/snd/'; SRC, DST = map(os.path.abspath, sys.argv[1:3]); os.makedirs(R2, exist_ok=True)
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest(); h0 = sha(SRC)
def objects(x): P = [(m.start(), m[1], m[2]) for m in re.finditer(r'\n\t<(\w+) Object(?:U)?ID="([^"]+)"', x)]; E_ = [p[0] for p in P[1:]] + [x.rindex('\n</PremiereData>')]; return {p[2]: (p[1], x[p[0]:e]) for p, e in zip(P, E_)}
def put(s, d):
    if not os.path.exists(d) or os.path.getmtime(d) < os.path.getmtime(s) or os.path.getsize(d) != os.path.getsize(s): shutil.copy2(s, d)
    return d
def frames(f): j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames,r_frame_rate,width,height', '-of', 'json', f], capture_output=True, text=True).stdout)['streams'][0]; assert j['r_frame_rate'] == '30/1' and (j['width'], j['height']) == (1920, 1080), f; return int(j['nb_frames'])
comp = lambda nm: 'i-' + nm[5:] if nm[:5] == 'idea_' else {EP + '_intro': 'r-intro', EP + '_outro': 'r-outro'}.get(nm, nm)
LOG = []
def prepare(x):
    O = objects(x); name = {i: re.search(r'<Name>([^<]*)</Name>', o)[1] for i, (k, o) in O.items() if k == 'SubClip' and '<Name>' in o}; gone = set()
    for i, (k, o) in O.items():      # 1. the clips that leave the timeline
        if k in ('VideoClipTrackItem', 'AudioClipTrackItem'):
            s = re.search(r'<SubClip ObjectRef="(\d+)"', o)
            if s and os.path.splitext(name.get(s[1], ''))[0] in OUT_: gone.add(i)
    lk = {i for i, (k, o) in O.items() if k == 'Link' and set(re.findall(r'<TrackItem Index="\d+" ObjectRef="(\d+)"', o)) & gone}
    def drop(block, bad, tag):
        refs = [r for r in re.findall(r'<%s Index="\d+" ObjectRef="(\d+)"/>' % tag, block) if r not in bad]; return refs
    for i, (k, o) in O.items():
        if k in ('VideoClipTrack', 'AudioClipTrack') and any(f'ObjectRef="{g}"' in o for g in gone):
            b = re.search(r'<TrackItems Version="1">.*?</TrackItems>', o, re.S)[0]; n = o.replace(b, '<TrackItems Version="1">' + ''.join(f'<TrackItem Index="{q}" ObjectRef="{r}"/>' for q, r in enumerate(drop(b, gone, 'TrackItem'))) + '</TrackItems>'); assert x.count(o) == 1; x = x.replace(o, n)
        if k == 'Sequence' and any(f'ObjectRef="{g}"' in o for g in lk):
            b = re.search(r'<Links Version="1">.*?</Links>', o, re.S)[0]; n = o.replace(b, '<Links Version="1">' + ''.join(f'<Link Index="{q}" ObjectRef="{r}"/>' for q, r in enumerate(drop(b, lk, 'Link'))) + '</Links>'); assert x.count(o) == 1; x = x.replace(o, n)
    for i in gone | lk: x = x.replace(O[i][1], '')
    left = len(re.findall(r'ObjectRef="(?:%s)"' % '|'.join(gone | lk), x)) if gone else 0; LOG.append(f'{len(gone)} old items out, {len(lk)} links, references left to them {left}'); O = objects(x); n = 0
    for i, (k, o) in O.items():      # 2. same clip, same place, new file: only the file behind it changes
        if k != 'Media': continue
        p = re.search(r'<FilePath>([^<]*)</FilePath>', o); t = re.search(r'<Title>([^<]*)</Title>', o)
        if not p or 'montage_media' not in p[1] or not t: continue
        nm, ex = os.path.splitext(t[1]); c = comp(nm)
        if nm in OUT_ or ex not in ('.mov', '.wav'): continue
        s = (CL if ex == '.mov' else SN) + c + ex
        if not os.path.exists(s): LOG.append('no new file for ' + t[1]); continue
        old = os.path.join(M, t[1]) if SUB not in p[1] else p[1]
        if os.path.exists(old) and os.path.getsize(old) == os.path.getsize(s) and (ex == '.mov' or sha(old) == sha(s)): continue      # a picture that was rendered again never has the same size to the byte
        d = put(s, os.path.join(R2, t[1])); st = re.search(r'<(?:Video|Audio)Stream ObjectRef="(\d+)"', o)[1]; so = O[st][1]; D = int(re.search(r'<Duration>(\d+)</Duration>', so)[1]); have = frames(d) * (T // 30) if ex == '.mov' else sf.info(d).frames * (T // 48000)
        assert abs(have - D) <= T // 25, (t[1], 'length changed', have / T, D / T)
        q = o.replace(p[1], d); rel = re.search(r'<RelativePath>([^<]*)</RelativePath>', q); q = q.replace(rel[1], '.\\montage_media\\' + SUB + '\\' + t[1]) if rel else q
        q = re.sub(r'\s*<ModificationState .*?</ModificationState>', '', q, flags=re.S); q = re.sub(r'\s*<ContentAndMetadataState>[^<]*</ContentAndMetadataState>', '', q); q = re.sub(r'<FileKey>[^<]*</FileKey>', f'<FileKey>{uuid.uuid4()}</FileKey>', q); x = x.replace(o, q); r = re.sub(r'\s*<(ConformedAudioPath|PeakFilePath)>[^<]*</\1>', '', so); x = x.replace(so, r); n += 1
    LOG.append(f'{n} files behind clips changed'); return x
def where():      # his cut second -> second in HIS file, through the source second of his own camera clips
    x = gzip.decompress(open(SRC, 'rb').read()).decode('utf8'); O = objects(x); TL = json.load(open(E + '/montage_work/ex/tl.json')); V1 = []
    tr = [i for i, (k, o) in O.items() if k == 'VideoClipTrack' and re.search(r'<Index>0</Index>', o)] or [i for i, (k, o) in O.items() if k == 'VideoClipTrack' and '<Index>' not in o]
    for i in tr:
        for r in re.findall(r'<TrackItem Index="\d+" ObjectRef="(\d+)"', O[i][1]):
            o = O[r][1]; s = re.search(r'<SubClip ObjectRef="(\d+)"', o); c = O[re.search(r'<Clip ObjectRef="(\d+)"', O[s[1]][1])[1]][1]; g = lambda t, z: int((re.search(r'<%s>(\d+)</%s>' % (t, t), z) or [0, 0])[1]); V1.append((g('Start', o), g('End', o), g('InPoint', c), O[s[1]][1]))
    V1 = [v for v in V1 if '20261226_180219' in v[3]]
    def f(h):
        a, b, s = next(q for q in TL if q[0] <= h < q[1]); src = (s + h - a) * T; k = next(v for v in V1 if v[2] <= src < v[2] + v[1] - v[0]); return round((k[0] + src - k[2]) / F60)
    return f
if __name__ == '__main__':
    at = where(); L = []; TR = {2: (4, 2), 3: (5, 3)}
    for c, nm, h, k in IN_:
        v = put(CL + c + '.mov', os.path.join(R2, nm + '.mov')); w = put(SN + c + '.wav', os.path.join(R2, nm + '.wav')); n = frames(v); i = sf.info(w); a = at(h) if h >= 0 else round(-h * 60); print(f'{nm}: {a // 3600}:{a / 60 % 60:05.2f} -> {(a + 2 * n) // 3600}:{(a + 2 * n) / 60 % 60:05.2f}')
        L.append({'track': k, 'at': a, 'video': v, 'v': {'w': 1920, 'h': 1080, 'tpf': T // 30, 'frames': n, 'tcf': 104}, 'sound': w, 'a': {'rate': 48000, 'samples': min(i.frames, n * 1600)}})
    if os.path.exists(DST): os.remove(DST)
    print('new objects', build(SRC, DST, 'ep01 ripple FINAL', L, into=TR, prepare=prepare)); [print(l) for l in LOG]; assert sha(SRC) == h0
    y = gzip.decompress(open(DST, 'rb').read()).decode('utf8'); Y = objects(y); rows = {}      # rows.json = what stands where now (where.py, review_sheet.py, the checks)
    for i, (k, o) in Y.items():
        if k == 'VideoClipTrackItem':
            sc = re.search(r'<SubClip ObjectRef="(\d+)"', o); nm = re.search(r'<Name>([^<]*)</Name>', Y[sc[1]][1]) if sc else None
            if nm and nm[1].endswith('.mov'): nm = nm[1][:-4]; a = int((re.search(r'<Start>(\d+)<', o) or [0, 0])[1]) // F60; b = int(re.search(r'<End>(\d+)<', o)[1]) // F60; c = {'m61_side': 'm61'}.get(nm, comp(nm)); q = rows.get(nm); rows[nm] = [min(a, q[0]), max(b, q[1]), nm, 'idea' if nm[:5] == 'idea_' else 2, c] if q else [a, b, nm, 'idea' if nm[:5] == 'idea_' else 2, c]
    [json.dump(sorted(rows.values()), open(p, 'w')) for p in ('G:/Temp/ram/rows.json', os.path.join(E, 'montage_work', 'src', 'rows.json'))]; print(len(rows), 'scenes in rows.json')
    ids = set(re.findall(r'Object(?:U)?ID="([^"]+)"', y)); print('broken references', len([r for r in re.findall(r'Object(?:U)?Ref="([^"]+)"', y) if r not in ids])); print('missing files', [p for p in set(re.findall(r'<FilePath>([A-Z]:[^<]+)</FilePath>', y)) if not os.path.exists(p.replace('&amp;', '&'))])
