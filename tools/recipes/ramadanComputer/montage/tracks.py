"""Every clip of a Premiere project with the file behind it (read only).   from tracks import tracks; tracks(prproj) -> {'V1': [(start, end, in, name, file), ...], ..., 'A1': ...}   seconds of the timeline
python tracks.py <.prproj>   prints one line per track."""
import sys, gzip, collections, xml.etree.ElementTree as ET
T = 254016000000
def tracks(p):
    root = ET.fromstring(gzip.open(p).read()); O = {e.get('ObjectID'): e for e in root if e.get('ObjectID')}; U = {e.get('ObjectUID'): e for e in root if e.get('ObjectUID')}; out = collections.defaultdict(list)
    ref = lambda e: None if e is None else O.get(e.get('ObjectRef')) if e.get('ObjectRef') else U.get(e.get('ObjectURef'))
    for kind in ('Video', 'Audio'):
        for tr in [e for e in root if e.tag == kind + 'ClipTrack']:
            k = kind[0] + str(int(tr.findtext('.//Track/Index') or tr.findtext('.//Index') or 0) + 1)
            for it in tr.iter('TrackItem'):
                c = ref(it)
                if c is None or c.find('.//SubClip') is None: continue
                s = ref(c.find('.//SubClip')); cl = ref(s.find('Clip')); a, b = (int(c.findtext('.//TrackItem/' + q) or 0) / T for q in ('Start', 'End')); i = int(cl.findtext('.//InPoint') or 0) / T
                so = ref(cl.find('.//Source')); me = ref(so.find('.//Media')) if so is not None and so.find('.//Media') is not None else None; f = next((me.findtext(q) for q in ('ActualMediaFilePath', 'FilePath') if me is not None and me.findtext(q)), None)
                out[k].append((a, b, i, s.findtext('Name') or '?', f))
    return {k: sorted(v, key=lambda q: q[0]) for k, v in out.items()}
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for k, v in tracks(sys.argv[1]).items(): print(k, len(v), 'clips', round(v[0][0], 2), '->', round(v[-1][1], 2), sorted({(q[4] or '?').replace('\\', '/').split('/')[-1] for q in v})[:4])
