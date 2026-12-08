"""Free voice (edge-tts, Aly 2026-12-08 picked «صوت مجاني دلوقتي») + REAL simulation data -> props for comp `cfs-explainer`.
- ML data is real: sklearn's 8x8 handwritten digits, a small MLP trained on 70%, tested on the rest (accuracy printed + said).
- Learning curve: real gradient descent on a line fit. Convolution: a real 3x3 edge kernel over the same digit.
Writes motion-library/public/projects/cfs/{voice.wav, props.json}. Lines are cached in work/ (delete a wav to redo it).
Usage: python build_voice.py [voice]"""
import asyncio, json, os, subprocess, sys
import numpy as np
import edge_tts
from script import SCENES

HERE = os.path.dirname(os.path.abspath(__file__))
VM = os.path.abspath(os.path.join(HERE, '../../../..'))
PUB = os.path.join(VM, 'motion-library/public/projects/cfs')
WORK = os.path.join(HERE, 'work')
VOICE = sys.argv[1] if len(sys.argv) > 1 else 'en-US-AndrewMultilingualNeural'
SR = 48000
GAP_LINE, GAP_SCENE, LEAD, TAIL = 0.45, 1.1, 1.2, 2.5
os.makedirs(PUB, exist_ok=True); os.makedirs(WORK, exist_ok=True)


def ml():
    from sklearn.datasets import load_digits
    from sklearn.model_selection import train_test_split
    from sklearn.neural_network import MLPClassifier
    d = load_digits()
    X = d.data / 16.0
    Xtr, Xte, ytr, yte, itr, ite = train_test_split(X, d.target, np.arange(len(X)), test_size=0.3, random_state=7, stratify=d.target)
    clf = MLPClassifier(hidden_layer_sizes=(32,), max_iter=800, random_state=7).fit(Xtr, ytr)
    acc = float(clf.score(Xte, yte))
    P = clf.predict_proba(Xte)
    # a clear, correctly-read 7 from the TEST set (never seen in training)
    cand = [k for k in range(len(yte)) if yte[k] == 7 and P[k].argmax() == 7]
    k = max(cand, key=lambda j: P[j][7])
    img = d.images[ite[k]].astype(int).tolist()  # 8x8, 0..16
    kern = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]  # vertical-edge (Sobel x)
    a = np.array(img, float); K = np.array(kern, float)
    fmap = [[float((a[r:r + 3, c:c + 3] * K).sum()) for c in range(6)] for r in range(6)]
    # learning: fit y = w*x to points made with w=2 (+ small noise), gradient descent from w=0
    rng = np.random.default_rng(3); xs = np.linspace(0.5, 5, 8); ys = 2 * xs + rng.normal(0, 0.35, 8)
    w, lr, steps = 0.0, 0.02, []
    for _ in range(14):
        err = float(((w * xs - ys) ** 2).mean()); steps.append([round(w, 3), round(err, 3)])
        w -= lr * float((2 * (w * xs - ys) * xs).mean())
    return dict(acc=acc, prob=[round(float(p), 4) for p in P[k]], img=img, kern=kern, fmap=fmap,
                pts=[[round(float(x), 3), round(float(y), 3)] for x, y in zip(xs, ys)], steps=steps, ntrain=len(ytr), ntest=len(yte))


async def tts(text, wav):
    words = []
    if os.path.exists(wav) and os.path.exists(wav + '.json'):
        return json.load(open(wav + '.json'))
    mp3 = wav[:-4] + '.mp3'
    for attempt in range(14):  # the free service drops requests now and then
        words = []
        try:
            c = edge_tts.Communicate(text, VOICE, rate=['-4%', '-3%', '-5%', '-4%', '-2%', '-6%', '+0%'][attempt % 7], boundary='WordBoundary')
            with open(mp3, 'wb') as f:
                async for ch in c.stream():
                    if ch['type'] == 'audio':
                        f.write(ch['data'])
                    elif ch['type'] == 'WordBoundary':
                        words.append([ch['text'], ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7])
            if words:
                break
        except Exception as e:
            print('  retry', os.path.basename(wav), type(e).__name__)
        await asyncio.sleep(3 + 2 * attempt)
    else:
        raise SystemExit('voice failed: ' + text)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-ar', str(SR), '-ac', '1', wav], check=True)
    json.dump(words, open(wav + '.json', 'w'))
    return words


def dur(wav):
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout
    return float(o)


async def main():
    D = ml()
    pred = int(np.argmax(D['prob'])); pct = round(D['acc'] * 100)
    print(f'MLP test accuracy {D["acc"]:.4f} on {D["ntest"]} digits; sample read as {pred} ({D["prob"][pred]:.3f})')
    nums = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
    ans_en = f'…and says: {nums[pred]}! On digits it has never seen, it is right about {pct} times out of a hundred.'
    ans_ar = f'…وبتقول: {pred}! وعلى أرقام عمرها ما شافتها، بتجيب حوالي {pct} من كل 100 صح.'
    t, scenes, pieces = LEAD, [], []
    for si, (sid, world, lvl, title, lines) in enumerate(SCENES):
        s0, L = t, []
        for li, ln in enumerate(lines):
            en, ar = ln[0], ln[1]
            if en == '@ANSWER':
                en, ar = ans_en, ans_ar
            say = ln[2] if len(ln) > 2 else en
            wav = os.path.join(WORK, f'{si:02d}_{li:02d}.wav')
            words = await tts(say, wav)
            d = dur(wav)
            pieces.append((t, wav))
            L.append(dict(en=en, ar=ar, t0=round(t, 3), t1=round(t + d, 3), w=[[w, round(t + a, 3), round(t + b, 3)] for w, a, b in words]))
            t += d + (GAP_LINE if li < len(lines) - 1 else 0)
        scenes.append(dict(id=sid, world=world, level=lvl, title=title, t0=round(s0 - (0.5 if si else LEAD), 3), t1=0, lines=L))
        t += GAP_SCENE
    for i, s in enumerate(scenes):
        s['t1'] = scenes[i + 1]['t0'] if i + 1 < len(scenes) else round(t - GAP_SCENE + TAIL, 3)
    total = scenes[-1]['t1']
    # mix the voice: silence + every line at its time
    inputs, filt = [], []
    for k, (st, wav) in enumerate(pieces):
        inputs += ['-i', wav]; filt.append(f'[{k}:a]adelay={int(st * 1000)}|{int(st * 1000)}[a{k}]')
    filt.append(''.join(f'[a{k}]' for k in range(len(pieces))) + f'amix=inputs={len(pieces)}:normalize=0,apad,atrim=0:{total}[out]')
    fl = os.path.join(WORK, 'mix.txt'); open(fl, 'w').write(';'.join(filt))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex_script', fl, '-map', '[out]', '-ar', str(SR), '-ac', '1',
                    os.path.join(PUB, 'voice.wav')], check=True)
    props = dict(duration=round(total, 3), voice='projects/cfs/voice.wav', scenes=scenes, sim=D, pred=pred, pct=pct)
    json.dump(props, open(os.path.join(PUB, 'props.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'{len(pieces)} lines, {total:.1f} s -> {PUB}')


asyncio.run(main())
