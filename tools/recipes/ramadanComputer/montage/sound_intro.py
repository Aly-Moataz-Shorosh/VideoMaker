"""Intro sound in three stems (voices, music, effects), so he can move each one alone in Premiere.  python sound_intro.py <out dir>
Music = our M05 hijaz mystery: quiet part under the voices, first drum on «كام؟», its own silence on «مين علّم الحجر يعد؟», the drop on the name of the series."""
import re, sys, numpy as np, soundfile as sf; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from sounds_ep1 import rd, get, mix, limit, R, RAM, LIB
s = open(RAM + 'Intro.tsx', encoding='utf8').read(); T = {n: (float(a), float(d)) for a, d, n in re.findall(r"\[([\d.]+), ([\d.]+), '([\w.]+)'\]", re.search(r'export const INTRO: .*?;\n', s).group(0))}; END = float(re.search(r'INTRO_END = ([\d.]+)', s).group(1)); N = round(END * R); P = 'G:/Temp/ram/ppl/'
def voice(f, a=0, d=None, lvl=-17.0):      # every speaker at the same loudness, soft edges
    x = rd(P + f + '.wav')[int(a * R):]; x = x[:int(d * R)] if d else x; m = np.abs(x).max(1); g = m > .12 * m.max(); r = 20 * np.log10(np.sqrt(np.mean(x[g] ** 2)) + 1e-9); x = x * 10 ** ((lvl - r) / 20); q = int(.03 * R); x[:q] *= np.linspace(0, 1, q)[:, None]; x[-q:] *= np.linspace(1, 0, q)[:, None]; return x
v = np.zeros((N, 2), 'float32')
def put(t, x, pan=0.): i = round(t * R); x = x[:N - i] * np.array([1 - max(0, pan), 1 + min(0, pan)]); v[i:i + len(x)] += x
t0 = T['trio'][0]
put(T['d0'][0], voice('dahih0', 0, 2.3)); put(T['v0'][0], voice('vs0')); put(T['ed'][0] - .02, voice('v_said')); put(t0 + .02, voice('v_trick')); put(t0 + 2.0, voice('v_teach')); put(t0 + 1.95, voice('dahih', lvl=-26.5), -.35)      # Vsauce clear, the Dahih faint under him (S46)
put(T['hopper'][0], voice('hop2')); put(T['shan'][0], voice('shannon', 0, 2.95)); put(T['jobs'][0], voice('jobs', 0, 4.3))
m = rd(LIB + 'music/M05_hijaz_mystery/hijaz_mystery_full.wav'); b0 = T['b0'][0]; m0 = 143.84 - b0; cut = 152.18; bar = 8 / 3; q = int(.012 * R); A = m[int(m0 * R):int(cut * R) + q].copy(); B = m[int((cut + bar) * R) - q:].copy(); A[-2 * q:] *= np.linspace(1, 0, 2 * q)[:, None]; B[:2 * q] *= np.linspace(0, 1, 2 * q)[:, None]; mu = np.zeros((N + R, 2), 'float32'); mu[:len(A)] += A; i = len(A) - 2 * q; B = B[:len(mu) - i]; mu[i:i + len(B)] += B; mu = mu[:N]
print('drop on the title:', round(164.85 - bar - m0, 2), 'title at', T['b6.1'][0])
K = [(0, 0), (.15, .55)]
for a, d, g in sorted((T[n][0], T[n][1], 1. if n[0] == 'b' or n == 'ep' else (.8 if n == 'rab' else .42)) for n in T)[1:]: K += [(a - .06, K[-1][1]), (a + .06, g)]
K += [(END - 1.2, 1), (END - .02, 0)]; mu = mu / np.abs(mu).max() * 10 ** (-5 / 20) * np.interp(np.arange(N) / R, *zip(*K))[:, None]
g = lambda n, u, sp=1.: T[n][0] + u / sp; ev = []
for n in ('v0', 'ed', 'trio', 'hopper', 'shan', 'jobs', 'rab'): ev += [(T[n][0], 'paper_slap', -13), (T[n][0], 'stone_big', -15)]
ev += [(g('b0', .3 + i * .13, 1.34), 'stone_small', -8) for i in range(5)] + [(g('b0', .16, 1.34), 'cloth', -14), (g('b1.25', .05, 1.34), 'paper_slap', -8), (g('b1.25', .5, 1.34), 'circle', -13), (g('b2.45', .1, 1.34), 'paper_slap', -9)] + [(g('b2.45', .25 + i * .05, 1.34), 'card', -17) for i in range(10)] + [(g('b3.7', .02, 1.34), 'paper_slap', -9), (g('b3.7', .27, 1.34), 'spark', -9)]
ev += [(g('hopper', .3), 'thread', -12), (g('trio', .5), 'paper_lift', -15)] + [(g('jobs', .3 + i * .12), 'bead', -18) for i in range(6)] + [(g('jobs', 2.6 + i * .28), 'thread', -16) for i in range(5)] + [(g('rab', 1.1 + i * .42, 1.16), 'stone_small' if i < 3 else 'stone_big', [-13, -12, -10, -10, -7][i]) for i in range(5)]
ev += [(g('b5', .12 + i * .13, 1.34), 'tap', -17) for i in range(4)] + [(g('b6.1', .27 + i * .22, 1.15), 'stone_big', [-7, -8, -5][i]) for i in range(3)] + [(g('b6.1', .7, 1.15), 'cloth', -14), (T['ep'][0], 'cloth', -13)] + [(g('ep', .52 + i * .13, 1.2), 'stone_small', -13) for i in range(7)]
O = sys.argv[1]
for n, y in (('intro_voices', limit(v)), ('intro_music', limit(mu.astype('float32'))), ('r-intro', limit(mix(ev, END)))): sf.write(f'{O}/{n}.wav', y, R, subtype='PCM_24'); print(n, round(20 * np.log10(np.abs(y).max()), 1))
