"""Short money sfx for the ep03 films reels (Aly 2026-12-12: «sound effect للفلوس بدل التنة… زي Purchasing sound effect او مكنة حاجة سريعة»).
pos_buy.wav  = card tap + two POS beeps + a quick receipt print (~0.75 s)  -> money SPENT
kaching.wav  = cash drawer thump + register bell + a few coins (~0.8 s)     -> money WON
Synthesized (no downloads, no credits). Usage: python make_money_sfx.py"""
import os, wave, numpy as np
SR = 48000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'motion-library', 'public', 'sfx')
rng = np.random.default_rng(7)
t = lambda d: np.arange(int(d * SR)) / SR


def env(n, a=0.002, r=0.02):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def put(buf, x, at):
    i = int(at * SR); buf[i:i + len(x)] += x[:len(buf) - i]


def save(name, x):
    x = x / max(1e-9, np.abs(x).max()) * 0.89
    with wave.open(os.path.join(OUT, name), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    print(name, round(len(x) / SR, 2), 's')


# ---- POS purchase ----
b = np.zeros(int(0.78 * SR))
tap = rng.normal(0, 1, int(0.012 * SR)) * np.exp(-t(0.012) * 400); put(b, tap * 0.6, 0.0)
for at in (0.06, 0.17):
    tt = t(0.075); beep = np.sign(np.sin(2 * np.pi * 2350 * tt)) * 0.18 + np.sin(2 * np.pi * 2350 * tt) * 0.5
    put(b, beep * env(len(tt), 0.003, 0.012) * 0.7, at)
pr = np.zeros(int(0.42 * SR))                                   # dot-matrix receipt printer: fast ticks over a motor buzz
for k in range(int(0.42 * 75)):
    c = rng.normal(0, 1, int(0.004 * SR)) * np.exp(-t(0.004) * 900); put(pr, c * (0.5 + 0.2 * rng.random()), k / 75)
tm = t(0.42); pr += 0.12 * np.sign(np.sin(2 * np.pi * 110 * tm)) * env(len(tm), 0.01, 0.05)
put(b, pr * env(len(pr), 0.005, 0.06), 0.31)
save('pos_buy.wav', b)

# ---- ka-ching ----
k = np.zeros(int(0.85 * SR))
th = t(0.06); thump = (np.sin(2 * np.pi * 90 * th) + 0.6 * rng.normal(0, 1, len(th))) * np.exp(-th * 60); put(k, thump * 0.7, 0.0)
tb = t(0.75); bell = sum(a * np.sin(2 * np.pi * f * tb) * np.exp(-tb * d) for f, a, d in
                         ((2093, 1, 5), (2637, .6, 6), (3136, .7, 6), (4186, .4, 8), (5274, .3, 10), (6272, .2, 12)))
put(k, bell * env(len(tb), 0.001, 0.05) * 0.55, 0.07)
for at in (0.12, 0.2, 0.27, 0.36):                              # a few coins
    tc = t(0.05); c = np.sin(2 * np.pi * (5200 + 900 * rng.random()) * tc) * np.exp(-tc * 80); put(k, c * 0.25, at)
save('kaching.wav', k)
