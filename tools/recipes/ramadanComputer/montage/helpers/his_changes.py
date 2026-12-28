"""What HE changed by hand in the montage file since my last build (read only).  python his_changes.py <my last build .prproj> <his save .prproj>
Prints every clip that is new, gone, moved or trimmed, track by track, with minutes as Premiere shows them."""
import sys, gzip, collections, xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding='utf-8'); T = 254016000000
def load(p):
    root = ET.fromstring(gzip.open(p).read()); O = {e.get('ObjectID'): e for e in root if e.get('ObjectID')}; U = {e.get('ObjectUID'): e for e in root if e.get('ObjectUID')}; out = collections.defaultdict(list)
    ref = lambda e: None if e is None else O.get(e.get('ObjectRef')) if e.get('ObjectRef') else U.get(e.get('ObjectURef'))
    for kind in ('Video', 'Audio'):
        for tr in [e for e in root if e.tag == kind + 'ClipTrack']:
            idx = tr.findtext('.//Track/Index') or tr.findtext('.//Index') or '0'
            for it in tr.iter('TrackItem'):
                c = ref(it)
                if c is None or c.find('.//SubClip') is None: continue
                s = ref(c.find('.//SubClip')); cl = ref(s.find('Clip')); n = s.findtext('Name') or '?'; a, b = (int(c.findtext('.//TrackItem/' + k) or 0) / T for k in ('Start', 'End')); i = int(cl.findtext('.//InPoint') or 0) / T if cl is not None else 0
                out[kind[0] + str(int(idx) + 1)].append((round(a, 2), round(b, 2), round(i, 2), n))
    return out
A, B = load(sys.argv[1]), load(sys.argv[2]); mm = lambda s: f'{int(s) // 60}:{s % 60:05.2f}'; print('clips', sum(map(len, A.values())), '->', sum(map(len, B.values())))
for k in sorted(set(A) | set(B)):
    a, b = collections.Counter(A[k]), collections.Counter(B[k]); gone, new = sorted((a - b).elements()), sorted((b - a).elements())
    if gone or new:
        print('==', k)
        for q in gone: print('   was ', mm(q[0]), '->', mm(q[1]), f'from {q[2]} s', q[3])
        for q in new: print('   now ', mm(q[0]), '->', mm(q[1]), f'from {q[2]} s', q[3])
