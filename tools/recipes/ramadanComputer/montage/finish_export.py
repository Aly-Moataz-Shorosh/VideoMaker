"""Finish an H.264 export that Premiere could not write to the end because the drive filled up.

Premiere encodes picture (.m4v) and sound (.aac) first, then writes the .mp4: index (moov) at the front, media after it.
On a full drive it stops WITHOUT a message, leaves a short .mp4 and deletes the .m4v / .aac. So, while it is still writing:
    mklink /H <keep>/v.m4v <export>.m4v     mklink /H <keep>/a.aac <export>.aac     (hard links cost no space)
Then this puts the media back exactly where Premiere's own index says. Nothing is encoded again.

    python finish_export.py header <short.mp4> <hdr.bin>          index of the short file, everything before the media
    python finish_export.py build  <hdr.bin> <v.m4v> <a.aac> <out.mp4>

Every picture and every sound packet must have exactly the size written in the index, or it stops.
(ffmpeg cannot do it safely: a raw .m4v has no times and its dts2pts filter mixes up frames at the scene cuts.)
"""
import mmap, os, struct, sys


def top(path):
    f = open(path, 'rb'); pos, size = 0, os.path.getsize(path)
    while pos < size:
        f.seek(pos); h = f.read(16); n, t = struct.unpack('>I4s', h[:8]); hd = 8
        if n == 1: n, hd = struct.unpack('>Q', h[8:16])[0], 16
        yield t, pos, hd, n
        pos += n


def boxes(b, s, e):
    while s < e:
        n, t = struct.unpack('>I4s', b[s:s + 8]); h = 8
        if n == 1: n, h = struct.unpack('>Q', b[s + 8:s + 16])[0], 16
        yield t, s + h, s + n
        s += n


def find(b, s, e, path):
    for t, a, z in boxes(b, s, e):
        if t == path[0]:
            return (a, z) if len(path) == 1 else find(b, a, z, path[1:])


def layout(b):
    """[(offset, 'vide'|'soun', first packet, how many)], {kind: sizes}"""
    chunks, sizes = [], {}
    for t, a, z in boxes(b, 8, len(b)):
        if t != b'trak': continue
        hd = find(b, a, z, [b'mdia', b'hdlr'])[0]; kind = b[hd + 8:hd + 12].decode()
        g = {k: x for k, x, _ in boxes(b, *find(b, a, z, [b'mdia', b'minf', b'stbl']))}
        p = g[b'stsz']; same, n = struct.unpack('>II', b[p + 4:p + 12])
        sizes[kind] = [same] * n if same else list(struct.unpack('>%dI' % n, b[p + 12:p + 12 + 4 * n]))
        wide = b'co64' in g; p = g[b'co64' if wide else b'stco']; c = struct.unpack('>I', b[p + 4:p + 8])[0]
        off = struct.unpack('>%d%s' % (c, 'Q' if wide else 'I'), b[p + 8:p + 8 + c * (8 if wide else 4)])
        p = g[b'stsc']; r = struct.unpack('>I', b[p + 4:p + 8])[0]
        runs = [struct.unpack('>III', b[p + 8 + 12 * i:p + 20 + 12 * i])[:2] for i in range(r)] + [(c + 1, 0)]
        at = 0
        for (first, per), (nxt, _) in zip(runs, runs[1:]):
            for i in range(first - 1, nxt - 1):
                chunks.append((off[i], kind, at, per)); at += per
        assert at == n, (kind, at, n)
    return sorted(chunks), sizes


def nals(m):
    """payload (start, end) of every NAL unit of a raw H.264 file"""
    z = len(m); p = m.find(b'\0\0\1')
    while p >= 0:
        s = p + 3; q = m.find(b'\0\0\1', s); e = z if q < 0 else q
        while m[e - 1] == 0: e -= 1
        yield s, e
        p = q


def pictures(path, sizes):
    f = open(path, 'rb'); m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); it = nals(m)
    for i, want in enumerate(sizes):
        out, have = [], 0
        while have < want:
            s, e = next(it); out += [struct.pack('>I', e - s), m[s:e]]; have += 4 + e - s
        if have != want: raise SystemExit(f'picture {i}: {have} bytes, the index says {want}')
        yield b''.join(out)
    if next(it, None): raise SystemExit('pictures left over in the .m4v')


def packets(path, sizes):
    d = open(path, 'rb').read(); p = 0
    for i, want in enumerate(sizes):
        assert d[p] == 0xFF and d[p + 1] & 0xF0 == 0xF0, ('sound', i)
        n = (d[p + 3] & 3) << 11 | d[p + 4] << 3 | d[p + 5] >> 5; h = 7 if d[p + 1] & 1 else 9
        if n - h != want: raise SystemExit(f'sound {i}: {n - h} bytes, the index says {want}')
        yield d[p + h:p + n]
        p += n
    if p != len(d): raise SystemExit('sound left over in the .aac')


def header(short, out):
    for t, pos, hd, n in top(short):
        if t == b'mdat':
            open(out, 'wb').write(open(short, 'rb').read(pos + hd))
            return print(f'index {pos + hd} bytes; the full file will be {pos + n} bytes')
    raise SystemExit('no media box: the index is not at the front of this file')


def build(hdr, m4v, aac, out):
    h = open(hdr, 'rb').read(); a = next(p for t, p, _, _ in top(hdr) if t == b'moov')
    n = struct.unpack('>I', h[a:a + 4])[0]; chunks, sizes = layout(h[a:a + n])
    total = next(p + n for t, p, _, n in top(hdr) if t == b'mdat')
    src = {'vide': pictures(m4v, sizes['vide']), 'soun': packets(aac, sizes['soun'])}; seen = {'vide': 0, 'soun': 0}
    with open(out, 'wb', 1 << 24) as f:
        f.write(h); pos = len(h)
        for off, kind, first, per in chunks:
            if off != pos or first != seen[kind]: raise SystemExit(f'gap in the index at {pos} (next piece at {off})')
            for _ in range(per):
                d = next(src[kind]); f.write(d); pos += len(d)
            seen[kind] += per
    for k in src:
        if next(src[k], None) is not None: raise SystemExit('packets left over: ' + k)
    print('pictures', seen['vide'], 'sound packets', seen['soun'], 'bytes', pos, 'as in the index' if pos == total else f'BUT the index says {total}')


if __name__ == '__main__':
    {'header': header, 'build': build}[sys.argv[1]](*sys.argv[2:])
