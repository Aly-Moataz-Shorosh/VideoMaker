"""Read (and ripple) a Premiere 2020 .prproj without Premiere: every track item with its real start / end / in-point / source.
P = Prj(file); P.tracks('Video') -> [[{id, s, e, i, name, path}, ...] per track] in ticks (T per second, F per 60 fps frame)."""
import re, gzip
T = 254016000000; F = T // 60
class Prj:
    def __init__(s, f, seq='ep01 ripple FINAL'):
        s.x = gzip.open(f, 'rt', encoding='utf8').read(); s.o = {}
        for m in re.finditer(r'\n\t<(\w+) Object(?:U)?ID="([^"]+)"[^>]*>.*?\n\t</\1>', s.x, re.S): s.o[m[2]] = (m[1], m[0])
        s.seq = next(v for t, v in s.o.values() if t == 'Sequence' and f'<Name>{seq}</Name>' in v)
        s.groups = re.findall(r'<Second ObjectRef="(\d+)"/>', re.search(r'<TrackGroups .*?</TrackGroups>', s.seq, re.S)[0])
    def group(s, kind): return next(g for g in s.groups if s.o[g][0] == kind + 'TrackGroup')
    def items(s, track):
        r = []
        for i in re.findall(r'<TrackItem Index="\d+" ObjectRef="(\d+)"', re.search(r'<ClipItems.*?</ClipItems>', s.o[track][1], re.S)[0]):
            v = s.o[i][1]; g = lambda k, z=v: int((re.search(rf'<{k}>(-?\d+)<', z) or [0, 0])[1]); sb = s.o[re.search(r'<SubClip ObjectRef="(\d+)"', v)[1]][1]
            c = s.o[re.search(r'<Clip ObjectRef="(\d+)"', sb)[1]][1]; r.append(dict(id=i, s=g('Start'), e=g('End'), i=g('InPoint', c), o=g('OutPoint', c), name=re.search(r'<Name>([^<]*)<', sb)[1], sub=sb))
        return r
    def track_ids(s, kind): return re.findall(r'<Track Index="\d+" ObjectURef="([^"]+)"', s.o[s.group(kind)][1])
    def tracks(s, kind): return [s.items(t) for t in s.track_ids(kind)]
