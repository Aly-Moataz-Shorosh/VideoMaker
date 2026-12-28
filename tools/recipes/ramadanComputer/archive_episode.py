"""After an episode is exported and uploaded: move everything that belongs ONLY to it to Aly's hard disk, keep on the PC what the next episodes need.
    python archive_episode.py 1 plan      what goes where, sizes (writes nothing)
    python archive_episode.py 1 copy [E]  copy to the disk, sha256 of every source while it is read; can be stopped and started again. With drive letters only the files of those drives:
                                          `copy E` and `copy GDC` at the same time = twice as fast (two different disks)
    python archive_episode.py 1 verify    read every copy back from the disk and compare
    python archive_episode.py 1 clean     take away from the PC only files whose copy was read back and is identical, and that did not change since
Rules: nothing is deleted without an identical copy. Links (junctions) are never followed: ram_bundle/public points at motion-library/public_ram.
Never touched: the exported video (Aly moves it himself after the upload), knowledge/ (copied only), games and other people's temp folders. Recipe: docs/49."""
import os, sys, json, hashlib, time, shutil, glob
V = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); NAME = '2026-12-07 youtube ramadanComputer'; P = os.path.join(V, 'projects', NAME)
HARD = os.environ.get('RAM_HARD', r'F:\_root\output\_claude\Aly Shorosh - Content Creator\automations\video-maker\projects' + '\\' + NAME)
N = int(sys.argv[1]); MODE = sys.argv[2] if len(sys.argv) > 2 else 'plan'; EP = f'ep{N}'; E2 = f'ep{N:02d}'; ONLY = sys.argv[3].upper() if len(sys.argv) > 3 else ''; LOG = os.path.join(HARD, f'manifest_{E2}{"_" + ONLY if ONLY else ""}.jsonl')      # copy E and copy GDC can run side by side: other disks
RAM = os.environ.get('RAM_TMP', 'G:/Temp/ram'); PUB = os.path.join(V, 'motion-library', 'public_ram')
# motion assets that EVERY episode uses: they stay on the PC (fonts, print textures, stones, wheel, outro games, one sample separator, free pictures of old machines)
STAY = ('fonts/', 'print/', 'tex/', 'logos/', 'sfx/', 'b3d/', 'gear/', 'desk/', 'desk_2/', 'cut/room_empty.jpg', 'vid/game_')
PRIVATE = ('pics/gp', 'pics/grandpa', 'pics/proof_', 'pics/game.png')      # family pictures were allowed for episode 1 only; the proofs belong to their episode
KEEP_WORK = ('clips/', 'snd/', 'vid/', 'ppl/', 'roto/', 'el/', 'el2/', 'b3d/', 'b3dtex/', 'tent/', 'pics/', 'mit/', 'hands/', 'game/')      # originals worth having again; the rest of the temp folder = junk drawer
def stays(r):
    if r.startswith(PRIVATE): return False
    return r.startswith(STAY) or r.startswith('pics/') or (r.startswith('ppl/') and r.count('/') == 1)
X = lambda p: '\\\\?\\' + os.path.abspath(p) if os.name == 'nt' and not p.startswith('\\\\?\\') else p
def walk(root):
    links = []
    for d, ds, fs in os.walk(X(root)):
        for q in list(ds):
            f = os.path.join(d, q)
            if os.path.islink(f) or os.path.isjunction(f): ds.remove(q); links.append(f)
            elif q.startswith('puppeteer_dev_chrome_profile'): ds.remove(q); TRASH.append(f)      # empty browser profiles of the renders: thousands of tiny files, worth nothing
        for f in fs: yield os.path.join(d, f), os.path.relpath(os.path.join(d, f), X(root)).replace('\\', '/')
    LINKS.extend(links)
LINKS, TRASH, TWIN = [], [], {}
def items():
    """(source, place on the hard disk, 'move' | 'copy' | 'drop'). drop = Claude's own temp and cache: never copied, deleted at clean (Aly 2026-12-28: «اي ملفات كلود رام كاش مش مستخدمة مش مهمة و مش مهم ننقلها ... امسحها»)"""
    I = []; twin = {}
    for s, r in walk(os.path.join(P, 'input', EP)):
        if r.startswith('montage_work/old_intro_renders/'): I.append((s, f'_temp/{E2}/' + r[13:], 'drop'))
        else: I.append((s, f'input/{EP}/' + r, 'move')); twin[(os.path.basename(s), os.path.getsize(s))] = f'input/{EP}/' + r
    out = os.path.join(P, 'output', E2)
    for s, r in walk(out): I.append((s, f'output/{E2}/' + r, 'copy' if r.endswith('.txt') or '_final' in r else 'move'))
    for s, r in walk(PUB):
        if not stays(r): I.append((s, 'motion_public/ram/' + r, 'move'))
    if os.path.isdir(RAM):
        for s, r in walk(RAM):
            n = os.path.getsize(s); same = twin.get((os.path.basename(s), n)) if n > 1e6 else None
            if same: TWIN[s] = same; I.append((s, f'_temp/{E2}/ram/' + r, 'drop'))      # the montage already has this very clip: clean compares the fingerprints first
            elif r.startswith(KEEP_WORK): I.append((s, f'work/{E2}_ram/' + r, 'move'))
            elif n < 2e6 and r.endswith(('.py', '.sh', '.json', '.json3')): I.append((s, f'work/{E2}_ram/scripts/' + r, 'move'))
            else: I.append((s, f'_temp/{E2}/ram/' + r, 'drop'))
    for s, r in walk(os.path.join(P, 'knowledge')): I.append((s, f'knowledge_نسخة_بعد_{E2}/' + r, 'copy'))
    for root, dst, only in EXTRA.get(N, []):
        if os.path.isfile(root): I.append((X(root), dst, 'drop')); continue
        for s, r in walk(root) if os.path.isdir(root) else ():
            if not only or only(r, s): I.append((s, dst + '/' + r, 'drop'))
    return I
C_ = 'C:/Users/alymo/AppData/Local/Temp/claude/s/'; big = lambda r, s: os.path.getsize(s) > 5e6
EXTRA = {1: [(C_ + '977591102753/scratchpad', '_temp/ep01/session_26-12', big), (C_ + '775713200618/scratchpad', '_temp/ep01/session_28-12', None), ('D:/Temp/ep01_look', '_temp/ep01/ep01_look', None), ('D:/Temp/thumb1', '_temp/ep01/thumbnail_work', None),
    ('D:/cta_grid.png', '_temp/مشاريع_قديمة/cta_grid.png', None), ('D:/ctat.png', '_temp/مشاريع_قديمة/ctat.png', None), ('D:/Temp', '_temp/مشاريع_قديمة/D_Temp', lambda r, s: not r.startswith(('TxGameDownload', 'ep01_look', 'thumb1')))]}
def load():
    D = {}
    for q in sorted(glob.glob(glob.escape(os.path.join(HARD, f'manifest_{E2}')) + '*.jsonl'), key=os.path.getmtime):
        for l in open(q, encoding='utf8'):
            try: j = json.loads(l)
            except ValueError: continue      # a line cut in half by a stop
            D.setdefault(j['to'], {}).update(j)
    return D
def note(f, **j): f.write(json.dumps(j, ensure_ascii=False) + '\n')
def sha(p, to=None):
    h = hashlib.sha256()
    with open(p, 'rb', 0) as f:
        o = open(to, 'wb', 0) if to else None
        while b := f.read(1 << 24):
            h.update(b)
            if o: o.write(b)
        if o:
            if o.tell() > 5e7: os.fsync(o.fileno())      # small files: the verify pass reads them back anyway, a flush for each one takes hours
            o.close()
    return h.hexdigest()
sys.stdout.reconfigure(encoding='utf-8'); T0 = time.time(); I = [q for q in items() if not ONLY or q[0].replace('\\\\?\\', '')[0].upper() in ONLY]; ALL = I; size = {s: os.path.getsize(s) for s, _, _ in I}; GB = 1e9; I = I if MODE == 'plan' else [q for q in I if q[2] != 'drop']
if len({d.lower() for _, d, _ in I}) != len(I): sys.exit('two files want the same place on the disk')
if MODE == 'plan':
    G = {}
    for s, d, k in I: q = '/'.join(d.split('/')[:3 if d.startswith(('_temp', 'input')) else 2]); q = q if q.count('/') < 2 or os.path.splitext(q)[1] == '' else q.rsplit('/', 1)[0]; g = G.setdefault((k, q), [0, 0]); g[0] += size[s]; g[1] += 1
    for (k, q), (b, n) in sorted(G.items(), key=lambda x: -x[1][0]): print(f'{b / GB:8.2f} GB {n:6d}  {k}  {q}')
    for k in ('move', 'copy', 'drop'): print(k, round(sum(size[s] for s, _, q in I if q == k) / GB, 1), 'GB', sum(q == k for _, _, q in I), 'files')
    st = [(s, r) for s, r in walk(PUB) if stays(r)]; print('motion assets that stay on the PC:', round(sum(os.path.getsize(s) for s, _ in st) / 1e6), 'MB in', len(st), 'files'); print('links, not followed:', len(LINKS), '| browser leftovers thrown away at clean:', len(TRASH))
if MODE == 'copy':
    os.makedirs(X(HARD), exist_ok=True); D = load(); done = 0; tot = sum(size[q[0]] for q in I); last = n_ = 0
    with open(LOG, 'a', encoding='utf8') as L:
        for s, d, k in sorted(I, key=lambda x: (x[2] != 'copy', x[1])):
            t = X(os.path.join(HARD, d.replace('/', os.sep))); st = os.stat(s); q = D.get(d)
            if not (q and q.get('sha') and q['size'] == st.st_size and q['mtime'] == st.st_mtime_ns and os.path.exists(t) and os.path.getsize(t) == st.st_size):
                os.makedirs(os.path.dirname(t), exist_ok=True); h = sha(s, t); os.utime(t, ns=(st.st_atime_ns, st.st_mtime_ns)); note(L, to=d, src=s, kind=k, size=st.st_size, mtime=st.st_mtime_ns, sha=h)
            done += st.st_size; n_ = n_ + 1
            if n_ % 200 == 0: L.flush()
            if done - last > 5e9: L.flush(); last = done; print(f'{done / GB:.0f} of {tot / GB:.0f} GB, {(time.time() - T0) / 60:.1f} min', flush=True)
    print('COPIED', len(I), 'files', round(tot / GB, 1), 'GB', round((time.time() - T0) / 60, 1), 'min')
if MODE == 'verify':
    D = load(); bad = 0; done = last = 0
    with open(LOG, 'a', encoding='utf8') as L:
        for s, d, k in I:
            q = D.get(d); t = X(os.path.join(HARD, d.replace('/', os.sep)))
            if not q: bad += 1; print('not copied:', d); continue
            if q.get('ok') != q['sha']:
                if os.path.exists(t) and sha(t) == q['sha']: note(L, to=d, ok=q['sha'])
                else: bad += 1; print('DIFFERENT:', d)
            done += q['size']
            if done - last > 5e9: last = done; print(f'{done / GB:.0f} GB read back, {(time.time() - T0) / 60:.1f} min', flush=True)
    print('VERIFIED', len(I) - bad, 'of', len(I), '| bad', bad, '|', round((time.time() - T0) / 60, 1), 'min')
if MODE == 'clean':
    D = load(); n = b = dn = db = 0; left = []; dirs = set()
    for s, d, k in I:
        if k != 'move': continue
        q = D.get(d); st = os.stat(s); t = X(os.path.join(HARD, d.replace('/', os.sep)))
        if q and q.get('ok') == q.get('sha') and q['size'] == st.st_size and q['mtime'] == st.st_mtime_ns and os.path.exists(t) and os.path.getsize(t) == st.st_size:
            try: os.chmod(s, 0o666); os.remove(s); n += 1; b += st.st_size; dirs.add(os.path.dirname(s))
            except OSError as e: left.append((d, str(e)[:80]))
        else: left.append((d, 'no identical copy'))
    OK = {q['ok'] for q in D.values() if q.get('ok') and q.get('ok') == q.get('sha')}
    if left: print('nothing is dropped while files are left behind')
    else:
        for s, d, k in ALL:
            if k != 'drop': continue
            if s in TWIN:
                q = D.get(d.replace(f'_temp/{E2}/ram/', f'work/{E2}_ram/')) or {}; h = q['sha'] if q.get('mtime') == os.stat(s).st_mtime_ns and q.get('size') == size[s] else sha(s)
                if h not in OK or D.get(TWIN[s], {}).get('ok') != h: left.append((d, 'looks like a montage clip but is not the same')); continue
            try: os.chmod(s, 0o666); os.remove(s); dn += 1; db += size[s]; dirs.add(os.path.dirname(s))
            except OSError as e: left.append((d, str(e)[:80]))
        print('temp deleted:', dn, 'files', round(db / GB, 1), 'GB')
    for l in LINKS:
        if l.startswith(X(RAM)) or 'thumb1' in l: os.rmdir(l)      # takes away the link itself, not what it points at
    for q in TRASH: shutil.rmtree(q, ignore_errors=True)
    for q in sorted(dirs | {os.path.dirname(t) for t in TRASH}, key=len, reverse=True):
        while len(q) > 12:
            try: os.rmdir(q)
            except OSError: break
            q = os.path.dirname(q)
    print('taken off the PC:', n, 'files', round(b / GB, 1), 'GB | still here:', len(left), left[:12])
