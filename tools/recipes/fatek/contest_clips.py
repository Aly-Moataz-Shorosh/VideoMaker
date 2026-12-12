"""Clips of contest-winning films for the news show (Aly 2026-12-12, ep03: «مقطع فيديو من كل فيديو كسب + QR + البلد»).

  python tools/recipes/fatek/contest_clips.py <winners.json> <out dir> [--len 6] [--only 2,5]

winners.json = list of {n, title, url, hls (folder holding index.m3u8)} or {n, title, url, m3u8 (full master URL)}.
Lesson: the platform's card preview is only the film's FIRST 15 s (titles) -> not a good clip.
Clip choice without looking at frames:
  1. read the 480p stream once (nothing saved): scene-change times (select='gt(scene,0.3)') + black frames
  2. window of --len seconds inside 15 %..85 % of the film with the MOST shot changes and no black frame
     (= the busiest moment, away from titles and credits)
  3. cut that window from the highest variant up to --max-h (default 1080; some films stop at 720p / 2.33:1).
     The streams are fMP4 HLS: ffmpeg -ss on the playlist reads from the film start (4K = minutes per clip),
     so only the init + the few .m4s segments around the window are fetched with curl and joined locally.
Writes <out>/NN_clip.mp4, <out>/NN_qr.png (QR to the film page) and <out>/clips.json. Aly reviews the clips.
"""
import argparse, json, os, re, subprocess, urllib.parse

import qrcode


def master_variants(hls, master='index.m3u8'):
    txt = subprocess.check_output(['curl', '-s', '--max-time', '30', hls + master], text=True, encoding='utf-8', errors='replace')  # urllib gets 403 (bot check)
    out = []
    for m in re.finditer(r'RESOLUTION=(\d+)x(\d+)[^\n]*\n([^\n]+\.m3u8)', txt):
        out.append((int(m.group(1)) * int(m.group(2)), int(m.group(1)), int(m.group(2)), m.group(3).strip()))
    return sorted(out)


def default_audio(hls, master):
    """Some films keep the sound in a separate rendition (#EXT-X-MEDIA TYPE=AUDIO, DEFAULT=YES = the original language; the others are
    Higgsfield's dubbed versions). Returns its playlist URL or None (sound inside the video variant)."""
    txt = subprocess.check_output(['curl', '-s', '--max-time', '30', hls + master], text=True, encoding='utf-8', errors='replace')
    for l in txt.splitlines():
        if l.startswith('#EXT-X-MEDIA:TYPE=AUDIO') and 'DEFAULT=YES' in l:
            return urllib.parse.urljoin(hls + master, re.search(r'URI="([^"]+)"', l).group(1))
    return None


def add_audio(clip, aurl, t, L):
    """Fetch the sound of [t, t+L] from the audio rendition and mux it under the clip (picture copied, not re-encoded)."""
    apart = clip + '.a.part'
    t_file = fetch_window(aurl, t, t + L, apart)
    tmp = clip + '.mux.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', clip, '-ss', f'{t - t_file:.3f}', '-i', apart, '-t', f'{L:.3f}', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', tmp], check=True)
    os.replace(tmp, clip); os.remove(apart)


def analyse(url):
    cmd = ['ffmpeg', '-v', 'info', '-i', url, '-an', '-vf', "select='gt(scene,0.3)',showinfo,blackdetect=d=0.2:pix_th=0.08",
           '-f', 'null', '-']
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', p.stderr)]
    blacks = [(float(a), float(b)) for a, b in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', p.stderr)]
    return cuts, blacks


def fetch_window(variant_url, t0, t1, dst):
    """init + the segments covering [t0, t1] -> one local mp4. Returns the film time where that file starts."""
    base = variant_url.rsplit('/', 1)[0] + '/'
    pl = subprocess.check_output(['curl', '-s', '--max-time', '30', variant_url], text=True, encoding='utf-8', errors='replace')
    m = re.search(r'#EXT-X-MAP:URI="([^"]+)"', pl); init = m.group(1) if m else None
    segs, t = [], 0.0
    for d, name in re.findall(r'#EXTINF:([\d.]+),\s*\n([^\n#]+)', pl):
        d = float(d)
        if t + d > t0 and t < t1:
            segs.append((t, name.strip()))
        t += d
    with open(dst, 'wb') as f:
        for name in ([init] if init else []) + [n for _, n in segs]:
            f.write(subprocess.check_output(['curl', '-s', '--fail', '--max-time', '120', base + name]))
    return segs[0][0]


def best_window(dur, cuts, blacks, L):
    lo, hi = dur * 0.15, dur * 0.85 - L
    best, t = None, lo
    while t <= hi:
        if not any(a < t + L and b > t for a, b in blacks):
            n = sum(1 for c in cuts if t <= c < t + L)
            if best is None or n > best[0]:
                best = (n, t)
        t += 0.5
    if best is None:
        best = (0, dur * 0.4)
    n, t = best
    # start just after a cut if one is close, so the clip opens on a clean shot
    after = [c for c in cuts if t - 1.0 <= c <= t + 1.0]
    if after:
        t = after[0] + 0.05
    return round(t, 3), n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--len', type=float, default=6.0)
    ap.add_argument('--only', default='')
    ap.add_argument('--max-h', type=int, default=1080)
    ap.add_argument('--audio-only', action='store_true', help='keep the cut clips (same window from clips.json), only add the separate sound track')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    W = json.load(open(a.src, encoding='utf-8'))
    only = {int(x) for x in a.only.split(',') if x}
    rp = os.path.join(a.out, 'clips.json')
    res = {r['n']: r for r in (json.load(open(rp, encoding='utf-8')) if os.path.exists(rp) else [])}
    for w in W:
        if only and w['n'] not in only:
            continue
        nn = f"{w['n']:02d}"
        if 'm3u8' in w and 'hls' not in w:                                # festival pages give the full master URL (index.m3u8 or index_tracks_r1.m3u8)
            w['hls'], w['master'] = w['m3u8'].rsplit('/', 1)[0] + '/', w['m3u8'].rsplit('/', 1)[1]
        aurl = default_audio(w['hls'], w.get('master', 'index.m3u8'))
        clip = os.path.join(a.out, f'{nn}_clip.mp4')
        if a.audio_only:
            if aurl and w['n'] in res:
                add_audio(clip, aurl, res[w['n']]['start'], res[w['n']]['len']); print(nn, 'sound added', flush=True)
            continue
        var = master_variants(w['hls'], w.get('master', 'index.m3u8'))
        small = next(v for v in var if v[2] >= 400)
        top = [v for v in var if v[2] <= a.max_h][-1]
        dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                             w['hls'] + small[3]]))
        cuts, blacks = analyse(w['hls'] + small[3])
        t, n = best_window(dur, cuts, blacks, a.len)
        clip = os.path.join(a.out, f'{nn}_clip.mp4')
        part = clip + '.part.mp4'
        t_file = fetch_window(w['hls'] + top[3], t, t + a.len, part)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t - t_file:.3f}', '-i', part, '-t', f'{a.len:.3f}',
                        '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', clip], check=True)
        os.remove(part)   # temp segment join (not a deliverable)
        if aurl: add_audio(clip, aurl, t, a.len)                          # Aly 2026-12-12: «مفيش اصوات ليه في كذا فيلم»
        qrcode.make(w['url'], border=2).save(os.path.join(a.out, f'{nn}_qr.png'))
        r = dict(n=w['n'], title=w['title'], film_dur=round(dur, 1), start=t, len=a.len, shots_in_clip=n + 1,
                 size=f'{top[1]}x{top[2]}', cuts_total=len(cuts))
        print(r, flush=True)
        res[w['n']] = r
        json.dump([res[k] for k in sorted(res)], open(rp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
