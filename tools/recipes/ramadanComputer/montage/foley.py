"""Our own sounds, made here (Aly 2026-12-27: no well-known effects; he liked the synthesized brass click of example 8). Small physical models: struck modes + contact noise + one small room.
python foley.py <out dir>  -> 48 kHz stereo wav, several takes of each so nothing repeats exactly. In the library: brand/sound-library/sfx/foley/"""
import sys, os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
R = 48000; tt = lambda d: np.arange(int(R * d)) / R
def bp(x, a, b): return sosfilt(butter(2, [a, min(b, 23000)], 'band', fs=R, output='sos'), x)
def lp(x, a): return sosfilt(butter(2, a, 'low', fs=R, output='sos'), x)
def modal(g, d, F, Q, A, click=.4, cb=(1500, 9000), ct=.004):       # F = Hz, Q = decay per second, A = loudness
    t = tt(d); x = sum(a * np.sin(2 * np.pi * f * (1 + g.normal(0, .006)) * t + g.uniform(0, 6)) * np.exp(-t * q) for f, q, a in zip(F, Q, A)); c = bp(g.normal(0, 1, len(t)), *cb) * np.exp(-t / ct); return x * np.minimum(t / .0006, 1) + click * c * 2
def at(n, *ev):
    y = np.zeros(int(R * n))
    for s, x, a in ev: i = int(s * R); m = min(len(x), len(y) - i); y[i:i + m] += x[:m] * a
    return y
def env(n, *p): return np.interp(np.arange(n) / R, *zip(*p))
stone = lambda g, k=1: modal(g, .30, [178 * k, 322 * k, 545 * k, 2150 * k, 3900 * k], [34, 42, 60, 170, 230], [1, .8, .45, .30, .16], .5, (1800, 9000), .003)
bead = lambda g: modal(g, .16, [1180, 2230, 3680], [85, 120, 170], [1, .55, .3], .35, (2500, 11000), .002)
leaf = lambda g: modal(g, .08, [860, 1690, 2710, 4100], [160, 210, 260, 320], [1, .7, .5, .3], .9, (1500, 10000), .003)
brass = lambda g, k=1: modal(g, .40, [258 * k, 1450 * k, 2630 * k, 4120 * k], [30, 24, 34, 48], [.8, 1, .6, .28], .55, (2500, 14000), .002)
S = {}
def snd(n): 
    def w(f): S[n] = f; return f
    return w
@snd('stone_small')
def _(g): k = g.uniform(.88, 1.16); return at(.55, (0, stone(g, k), 1), (g.uniform(.055, .085), stone(g, k * 1.03), .32), (g.uniform(.12, .15), stone(g, k * 1.05), .12))
@snd('stone_big')
def _(g): t = tt(.9); return at(1.1, (0, modal(g, .9, [62, 97, 171, 268, 640], [9, 12, 20, 30, 60], [1, .9, .6, .4, .2], .5, (400, 3500), .010), 1), (.02, bp(g.normal(0, 1, len(t)), 700, 5200) * np.exp(-t * 9) * (g.random(len(t)) < .02 + .1 * np.exp(-t * 12)), 1.6), (.13, stone(g, .6), .25))
@snd('stones_slide')
def _(g): n = int(R * .7); return at(1.0, *[(g.beta(2, 2.4) * .62, stone(g, g.uniform(.8, 1.7)), g.uniform(.05, .28)) for _ in range(34)], (0, bp(g.normal(0, 1, n), 500, 4200) * env(n, (0, 0), (.25, 1), (.5, .7), (.7, 0)), .16))
@snd('flap')
def _(g): m = g.integers(3, 6); return at(.34, *[(i * g.uniform(.017, .022), leaf(g), .25 + .1 * i) for i in range(m)], (m * .021, leaf(g), 1), (m * .021 + .002, modal(g, .12, [240, 410], [70, 90], [1, .7], 0), .7))
@snd('gear_tooth')
def _(g): return at(.6, (0, brass(g, g.uniform(.96, 1.05)), 1), (.028, brass(g, 1.21), .35), (0, modal(g, .2, [118, 205], [38, 50], [1, .6], 0), .7))
@snd('button_down')
def _(g): t = tt(.14); return at(.4, (0, np.sin(2 * np.pi * (3300 * t - 5200 * t * t)) * np.exp(-t * 34) * (1 + np.sin(2 * np.pi * 118 * t)), .12), (.045, modal(g, .25, [132, 236, 880], [36, 48, 90], [1, .7, .3], .5, (900, 6000), .003), 1))
@snd('button_up')
def _(g): t = tt(.2); return at(.4, (0, np.sin(2 * np.pi * (2300 * t + 4600 * t * t)) * np.exp(-t * 22) * (1 + np.sin(2 * np.pi * 96 * t)), .16), (.05, modal(g, .2, [310, 760, 1500], [60, 80, 120], [1, .6, .3], .4), .6))
@snd('thread')
def _(g):
    f = g.choice([196, 220, 262, 294, 330, 392]) * g.uniform(.99, 1.01); n = int(R / f); b = lp(g.normal(0, 1, n), 5200); y = np.zeros(int(R * .7)); y[:n] = b
    for i in range(n, len(y)): y[i] = .489 * (y[i - n] + y[i - n - 1 if i > n else 0])
    return y * np.exp(-tt(.7) * 5)
@snd('bead')
def _(g): return at(.3, (0, bead(g), 1), (g.uniform(.03, .05), bead(g), .35))
@snd('beads_run')
def _(g): return at(.75, *[(.03 + .55 * (i / 9) ** 1.35, bead(g), .35 + .06 * i) for i in range(10)])
@snd('card')
def _(g): n = int(R * .13); x = bp(g.normal(0, 1, n), 900, 6500) * env(n, (0, 0), (.004, 1), (.03, .45), (.13, 0)) * (1 + .7 * np.sin(2 * np.pi * g.uniform(48, 74) * tt(.13)[:n])); return at(.3, (0, x, 1), (.07, modal(g, .1, [270, 560], [70, 90], [1, .5], .3), .5))
@snd('cards_run')
def _(g): return at(1.3, *[(.05 + i * .042 + g.normal(0, .003), S['card'](g), .3 + .4 * np.sin(np.pi * i / 26)) for i in range(26)])
@snd('pencil')
def _(g): d = g.uniform(.30, .42); n = int(R * d); x = bp(g.normal(0, 1, n), 1700, 7800) * (.55 + .45 * np.sign(np.sin(2 * np.pi * np.cumsum(g.uniform(130, 210, n)) / R))); return at(d + .15, (0, x * env(n, (0, 0), (.03, .8), (d * .6, 1), (d, 0)), 1), (0, modal(g, .06, [420, 900], [120, 150], [1, .5], .5), .5))
@snd('circle')
def _(g): d = .72; n = int(R * d); v = .55 + .45 * np.sin(2 * np.pi * 1.4 * tt(d) - 1.2); x = bp(g.normal(0, 1, n), 1200, 6200) * v; return at(d + .1, (0, x * env(n, (0, 0), (.05, 1), (.6, .8), (d, 0)), 1))
@snd('clay')
def _(g): t = tt(.35); return at(.7, (0, modal(g, .35, [212, 418, 975, 1530], [46, 58, 95, 130], [1, .9, .45, .25], .7, (900, 5200), .006), 1), (.03, bp(g.normal(0, 1, len(t)), 2200, 8000) * np.exp(-t * 16) * (g.random(len(t)) < .05), .9))
@snd('date')
def _(g): return at(.4, (0, modal(g, .2, [165, 300], [60, 80], [1, .5], .25, (400, 2500), .006), 1), (.004, modal(g, .35, [1870, 3120, 4410], [22, 30, 42], [1, .5, .3], 0), .14))
@snd('box_close')
def _(g): return at(.9, (0, modal(g, .6, [84, 141, 233, 395], [16, 21, 32, 48], [1, .8, .5, .3], .5, (500, 4000), .007), 1), (.16, modal(g, .2, [1120, 2350, 3900], [60, 80, 110], [1, .6, .3], .8), .42), (.20, modal(g, .2, [880, 1900], [70, 90], [1, .6], .5), .3))
@snd('box_open')
def _(g): n = int(R * .3); return at(.8, (0, modal(g, .2, [980, 2100, 3500], [60, 80, 110], [1, .6, .3], .8), .5), (.07, bp(g.normal(0, 1, n), 220, 1700) * env(n, (0, 0), (.12, 1), (.3, 0)), .35), (.3, modal(g, .3, [150, 260], [36, 50], [1, .6], .3), .5))
@snd('paper_slap')
def _(g): t = tt(.25); return at(.5, (0, bp(g.normal(0, 1, len(t)), 500, 9000) * np.exp(-t * 60), 1), (.001, modal(g, .25, [148, 262, 430], [48, 60, 80], [1, .7, .4], 0), 1.1), (.05, bp(g.normal(0, 1, len(t)), 1800, 9000) * np.exp(-t * 18) * (g.random(len(t)) < .03), .9))
@snd('paper_lift')
def _(g): n = int(R * .5); k = np.repeat(g.random(n // 480 + 1) ** 2, 480)[:n]; return at(.6, (0, bp(g.normal(0, 1, n), 1500, 9500) * lp(k, 60) * env(n, (0, 0), (.1, 1), (.35, .6), (.5, 0)), 1))
@snd('cloth')          # the camera leaves / returns: a heavy cloth, not a whoosh
def _(g):
    d = 1.15; n = int(R * d); w = g.normal(0, 1, n); e = env(n, (0, 0), (.35, .7), (.55, 1), (.8, .45), (d, 0)); fl = 1 + .5 * lp(np.repeat(g.normal(0, 1, n // 900 + 1), 900)[:n], 30); return at(d + .1, (0, lp(w, 420) * e, 2.2), (0, bp(w, 600, 2600) * e ** 2 * fl, .5))
@snd('creak')
def _(g):
    d = .8; n = int(R * d); f = np.interp(np.arange(n) / n, [0, .3, .7, 1], [26, 60, 44, 88]) * g.uniform(.9, 1.1); p = (np.diff(np.floor(np.cumsum(f) / R), prepend=0) > 0) * g.uniform(.5, 1, n); h = modal(g, .09, [345, 612, 1090, 1720], [60, 75, 100, 140], [1, .9, .6, .3], .2); return fftconvolve(p * env(n, (0, 0), (.15, 1), (.6, .8), (d, 0)), h)[:n]
@snd('weight')
def _(g): return at(1.3, (0, modal(g, 1.2, [421, 1130, 1962, 3180, 4720], [5.5, 6.5, 9, 13, 19], [.7, 1, .7, .45, .2], .4), 1), (0, modal(g, .3, [120, 210], [30, 44], [1, .6], 0), .8))
@snd('key')
def _(g): return at(.25, (0, modal(g, .09, [540, 1230, 2460, 4300], [130, 160, 210, 260], [1, .8, .6, .4], 1, (1800, 9000), .002), 1), (.045, modal(g, .07, [410, 980], [150, 180], [1, .6], .5), .35))
@snd('glass')
def _(g): return at(1.2, (0, modal(g, 1.1, [3120, 5630, 8240], [7, 11, 17], [1, .5, .25], .15), 1))
@snd('spark')
def _(g): t = tt(.3); return at(.5, (0, bp(g.normal(0, 1, len(t)), 2500, 15000) * np.exp(-t * 26) * (g.random(len(t)) < .07), 2.2), (.0, modal(g, .1, [700, 1500], [90, 120], [1, .6], 1), .5))
@snd('hum_on')
def _(g): t = tt(2.2); return (np.sin(2 * np.pi * 50 * t) * .5 + np.sin(2 * np.pi * 100 * t) + .4 * np.sin(2 * np.pi * 200 * t) + .2 * np.sin(2 * np.pi * 300 * t)) * np.minimum(t / .5, 1) * np.minimum((2.2 - t) / .8, 1)
@snd('grow')
def _(g): return at(2.4, *[(.1 + 1.9 * g.random(), S['creak'](g), g.uniform(.12, .35)) for _ in range(5)], *[(g.uniform(.3, 2.0), S['paper_lift'](g), g.uniform(.15, .4)) for _ in range(7)])
@snd('tap')
def _(g): return at(.25, (0, modal(g, .18, [388, 705, 1240], [62, 80, 120], [1, .7, .4], .4, (1200, 7000), .002), 1))
@snd('desert')
def _(g): d = 8; n = int(R * d); w = lp(g.normal(0, 1, n), 900); a = np.interp(np.arange(n) / R, np.linspace(0, d, 11), np.r_[0, g.uniform(.3, 1, 9), 0]); return bp(w, 120, 900) * a
@snd('settle')         # something heavy finds its place
def _(g): return at(.8, (0, modal(g, .5, [71, 118, 196], [15, 21, 33], [1, .8, .5], .25, (250, 1800), .012), 1), (.09, modal(g, .2, [180, 330], [50, 66], [1, .6], .2), .3))
TAKES = {k: 6 for k in ('stone_small', 'flap', 'thread', 'bead', 'card', 'key', 'tap', 'date')}; TAKES.update({k: 4 for k in ('gear_tooth', 'pencil', 'clay', 'paper_slap', 'button_down', 'button_up', 'weight', 'settle')}); TAKES.update({'desert': 1, 'hum_on': 1, 'cloth': 3, 'creak': 3})
def string(f, d=1.6, mute=0., seed=1):
    """One plucked gut string (Karplus-Strong), exactly in tune, for things that connect or join (S73). mute 1 = a finger on it, a dot that is not joined to anything yet"""
    g = np.random.default_rng(seed); O = 4; r = R * O; per = r / f - .5; N = int(per); fr = per - N; b = g.uniform(-1, 1, N + 2); b = np.convolve(np.r_[b, b], np.ones(int(5 * O + 7 * O * mute)) / (5 * O), 'same')[:N + 2]; b -= b.mean(); k = int(.18 * N); b = b - np.roll(b, k); n = int(r * d); y = np.zeros(n); y[:N + 2] = b; dec = 10 ** (-3 / (f * (1.7 if not mute else .16)))
    from scipy.signal import lfilter, decimate; a = np.zeros(N + 3); a[0] = 1; a[N] = -dec * .5 * (1 - fr); a[N + 1] = -dec * .5; a[N + 2] = -dec * .5 * fr; x = np.zeros(n); x[:N + 2] = b; y = decimate(lfilter([1.], a, x), O)
    body = sum(m * bp(y, q * .82, q * 1.2) for q, m in ((110, .8), (205, .9), (410, .5))); y = y * .75 + body; y[:int(.0015 * R)] *= np.linspace(0, 1, int(.0015 * R)); return y / np.abs(y).max()
def boom(d=2.2, lo=38., hi=125., seed=1, big=1.):
    """One heavy hit for a title (S100): a skin that drops from hi to lo, a wooden chest above it so a phone speaker hears it too, a short crack, and the room. Not a stock trailer hit"""
    g = np.random.default_rng(seed); n = int(R * d); t = np.arange(n) / R; f = lo + (hi - lo) * np.exp(-t * 17); sub = np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t * (2.6 / big)); chest = sum(a * np.sin(2 * np.pi * q * t + q) * np.exp(-t * k) for q, a, k in ((92, 1., 6), (143, 1.1, 8), (187, 1., 10), (262, .85, 13), (374, .6, 17), (521, .35, 24)))
    crack = bp(g.normal(0, 1, n), 500, 5200) * np.exp(-t * 55) * .5 + lp(g.normal(0, 1, n), 260) * np.exp(-t * 9) * 1.1; y = np.tanh(1.7 * (.62 * sub + .8 * chest) + 1.2 * crack); y[:int(.002 * R)] *= np.linspace(0, 1, int(.002 * R)); y *= np.minimum(1, (d - t) / .5); return y / np.abs(y).max()
HIJAZ = {'string': [293.66, 311.13, 369.99, 440.0, 587.33], 'string_mute': [440.0, 293.66, 369.99, 587.33, 311.13, 392.0]}      # D hijaz = the key of our music M05: joined they climb home, not joined they are scattered
def room(x, g, size=.22, wet=.16):
    t = tt(size * 1.6); ch = []
    for c in range(2): h = lp(g.normal(0, 1, len(t)), 5200) * np.exp(-t / size * 5); h[:int(.004 * R)] = 0; h /= np.sqrt((h ** 2).sum()); ch.append(np.r_[x, np.zeros(len(h) - 1)] + wet * fftconvolve(x, h))
    return np.stack(ch, 1)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); n = 0
    for k, f in S.items():
        for i in range(TAKES.get(k, 2)):
            g = np.random.default_rng(1000 + hash(k) % 1 + sum(map(ord, k)) * 13 + i); y = room(f(g), g, .30 if k in ('box_close', 'settle', 'stone_big') else .2); y[-int(.01 * R):] *= np.linspace(1, 0, int(.01 * R))[:, None]; y *= .89 / np.abs(y).max(); sf.write(f'{o}/{k}_{i + 1}.wav', y.astype('f4'), R, subtype='PCM_24'); n += 1
    print(n, 'sounds')
