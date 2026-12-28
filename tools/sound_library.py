"""Sound library builder (Suno recordings -> one-shots + loop beds + index).

  python tools/sound_library.py hits  <raw.wav> <out_dir> <name> [--gap 0.08] [--floor 30] [--min 0.08]
  python tools/sound_library.py beds  <raw.wav> <out_dir> <name> [--len 20]
  python tools/sound_library.py peaks <raw.wav> <out_dir> <name> [--len 3] [--sep 4] [--top 20]
  python tools/sound_library.py label <dir>            # AST (AudioSet) labels -> labels.json
  python tools/sound_library.py index <library_root>   # index.json + المكتبة.html

hits: energy gate on a 10 ms RMS envelope; a hit = region above (noise floor + X dB) or (peak - floor dB),
      gaps < --gap merged, 15 ms pre-roll, tail until the level falls back, 8 ms fade in / 60 ms fade out,
      peak normalised to -1 dBFS. Slices shorter than 0.08 s or longer than 6 s are skipped.
beds: whole file normalised to -20 dB RMS + equal --len s pieces with 1 s crossfade loop (seamless).
"""
import json, sys, math
from pathlib import Path
import numpy as np
import soundfile as sf

sys.stdout.reconfigure(encoding='utf-8')
SR_OUT = 48000


def load(p):
    y, sr = sf.read(str(p), always_2d=True)
    return y.astype(np.float32), sr


def env_db(y, sr, win=0.01):
    m = np.abs(y).max(axis=1)
    n = int(sr * win)
    k = len(m) // n
    r = np.sqrt((m[:k * n].reshape(k, n) ** 2).mean(axis=1) + 1e-12)
    return 20 * np.log10(r + 1e-9), n


def norm_peak(x, db=-1.0):
    p = np.abs(x).max()
    return x if p < 1e-6 else x * (10 ** (db / 20) / p)


def fades(x, sr, fi=0.008, fo=0.06):
    a, b = int(sr * fi), int(sr * fo)
    x = x.copy()
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b and len(x) > b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    return x


def hits(raw, out, name, gap=0.08, floor=30.0, minlen=0.08, maxlen=6.0):
    y, sr = load(raw)
    e, n = env_db(y, sr)
    noise = np.percentile(e, 10)
    thr = max(noise + 12, e.max() - floor)
    on = e > thr
    # merge short gaps
    g = int(gap / 0.01)
    idx = np.flatnonzero(on)
    regs = []
    if len(idx):
        s = p = idx[0]
        for i in idx[1:]:
            if i - p > g:
                regs.append((s, p)); s = i
            p = i
        regs.append((s, p))
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    rel = noise + 6
    items = []
    for s, t in regs:
        # tail: extend while level stays above noise+6 dB (max 1.5 s)
        t2 = t
        while t2 + 1 < len(e) and e[t2 + 1] > rel and (t2 - t) < 150:
            t2 += 1
        a = max(0, s * n - int(0.015 * sr)); b = min(len(y), (t2 + 1) * n + int(0.03 * sr))
        d = (b - a) / sr
        if d < minlen or d > maxlen:
            continue
        x = fades(norm_peak(y[a:b]), sr)
        k = len(items) + 1
        f = out / f'{name}_{k:03d}.wav'
        sf.write(str(f), x, sr, subtype='PCM_16')
        items.append({'file': f.name, 'src_s': round(a / sr, 3), 'dur': round(d, 3), 'peak_db': round(float(e[s:t + 1].max()), 1)})
    json.dump({'source': str(raw), 'threshold_db': round(float(thr), 1), 'noise_db': round(float(noise), 1), 'items': items},
              open(out / f'{name}_slices.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{name}: {len(items)} hits (thr {thr:.1f} dB, noise {noise:.1f} dB)')


def beds(raw, out, name, length=20.0, xf=1.0):
    y, sr = load(raw)
    r = np.sqrt((y ** 2).mean()) + 1e-9
    y = y * (10 ** (-20 / 20) / r)
    if np.abs(y).max() > 0.98:
        y = y * (0.98 / np.abs(y).max())
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    sf.write(str(out / f'{name}_full.wav'), fades(y, sr, 0.5, 1.5), sr, subtype='PCM_16')
    L, X = int(length * sr), int(xf * sr)
    items = [{'file': f'{name}_full.wav', 'dur': round(len(y) / sr, 2)}]
    k = 0
    for a in range(int(2 * sr), len(y) - L - X, L):
        seg = y[a:a + L + X].copy()
        head, tail = seg[:X], seg[L:L + X]
        w = np.linspace(0, 1, X)[:, None]
        loop = seg[:L].copy()
        loop[:X] = tail * (1 - w) + head * w      # end flows into start = seamless loop
        k += 1
        f = f'{name}_loop{k:02d}.wav'
        sf.write(str(out / f), loop, sr, subtype='PCM_16')
        items.append({'file': f, 'src_s': round(a / sr, 2), 'dur': length, 'loop': True})
    json.dump({'source': str(raw), 'items': items}, open(out / f'{name}_slices.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(f'{name}: full + {k} loops of {length}s')


def peaks(raw, out, name, length=3.0, sep=4.0, top=20):
    """Continuous sounds (laughter, cheering): cut `length` s around the loudest moments, >= `sep` s apart."""
    y, sr = load(raw)
    e, n = env_db(y, sr)
    w = max(1, int(0.5 / 0.01))
    sm = np.convolve(e, np.ones(w) / w, mode='same')
    order = np.argsort(-sm)
    picked = []
    for i in order:
        if len(picked) >= top or sm[i] < np.percentile(sm, 50):
            break
        if all(abs(i - j) * 0.01 >= sep for j in picked):
            picked.append(i)
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    items = []
    for k, i in enumerate(sorted(picked), 1):
        a = max(0, int((i * 0.01 - 0.4 * length) * sr)); b = min(len(y), a + int(length * sr))
        x = fades(norm_peak(y[a:b]), sr, 0.05, 0.4)
        f = out / f'{name}_{k:03d}.wav'
        sf.write(str(f), x, sr, subtype='PCM_16')
        items.append({'file': f.name, 'src_s': round(a / sr, 2), 'dur': round((b - a) / sr, 2)})
    json.dump({'source': str(raw), 'items': items}, open(out / f'{name}_slices.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(f'{name}: {len(items)} peaks of {length}s')


SKIP = {'Speech', 'Silence', 'Inside, small room', 'Inside, large room or hall', 'Outside, urban or manmade',
        'Outside, rural or natural', 'Sound effect'}


def label(d):
    import torch, librosa
    from transformers import ASTForAudioClassification, AutoFeatureExtractor
    m = 'MIT/ast-finetuned-audioset-10-10-0.4593'
    fe = AutoFeatureExtractor.from_pretrained(m); net = ASTForAudioClassification.from_pretrained(m).eval()
    lab = net.config.id2label
    d = Path(d); res = {}
    files = sorted(f for f in d.glob('*.wav'))
    for i in range(0, len(files), 16):
        batch = files[i:i + 16]
        ys = [librosa.load(str(f), sr=16000, mono=True, duration=10)[0] for f in batch]
        x = fe(ys, sampling_rate=16000, return_tensors='pt')
        with torch.no_grad():
            pr = torch.sigmoid(net(**x).logits).numpy()
        for f, p in zip(batch, pr):
            top = [(lab[j], round(float(p[j]), 2)) for j in np.argsort(-p)[:10] if lab[j] not in SKIP][:4]
            res[f.name] = {'top': top, 'music': round(float(p[[k for k, v in lab.items() if v == 'Music'][0]]), 2)}
    json.dump(res, open(d / 'labels.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{d.name}: labelled {len(res)}')


CAT_AR = {'foley': 'أصوات صغيرة من صنعنا (حجر، ورق، تروس، خيط…)', 'elevenlabs': 'مشاهد كاملة من ElevenLabs (نول، قصر، ميزان…)', 
    'typing_keyboard': 'كيبورد بيكتب', 'rain_thunder': 'مطر ورعد', 'rain_city_street': 'مطر في شارع',
    'applause': 'تصفيق', 'laughter': 'ضحك جمهور', 'stadium_crowd': 'جمهور استاد (هتاف بس)', 'stadium_drums': 'طبول استاد (ألتراس)', 'night_countryside': 'ليل في الريف',
    'whoosh': 'ووش (حركة سريعة)', 'paper': 'ورق: تقليب وكرمشة وكتابة', 'footsteps': 'خطوات', 'ocean_waves': 'موج بحر',
    'kids_cheering': 'أطفال بيضحكوا ويهيّصوا', 'trailer_hits': 'ضربات تريلر', 'tech_blips': 'أصوات تقنية قصيرة',
    'hijaz_fx': 'مؤثرات شرقية', 'doc_fx': 'مؤثرات وثائقي', 'cartoon_fx': 'مؤثرات كرتون',
}
SUB_AR = {'bursts': 'دفعات قصيرة', 'shots': 'لقطات قصيرة', 'steps': 'خطوة خطوة', 'thunder': 'رعد لوحده', 'beds': 'خلفيات'}


def _dur(f):
    try:
        return round(sf.info(str(f)).duration, 2)
    except Exception:
        return None


def index(root):
    """index.json + المكتبة.html (RTL, one player per file, preload none)."""
    import html
    root = Path(root)
    lib = {'sfx': [], 'music': []}
    for c in sorted(p for p in (root / 'sfx').iterdir() if p.is_dir()):
        groups = []
        for d in [c] + sorted(p for p in c.iterdir() if p.is_dir()):
            lab = json.load(open(d / 'labels.json', encoding='utf-8')) if (d / 'labels.json').exists() else {}
            files = sorted(d.glob('*.wav'))
            if not files:
                continue
            groups.append({'dir': d.relative_to(root).as_posix(), 'name': SUB_AR.get(d.name, 'كامل + لوبات') if d != c else 'كامل + لوبات',
                           'files': [{'file': f.name, 'dur': _dur(f), 'label': (lab.get(f.name, {}).get('top') or [[None]])[0][0]} for f in files]})
        lib['sfx'].append({'cat': c.name, 'ar': CAT_AR.get(c.name, c.name), 'groups': groups,
                           'count': sum(len(g['files']) for g in groups)})
    mj = root / 'music' / 'music.json'
    if mj.exists():
        for code, m in json.load(open(mj, encoding='utf-8')).items():
            lib['music'].append({'code': code, **m})
    json.dump(lib, open(root / 'index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    e = html.escape
    n_sfx = sum(c['count'] for c in lib['sfx'])
    n_stem = sum(len(m['stems']) for m in lib['music'])
    css = """body{font-family:'Segoe UI',Tahoma,sans-serif;background:#12161c;color:#e8ecf1;margin:0;padding:32px 48px;line-height:1.6}
h1{margin:0 0 4px;font-size:30px}h2{margin:36px 0 12px;font-size:22px;color:#f2c14e;border-bottom:1px solid #2a323d;padding-bottom:6px}
.sub{color:#9aa6b2;margin-bottom:24px}.card{background:#1a2029;border:1px solid #2a323d;border-radius:12px;padding:14px 18px;margin:12px 0}
.card h3{margin:0 0 6px;font-size:18px}.meta{color:#9aa6b2;font-size:13px}details{margin:8px 0}summary{cursor:pointer;color:#8fc3ff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;margin-top:8px}
.it{background:#141a22;border-radius:8px;padding:6px 8px;font-size:12px;direction:ltr;text-align:left}
.it span{color:#9aa6b2}audio{width:100%;height:32px}.big audio{height:40px}
code{direction:ltr;unicode-bidi:isolate;background:#0d1117;padding:1px 6px;border-radius:4px;font-size:12px}"""
    out = [f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>مكتبة الأصوات</title><style>{css}</style></head><body>',
           '<h1>مكتبة الأصوات والموسيقى</h1>',
           f'<div class="sub">Suno (19 ديسمبر 2026) + ElevenLabs وأصوات من صنعنا (28 ديسمبر 2026). {len(lib["music"])} موسيقى (+ {n_stem} آلة لوحدها) و {n_sfx} صوت. '
           'كله ملكك وتقدر تستخدمه في الفيديوهات. الفولدر: <code>brand/sound-library</code></div>',
           '<h2>الموسيقى</h2>']
    for m in lib['music']:
        d = f"music/{m['folder']}"
        out.append(f'<div class="card big"><h3>{e(m["code"])} · {e(m["ar"])} <span class="meta" dir="ltr">({e(m["title"])}, {m["dur"]:.0f} s)</span></h3>'
                   f'<div class="meta">ينفع لـ: {e(m["use"])}</div><audio controls preload="none" src="{d}/{m["full"]}"></audio>')
        extra = [(c, f'{d}/{c}') for c in m['cuts']] + [(s, f'{d}/stems/{s}') for s in m['stems']]
        if extra:
            out.append(f'<details><summary>نسخ الريلز (30 و 60 ثانية) + الآلات لوحدها ({len(extra)})</summary><div class="grid">')
            for nm, src in extra:
                out.append(f'<div class="it">{e(nm)}<audio controls preload="none" src="{src}"></audio></div>')
            out.append('</div></details>')
        out.append('</div>')
    out.append('<h2>المؤثرات الصوتية</h2>')
    for c in lib['sfx']:
        out.append(f'<div class="card"><h3>{e(c["ar"])} <span class="meta">({c["count"]} ملف)</span></h3>')
        for g in c['groups']:
            out.append(f'<details><summary>{e(g["name"])} ({len(g["files"])})</summary><div class="grid">')
            for f in g['files']:
                lab = f' <span>{e(f["label"])}</span>' if f.get('label') else ''
                out.append(f'<div class="it">{e(f["file"])} · {f["dur"]} s{lab}<audio controls preload="none" src="{g["dir"]}/{f["file"]}"></audio></div>')
            out.append('</div></details>')
        out.append('</div>')
    out.append('</body></html>')
    (root / 'المكتبة.html').write_text('\n'.join(out), encoding='utf-8')
    print(f'index: {len(lib["music"])} music, {n_stem} stems, {n_sfx} sfx files')


if __name__ == '__main__':
    a = sys.argv[1:]
    opt = {a[i][2:]: float(a[i + 1]) for i in range(len(a)) if a[i].startswith('--')}
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or not a[i - 1].startswith('--'))]
    if pos[0] == 'hits':
        hits(pos[1], pos[2], pos[3], gap=opt.get('gap', 0.08), floor=opt.get('floor', 30), minlen=opt.get('min', 0.08))
    elif pos[0] == 'beds':
        beds(pos[1], pos[2], pos[3], length=opt.get('len', 20))
    elif pos[0] == 'peaks':
        peaks(pos[1], pos[2], pos[3], length=opt.get('len', 3.0), sep=opt.get('sep', 4.0), top=int(opt.get('top', 20)))
    elif pos[0] == 'label':
        label(pos[1])
    elif pos[0] == 'index':
        index(pos[1])
