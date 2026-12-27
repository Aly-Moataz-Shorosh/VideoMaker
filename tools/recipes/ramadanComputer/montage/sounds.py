"""Sound of each style example (ep 1, 2026-12-27): one 48 kHz stereo 24-bit wav per clip, only from our own libraries.
event = (second, file, peak dB, align) : align 'on' = the sound starts there, 'pk' = its loudest moment lands there. music = (file, from second, peak dB, fade in, fade out)
python sounds.py <out dir> [clip ...]"""
import sys, os, numpy as np, soundfile as sf
from scipy.signal import resample_poly
V = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')); PUB = V + '/motion-library/public/sfx/'; LIB = V + '/brand/sound-library/sfx/'; MUS = V + '/brand/sound-library/music/'; R = 48000
def load(f):
    p = LIB + f if '/' in f else PUB + f
    if f.startswith('M'): p = MUS + f
    x, r = sf.read(p, always_2d=True, dtype='float32'); x = x[:, :2] if x.shape[1] > 1 else np.repeat(x, 2, 1)
    return x if r == R else resample_poly(x, R // np.gcd(R, r), r // np.gcd(R, r), axis=0).astype('float32')
W1, W2, W3 = 'whoosh/whoosh_003.wav', 'whoosh/whoosh_007.wav', 'whoosh/whoosh_009.wav'
many = lambda f, ts, db: [(t, f, db, 'on') for t in ts]
CLIPS = {
 'r-vox': (10.0, [(.9, W1, -13, 'pk'), (.85, 'rustle.wav', -20, 'on'), (.95, 'stamp.wav', -14, 'on'), (2.2, 'swish.wav', -20, 'pk')] + many('tick.wav', [2.35 + i * .13 for i in range(10)], -24) + many('tock.wav', [3.95 + i * .16 for i in range(8)], -23)
          + [(5.9, W2, -14, 'pk'), (6.5, 'paper.wav', -17, 'on'), (6.72, 'scissors.wav', -26, 'on'), (9.2, W3, -14, 'pk')], None),
 'r-abstract': (9.0, [(.1, 'swoop_up.wav', -20, 'on')] + many('pop_1.wav', [.55, .8, 1.05, 1.3], -20) + [(2.6, 'swoop_down.wav', -17, 'on'), (3.4, 'impact.wav', -14, 'on'), (3.8, 'tick.wav', -22, 'on'), (4.35, 'tick.wav', -22, 'on')] + many('pop_2.wav', [5.75, 5.95], -19) + [(6.65, 'ding.wav', -20, 'on')], None),
 'r-fix': (6.8, [(.18, 'paper.wav', -15, 'on'), (.85, 'rustle.wav', -18, 'on'), (.95, 'swish.wav', -19, 'pk'), (1.8, 'swish.wav', -21, 'pk')] + many('tick.wav', [2.3 + i * .09 for i in range(10)], -23) + [(4.02, 'swish.wav', -18, 'pk'), (6.3, 'paper.wav', -20, 'on')], None),
 'r-stones': (23.4, [(.1, 'swish.wav', -20, 'pk')] + sum([[(a, 'stone', -13, 'on'), (a + .03, 'tock.wav', -24, 'on')] for a in (.6, 1.18, 1.64, 2.3, 2.86, 3.13, 3.4, 3.64, 3.92)], []) + [(7.2, W2, -18, 'pk'), (7.45, 'stonebig', -9, 'on'), (13.9, 'tock.wav', -16, 'on'), (18.2, 'swish.wav', -22, 'pk'), (22.0, 'tock.wav', -15, 'on')], None),
 'r-khedive': (10.9, [(.15, 'impact.wav', -11, 'on'), (.1, 'doc_fx/docfx_001.wav', -20, 'on'), (1.0, 'swish.wav', -18, 'pk'), (4.35, 'swoop_up.wav', -21, 'on'), (5.2, W1, -16, 'pk'), (5.45, 'glitch.wav', -26, 'on'), (6.75, 'swoop_up.wav', -20, 'on'), (7.35, 'stamp.wav', -13, 'on'), (8.6, W3, -16, 'pk'), (8.7, 'ocean_waves/ocean_loop01.wav', -24, 'on')], None),
 'r-gear': (7.4, [(.1, 'swish.wav', -21, 'pk'), (1.4, 'tech_blips/tech_003.wav', -24, 'on')] + many('tick.wav', [2.5 + i * .07 for i in range(10)], -21) + [(3.9, 'stamp.wav', -17, 'on'), (4.6, W1, -20, 'pk'), (5.72, 'gear', -12, 'on'), (6.62, 'gear', -12, 'on')], None),
 'r-ask': (8.333, [(.05, 'trailer_hits/trailer_002.wav', -17, 'on'), (.4, 'rustle.wav', -24, 'on')] + many('tick.wav', [1.5 + i * .09 for i in range(12)], -27) + [(2.6, 'typing.wav', -19, 'on'), (4.3, 'swish.wav', -20, 'pk')], None),
 'r-sep': (3.0, [(.2, 'doc_fx/docfx_002.wav', -15, 'pk'), (1.45, 'stonebig', -14, 'on'), (.0, 'projector.wav', -28, 'on')], None),
 'r-intro': (10.2, [(0, 'projector.wav', -25, 'on')] + sum([[(.34 + i * .13, 'stone', -10, 'on')] for i in range(5)], []) + [(1.3, W2, -11, 'pk'), (1.42, 'stamp.wav', -9, 'on'), (2.5, W3, -11, 'pk'), (2.62, 'stamp.wav', -9, 'on')] + many('tick.wav', [2.7 + i * .05 for i in range(10)], -18)
          + [(3.75, W2, -11, 'pk'), (3.97, 'impact.wav', -7, 'on'), (5.05, 'film_burn.wav', -17, 'on')] + many('tock.wav', [5.12, 5.25, 5.38, 5.51], -13) + [(6.15, W3, -11, 'pk'), (6.4, 'stamp.wav', -8, 'on'), (6.62, 'stamp.wav', -8, 'on'), (6.84, 'impact.wav', -6, 'on'), (7.0, 'pop_1.wav', -16, 'on')], ('M05_hijaz_mystery/hijaz_mystery_reel30.wav', 0, -8, .05, 1.1)),
 'r-outro': (9.6, many('pop_2.wav', [.7, .98, 1.26, 1.54], -17) + [(4.7, W2, -12, 'pk'), (4.98, 'pop_3.wav', -15, 'on'), (6.35, 'swish.wav', -20, 'pk')], ('M10_pizzicato_mischief/pizzicato_mischief_reel30.wav', 0, -9, .05, .9)),
}
def synth(k):           # stone on wood / brass click, made here
    g = np.random.default_rng(3); n = int(R * (.32 if k == 'stonebig' else .16)); t = np.arange(n) / R; f = {'stone': (310, 720), 'stonebig': (95, 210), 'gear': (1450, 2630)}[k]; d = {'stone': 55, 'stonebig': 20, 'gear': 38}[k]
    x = sum(np.sin(2 * np.pi * q * t) * np.exp(-t * d * (1 + i * .6)) for i, q in enumerate(f)) + g.normal(0, .55, n) * np.exp(-t * d * 3.4); return np.repeat(x[:, None], 2, 1).astype('float32')
UP = {'r-intro': 5, 'r-outro': 6, 'r-sep': 10, 'r-stones': 5, 'r-gear': 8, 'r-ask': 9, 'r-fix': 9}      # dB over the list above: his voice is loud (-8 LUFS), the effects must be heard under it (~12 dB lower)
def limit(x, top=10 ** (-1.5 / 20)):      # soft peak limiter, 5 ms look-ahead
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    w = int(R * .005); g = np.minimum(1, top / np.maximum(maximum_filter1d(np.abs(x).max(1), 2 * w + 1), 1e-9)); return (x * uniform_filter1d(g, w)[:, None]).astype('float32')
def make(c, out):
    dur, ev, mu = CLIPS[c]; n = round(dur * R); mix = np.zeros((n, 2), 'float32')
    if mu:
        f, a, db, i, o = mu; x = load(f)[int(a * R):int(a * R) + n]; x = x * 10 ** (db / 20) / np.abs(x).max(); m = len(x); e = np.minimum(np.arange(m) / (i * R), 1) * np.minimum((m - np.arange(m)) / (o * R), 1); mix[:m] += x * e[:, None]
    for t, f, db, al in ev:
        x = synth(f) if '.' not in f else load(f); x = x * 10 ** (db / 20) / np.abs(x).max(); s = round(t * R)
        if al == 'pk': s -= int(np.argmax(np.abs(x).max(1)))
        if s < 0: x = x[-s:]; s = 0
        x = x[:n - s].copy(); q = min(len(x), int(.12 * R)); x[-q:] *= np.linspace(1, 0, q)[:, None]; mix[s:s + len(x)] += x
    mix = limit(mix * 10 ** (UP.get(c, 6) / 20)); sf.write(f'{out}/{c}.wav', mix, R, subtype='PCM_24'); print(c, dur, 'peak dB', round(20 * np.log10(np.abs(mix).max()), 1))
if __name__ == '__main__':
    for c in sys.argv[2:] or CLIPS: make(c, sys.argv[1])
