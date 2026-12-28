"""Open gaps in a Premiere 2020 project the way his Track Select Forward tool does: everything after a point, on EVERY track, and the markers, moves right by the same amount. No frame of his is ever removed.
ripple(src, dst, [(frame, length, name), ...], add_markers=[(frame, name)])   frames = 60 fps, in the ORIGINAL time; a point inside a clip splits it there (both halves keep their own frames of the recording).
new_time(frame, gaps) -> where an original frame stands afterwards (a point exactly on a gap = after the gap).   prove(src, dst, gaps) = the check that nothing was lost."""
import re, gzip, uuid, json, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from prj import Prj, T, F
def new_time(f, gaps, at_gap_stays=False): return f + sum(L for t, L, *_ in gaps if (t < f or (t == f and not at_gap_stays)))
def ripple(src, dst, gaps, add_markers=()):
    P = Prj(src); x = P.x; O = P.o; n = [max(int(m) for m in re.findall(r'ObjectID="(\d+)"', x))]; new = []; gaps = sorted(gaps); edit = {}
    def nid(): n[0] += 1; return str(n[0])
    cur = lambda i: edit.get(i, O[i][1])
    owned = lambda t: t not in ('MasterClip', 'Media', 'Markers', 'VideoMediaSource', 'AudioMediaSource')
    def clone(i, seen):
        if i in seen: return seen[i]
        if not owned(O[i][0]): return i
        me = seen[i] = nid(); v = re.sub(r'ObjectID="\d+"', f'ObjectID="{me}"', cur(i), 1); v = re.sub(r'ObjectRef="(\d+)"', lambda m: f'ObjectRef="{clone(m[1], seen)}"', v)
        v = re.sub(r'<ClipID>[^<]*', lambda m: '<ClipID>' + str(uuid.uuid4()), v); v = re.sub(r'<ID>[0-9a-f-]{36}', lambda m: '<ID>' + str(uuid.uuid4()), v); O[me] = (O[i][0], v); new.append(me); return me
    setv = lambda v, k, q: re.sub(rf'<{k}>-?\d+<', f'<{k}>{q}<', v, 1) if re.search(rf'<{k}>-?\d+<', v) else None
    clip_of = lambda it: re.search(r'<Clip ObjectRef="(\d+)"', cur(re.search(r'<SubClip ObjectRef="(\d+)"', cur(it))[1]))[1]
    halves = {}; splits = 0
    for kind in ('Video', 'Audio'):
        for tr in P.track_ids(kind):
            out = []; 
            for q in P.items(tr):
                parts = [(q['id'], q['s'], q['e'], q['i'])]
                for t, L, *_ in gaps:
                    a, s, e, i = parts[-1]; t *= F
                    if s < t < e:
                        b = clone(a, {}); parts[-1] = (a, s, t, i); parts.append((b, t, e, i + t - s)); splits += 1; halves.setdefault(q['id'], []).append((t, b))
                for a, s, e, i in parts:
                    d = sum(L for t, L, *_ in gaps if t * F <= s) * F; v = cur(a)
                    v2 = setv(v, 'Start', s + d) if '<Start>' in v else (v if s + d == 0 else v.replace('<End>', f'<Start>{s + d}</Start><End>', 1)); v2 = setv(v2, 'End', e + d)
                    c = clip_of(a); w = cur(c)
                    if len(parts) > 1: w = setv(w, 'InPoint', i) or w.replace('<OutPoint>', f'<InPoint>{i}</InPoint><OutPoint>', 1); w = setv(w, 'OutPoint', i + e - s); assert w
                    for k, z in ((a, v2), (c, w)):
                        if k in new: O[k] = (O[k][0], z)
                        else: edit[k] = z
                    out.append(a)
            v = cur(tr); old = re.search(r'<ClipItems.*?</ClipItems>', v, re.S)[0]; body = ''.join(f'<TrackItem Index="{k}" ObjectRef="{r}"/>' for k, r in enumerate(out))
            if out: edit[tr] = v.replace(old, re.sub(r'<TrackItems Version="1">.*?</TrackItems>', lambda m: f'<TrackItems Version="1">{body}</TrackItems>', old, 1, re.S))
    sq = next(k for k, (t, v) in O.items() if v == P.seq); links = re.findall(r'<Link Index="\d+" ObjectRef="(\d+)"', P.seq); add = []
    for l in links:                                   # the right halves of a split clip stay linked picture + sound
        its = re.findall(r'<TrackItem Index="\d+" ObjectRef="(\d+)"', cur(l)); by = {}
        for i in its:
            for t, b in halves.get(i, []): by.setdefault(t, []).append(b)
        for t, bs in by.items():
            me = nid(); O[me] = ('Link', '\n\t' + f'<Link ObjectID="{me}" ClassID="149d4ea5-a7d4-4b34-9bb7-16d783904bf2" Version="1"><TrackItemGroup Version="1"><TrackItems Version="1">' + ''.join(f'<TrackItem Index="{k}" ObjectRef="{b}"/>' for k, b in enumerate(bs)) + '</TrackItems></TrackItemGroup></Link>'); new.append(me); add.append(me)
    if add: edit[sq] = P.seq.replace('</Links>', ''.join(f'<Link Index="{len(links) + k}" ObjectRef="{a}"/>' for k, a in enumerate(add)) + '</Links>', 1)
    mk = [k for k, (t, v) in O.items() if t == 'Marker' and 'DVAMarker' in v]; moved = 0
    for k in mk:
        def sh(m): f = int(m[2]) / F; g = sum(L for t, L, *_ in gaps if t <= f + .01); return f'{m[1]}{int(m[2]) + round(g * F)}'
        v = cur(k); w = re.sub(r'(mStartTime(?:"|&quot;):\{(?:"|&quot;)ticks(?:"|&quot;):)(\d+)', sh, v); moved += v != w; edit[k] = w
    if add_markers:
        own = next(k for k, (t, v) in O.items() if t == 'Markers' and f'ObjectRef="{mk[0]}"' in v); v = cur(own); c = len(re.findall(r'ObjectRef="\d+"', v)); one = re.search(r'\s*<(\w+) Index="\d+" ObjectRef="%s"\s*/>' % mk[0], v) or re.search(r'\s*<(\w+)[^>]*ObjectRef="%s"\s*/>' % mk[0], v)
        ins = ''
        for f, name in add_markers:                   # stays at the START of its gap
            me = nid(); O[me] = ('Marker', re.sub(r'<DVAMarker>.*?</DVAMarker>', lambda m: '<DVAMarker>' + html.escape(json.dumps({'DVAMarker': {'mMarkerID': str(uuid.uuid4()), 'mName': name, 'mStartTime': {'ticks': (f + sum(L for t, L, *_ in gaps if t < f)) * F}, 'mType': 'Comment'}}, ensure_ascii=False, separators=(',', ':')), quote=False) + '</DVAMarker>', re.sub(r'ObjectID="\d+"', f'ObjectID="{me}"', O[mk[0]][1], 1), 1, re.S)); new.append(me)
            ins += re.sub(r'Index="\d+"', f'Index="{c}"', one[0].replace(f'"{mk[0]}"', f'"{me}"')); c += 1
        last = v.rindex(re.findall(r'<%s [^>]*/>' % one[1], v)[-1]); z = last + len(re.findall(r'<%s [^>]*/>' % one[1], v)[-1]); edit[own] = v[:z] + ins + v[z:]
    orig = {k: v for k, (t, v) in Prj(src).o.items()}
    x = re.sub(r'\n\t<(\w+) Object(?:U)?ID="([^"]+)"[^>]*>.*?\n\t</\1>', lambda m: edit.get(m[2], m[0]) if m[0] == orig.get(m[2]) else m[0], x, flags=re.S)
    x = x.replace('\n</PremiereData>', ''.join('\n\t' + O[k][1].strip() for k in new) + '\n</PremiereData>', 1)
    import xml.etree.ElementTree as ET; ET.fromstring(x); open(dst, 'wb').write(gzip.compress(x.encode('utf8'))); return dict(splits=splits, markers_moved=moved, new_objects=len(new), links=len(add))
def prove(src, dst, gaps, tracks=(('Video', 2), ('Audio', 2))):
    a, b = Prj(src), Prj(dst); ok = True; gaps = sorted(gaps)
    for kind, k in tracks:
        for n in range(k):
            A, B = a.tracks(kind)[n], b.tracks(kind)[n]; want = []
            for q in A:                               # every frame of his: (new timeline frame, frame of the recording)
                cuts = [q['s']] + [t * F for t, *_ in gaps if q['s'] < t * F < q['e']] + [q['e']]
                for s, e in zip(cuts, cuts[1:]): d = sum(L for t, L, *_ in gaps if t * F <= s) * F; want.append((s + d, e + d, q['i'] + s - q['s'], q['name']))
            got = [(q['s'], q['e'], q['i'], q['name']) for q in B]; same = want == got; dur = sum(e - s for s, e, *_ in got) == sum(q['e'] - q['s'] for q in A); over = [1 for p, q in zip(got, got[1:]) if q[0] < p[1]]
            out_ok = all(q['o'] - q['i'] == q['e'] - q['s'] for q in B); ok &= same and dur and not over and out_ok; print(kind, n + 1, 'clips', len(A), '->', len(B), '| every frame of his is there:', same, '| same total length:', dur, '| overlaps:', len(over), '| in/out fit:', out_ok)
    v = b.tracks('Video')[0]; e = sorted((round(q['s'] / F), round(q['e'] / F)) for q in v); holes = [(p[1], q[0] - p[1]) for p, q in zip(e, e[1:]) if q[0] > p[1]]; want = [(new_time(t, gaps, True), L) for t, L, *_ in gaps if t * F < max(q['e'] for q in a.tracks('Video')[0])]
    h0 = [(p['e'], q['s']) for p, q in zip(a.tracks('Video')[0], a.tracks('Video')[0][1:]) if q['s'] > p['e']]; print('gaps in the picture track', holes, 'expected', want, 'gaps before', len(h0)); ok &= len(holes) == len(want) + len(h0)
    return ok
