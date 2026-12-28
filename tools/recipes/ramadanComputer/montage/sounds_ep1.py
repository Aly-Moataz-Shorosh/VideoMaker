"""Sound of every clip of episode 1 (S2 S4 S7 S8): one 48 kHz stereo 24-bit wav per clip, ONLY from our own library brand/sound-library (our foley, ElevenLabs, Suno). No stock whoosh / pop / tick.
event = (second, sound, peak dB) + optional (..., from second, length, fade): sound 'stone_small' = the next take of sfx/foley/stone_small_N, 'el:palace_entrance' = sfx/elevenlabs, 'x:doc_fx/a.wav' = any file, 'brass' = the click he liked in example 8.
python sounds_ep1.py <out dir> [clip ...]"""
import sys, os, json, glob, numpy as np, soundfile as sf
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(H + '/../../../..'); LIB = V + '/brand/sound-library/'; R = 48000; SEQ = {}; RAM = V + '/motion-library/src/ram/'
def rd(p):
    x, r = sf.read(p, always_2d=True, dtype='float32'); x = x[:, :2] if x.shape[1] > 1 else np.repeat(x, 2, 1); return x if r == R else resample_poly(x, R // np.gcd(R, r), r // np.gcd(R, r), axis=0).astype('float32')
def brass():
    g = np.random.default_rng(3); n = int(R * .16); t = np.arange(n) / R; x = sum(np.sin(2 * np.pi * q * t) * np.exp(-t * 38 * (1 + i * .6)) for i, q in enumerate((1450, 2630))) + g.normal(0, .55, n) * np.exp(-t * 38 * 3.4); return np.repeat(x[:, None], 2, 1).astype('float32')
def get(s):
    if s == 'brass': return brass()
    if s[:3] == 'el:': return rd(LIB + f'sfx/elevenlabs/{s[3:]}.wav')
    if s[:2] == 'x:': return rd(LIB + 'sfx/' + s[2:])
    F = sorted(glob.glob(LIB + f'sfx/foley/{s}_[0-9].wav')); assert F, s; SEQ[s] = SEQ.get(s, -1) + 1; return rd(F[SEQ[s] % len(F)])
M = lambda s, T, db: [(t, s, db) for t in T]
def wheels(f, i0=0.0):      # every number that changes on a wheel is one real tooth click; the carry gets the brass click
    J = json.load(open(RAM + f'b3d_{f}.json')); K = sorted(map(int, J)); o = []; last = -1
    for w in range(len(J[str(K[0])]['n'])):
        for a, b in zip(K, K[1:]):
            if J[str(a)]['n'][w] != J[str(b)]['n'][w]:
                t = b / 30
                if w: o.append((t, 'brass', -9))
                elif t - last > .05: o.append((t, 'gear_tooth', -11 if t - last > .25 else -17)); last = t
    return o
IN = [16.5, 18.7, 21.55, 22.25, 22.85, 23.35]
OUT = [0, 4.7, 14.0, 19.2, 24.2, 32.4, 42.4]
WE = [13.6 + r * .64 for r in range(9)]
CLIPS = {
 'm01': [(0, 'cloth', -17), (.45, 'settle', -13), (19.9, 'settle', -18)],
 'm02': [(1.0, 'cloth', -10), (2.0, 'cloth', -13), (4.0, 'el:sheep_hill', -19, 0, 26, 2.0)] + M('stone_small', [t + .62 for t in IN], -8) + M('stone_small', [25.15, 25.5, 25.85, 26.2, 26.55, 26.9], -15) + [(28.4, 'stone_small', -9), (28.52, 'stone_small', -11)],
 'i-ten': M('stone_small', [1.7 + i * .12 for i in range(10)], -15) + [(3.75, 'stones_slide', -11), (4.35, 'stone_big', -7), (10.15, 'stone_big', -9)] + M('stone_small', [11.0, 11.3, 12.3, 12.75, 13.15, 13.5, 13.85, 14.2, 14.55, 14.9], -12) + [(15.35, 'stones_slide', -10), (16.6, 'stone_big', -7)],
 'i-any': [(2.2, 'card', -19), (3.4, 'cloth', -17), (4.05, 'date', -14), (4.55, 'stone_small', -12), (5.05, 'tap', -14)] + M('stone_small', [7.3, 7.42, 7.54, 7.66], -15) + [(8.0, 'card', -18)],
 'm03': [(0, 'grow', -17), (.3, 'settle', -19), (3.4, 'pencil', -17), (15.0, 'grow', -19), (18.7, 'box_close', -11), (20.5, 'box_close', -9)],
 'r-abstract': [(.05, 'grow', -16)] + M('tap', [.55, .8, 1.05, 1.3], -16) + M('paper_lift', [2.2, 2.45], -14) + [(3.38, 'settle', -11)] + M('bead', [5.75, 5.95], -14) + [(6.65, 'glass', -17)],
 'r-fix': [(.12, 'paper_slap', -8), (.85, 'pencil', -12), (1.75, 'circle', -13)] + M('tap', [2.3 + i * .09 for i in range(10)], -21) + [(4.0, 'pencil', -14), (6.3, 'paper_lift', -13)],
 'i-bases': [(.9, 'pencil', -16), (1.1, 'pencil', -18), (5.6, 'tap', -16), (7.4, 'paper_lift', -18), (11.2, 'pencil', -16), (11.6, 'bead', -16), (20.2, 'card', -18), (30.6, 'card', -15)],
 'r-vox': [(.85, 'cloth', -14), (.95, 'paper_slap', -8), (2.2, 'pencil', -15)] + M('clay', [2.35 + i * .13 for i in range(10)], -14) + M('clay', [3.95 + i * .16 for i in range(8)], -13) + [(5.8, 'cloth', -13), (6.5, 'paper_slap', -10), (9.1, 'cloth', -14)],
 'm08': [(1.0, 'settle', -14)] + M('clay', [3.7, 4.35, 5.5, 5.95, 6.3], -11) + M('stone_small', [9.4, 9.65, 9.9], -13) + M('stone_big', [10.3, 10.6], -13) + [(11.3, 'paper_slap', -10), (11.5, 'tap', -16), (14.5, 'pencil', -14), (15.3, 'pencil', -14)],
 'i-zero': [(1.0, 'paper_slap', -9)] + M('stone_small', [2.0, 2.14, 2.6], -12) + M('pencil', [2.45, 3.05], -15) + [(5.3, 'pencil', -14), (9.4, 'circle', -8), (10.6, 'card', -16)],
 'r-stones': [(.1, 'settle', -15)] + M('stone_small', [.6, 1.18, 1.64, 2.3, 2.86, 3.13, 3.4, 3.64, 3.92], -8) + M('flap', [.7, 1.28, 1.74, 2.4, 2.96, 3.23, 3.5, 3.74, 4.02], -21) + [(7.15, 'stones_slide', -11), (7.45, 'stone_big', -6), (13.9, 'settle', -13), (14.7, 'flap', -11), (15.4, 'card', -17), (17.4, 'circle', -14), (21.9, 'settle', -15)],
 'm10': M('stone_small', [7.0, 7.7, 8.2, 8.7, 8.82, 8.94, 9.06, 9.18, 9.3], -10) + M('flap', [7.1, 7.8, 8.3, 8.8, 9.4], -21) + [(12.9, 'stones_slide', -12), (13.45, 'stone_big', -8), (16.85, 'flap', -13)] + M('stone_small', [19.95, 21.2, 21.7], -10),
 'm11': [(10.4, 'settle', -15), (18.3, 'stones_slide', -12), (18.4, 'flap', -14), (19.1, 'stones_slide', -11), (19.2, 'flap', -14), (20.25, 'stone_big', -6), (20.9, 'flap', -11)],
 'i-hasa': [(0, 'grow', -20), (3.4, 'stone_small', -12), (4.8, 'card', -17), (11.0, 'stone_small', -12), (12.0, 'paper_lift', -10), (12.5, 'paper_slap', -13), (19.4, 'paper_lift', -16), (24.5, 'stones_slide', -14), (26.4, 'card', -16)],
 'm12': [(.2, 'grow', -20), (1.3, 'beads_run', -19), (5.0, 'creak', -17), (11.2, 'settle', -17)],
 'i-add': M('stone_small', [.3, .42, .54, .66, .78], -11) + [(4.5, 'card', -17), (9.5, 'tap', -14), (12.8, 'stone_small', -9), (12.95, 'stone_small', -10), (13.4, 'flap', -15), (17.8, 'tap', -14), (18.7, 'stones_slide', -13), (20.3, 'flap', -15)],
 'm13': [(.05, 'settle', -13)] + M('pencil', [4.9, 6.0, 6.2, 7.7, 8.1, 8.6, 9.1, 10.0, 11.2, 11.9, 12.6, 13.3, 14.6, 15.1], -13) + M('stone_small', [5.2, 5.4, 5.6], -15) + [(12.8, 'stones_slide', -15)],
 'm14': [(.5, 'paper_slap', -10), (1.6, 'beads_run', -13), (5.4, 'paper_slap', -11), (6.4, 'beads_run', -13), (11.2, 'el:abacus', -13, 2.0, 4.0, .3), (13.6, 'card', -17)],
 'i-dates': M('date', [4.6 + p * .28 + i * .12 for p in range(5) for i in range(3)], -13) + M('tap', [11.5, 11.9, 12.7, 13.1, 13.6], -15) + [(14.6, 'card', -13), (25.4, 'cloth', -18)],
 'm17': [(0, 'paper_slap', -9), (.5, 'pencil', -15), (1.6, 'pencil', -16)] + M('bead', [2.2, 2.45, 2.7], -16),
 'i-double': [(.05, 'settle', -11)] + M('clay', [8.1, 8.4, 9.5, 9.8, 11.8, 12.1], -13) + [(2.4, 'clay', -14), (2.7, 'clay', -14), (18.0, 'pencil', -13), (18.2, 'pencil', -13), (19.4, 'card', -13)],
 'm18': [(0, 'grow', -19), (5.8, 'creak', -15), (9.4, 'pencil', -13), (10.4, 'settle', -13)],
 'i-deal': [(.6, 'date', -13), (.8, 'date', -14)] + M('date', [14.05 + (i // 5) * 1.35 + (i % 5) * .2 for i in range(15)], -11) + [(4.2, 'card', -18), (24.4, 'card', -13)] + M('tap', [25.6 + i * .08 for i in range(5)], -18),
 'm19': [(.6, 'cloth', -11), (2.0, 'settle', -14)],
 'i-span': [(.3, 'cloth', -11), (3.0, 'cloth', -17), (7.7, 'card', -15), (9.5, 'cloth', -17), (13.5, 'card', -14)],
 'm20': [(.2, 'pencil', -16), (5.6, 'settle', -11), (7.3, 'card', -17), (8.8, 'circle', -14), (10.8, 'beads_run', -19), (12.9, 'beads_run', -19)],
 'm21': [(9.6, 'settle', -15)] + M('card', [10.25 + i * .13 for i in range(8)], -15),
 'i-earth': [(0, 'grow', -20), (2.4, 'grow', -14), (5.6, 'cloth', -15), (6.7, 'tap', -16), (8.0, 'tap', -16), (9.8, 'thread', -12), (10.4, 'thread', -14), (11.4, 'beads_run', -15), (14.1, 'weight', -10), (15.4, 'grow', -18)],
 'm22': [(8.0, 'weight', -8), (11.9, 'settle', -14), (15.0, 'settle', -13), (16.4, 'creak', -13), (21.8, 'weight', -11), (24.4, 'weight', -12), (27.6, 'tap', -14)],
 'm24': [(0, 'el:market_scale', -11, 1.5, 8.2, .4), (9.9, 'weight', -8), (11.4, 'weight', -12)],
 'r-khedive': [(0, 'el:palace_entrance', -7, 2.2, 5.2, .5), (2.35, 'paper_lift', -12), (5.1, 'cloth', -14), (5.45, 'creak', -15), (7.35, 'weight', -8), (8.5, 'x:ocean_waves/ocean_loop01.wav', -21, 0, 2.4, .5)],
 'm26': [(.1, 'paper_slap', -11)] + M('pencil', [1.35 + i * .42 for i in range(8)], -16) + [(6.8, 'box_close', -10), (9.0, 'card', -18)],
 'm27': [(0, 'grow', -20), (3.2, 'grow', -14), (4.4, 'hum_on', -21), (7.0, 'paper_lift', -14), (9.9, 'card', -17), (13.1, 'card', -17), (13.85, 'spark', -9), (13.95, 'stones_slide', -9), (15.4, 'grow', -19)],
 'i-milli': [(.05, 'weight', -12), (2.1, 'beads_run', -17), (4.9, 'beads_run', -19), (6.5, 'card', -18)],
 'm28': [(.1, 'weight', -11), (1.0, 'weight', -14), (1.85, 'creak', -17), (2.55, 'settle', -11), (3.0, 'pencil', -15), (3.7, 'circle', -14), (9.7, 'paper_slap', -11), (13.7, 'card', -18)],
 'm29': [(0, 'creak', -17), (.4, 'grow', -19), (2.6, 'creak', -17)] + M('tap', [3.4, 4.0, 4.6, 5.2], -18) + M('paper_lift', [5.4, 5.8, 6.3], -17),
 'm30': [(1.0, 'card', -12)] + M('tap', [8.0 + i * .1 for i in range(8)], -20) + [(15.5, 'cloth', -15), (23.6, 'paper_slap', -10), (23.8, 'tap', -16), (26.8, 'card', -18), (32.6, 'card', -19)],
 'i-error': M('card', [1.2, 1.5, 1.8, 2.1, 2.4, 2.7], -17) + M('flap', [5.2, 6.9, 7.8, 8.6, 9.2, 9.6], -10),
 'm31': [(.35, 'settle', -17)] + M('button_down', [2.68, 3.08, 3.68, 4.08, 4.38, 4.68, 4.88], -10) + M('button_up', [2.8, 3.2, 3.8, 4.2, 4.5, 4.8, 5.0], -17),
 'r-gear': [(0, 'grow', -20), (.75, 'grow', -15), (1.77, 'pencil', -16), (2.95, 'tap', -17), (4.75, 'settle', -11), (5.55, 'button_down', -13), (5.72, 'brass', -5), (5.95, 'button_up', -16), (6.45, 'button_down', -13), (6.62, 'brass', -5), (6.85, 'button_up', -16), (7.55, 'grow', -19)],
 'm33': [(.2, 'card', -16)] + M('tap', [.8, 1.15, 1.5, 1.85], -15) + [(2.8, 'pencil', -14)],
 'm35': [(0, 'grow', -20), (2.0, 'grow', -15), (11.9, 'grow', -19), (20.9, 'grow', -15), (32.0, 'grow', -19)] + wheels('wheels35'),
 'm36': [(0, 'grow', -20), (1.9, 'grow', -15), (7.0, 'grow', -19), (9.0, 'grow', -15), (18.6, 'grow', -19)] + wheels('wheels36'),
 'i-real': [(.2, 'settle', -12), (.4, 'el:calculating_engine', -20, .4, 3.4, .3), (8.0, 'settle', -13), (8.4, 'creak', -17)],
 'm39': [(.4, 'settle', -13), (.9, 'creak', -18), (8.6, 'settle', -13), (8.9, 'el:calculating_engine', -14, .3, 3.5, .3), (12.4, 'el:calculating_engine', -17, .3, 3.2, .3), (16.0, 'settle', -13)] + M('key', [16.8 + i * .31 for i in range(20)], -16),
 'm40': M('paper_slap', [.25 + i * 1.04 for i in range(8)], -9) + M('pencil', [.41 + i * 1.04 for i in (0, 2, 3, 4, 5, 6)], -16),
 'm41': [(.05, 'settle', -13)] + M('pencil', [.8, 1.05, 1.35, 1.6, 1.9, 2.15, 3.1, 3.35], -13) + [(7.2, 'pencil', -15)],
 'm42': [(0, 'grow', -20), (.8, 'gear_tooth', -14), (1.4, 'gear_tooth', -16), (3.7, 'card', -14), (5.2, 'cards_run', -16)],
 'm43': [(.5, 'paper_slap', -11), (3.6, 'card', -19)] + M('pencil', [11.85, 12.4, 14.65, 15.2, 17.85, 18.4], -12),
 'm44': M('pencil', [6.7, 11.6], -16), 'm56': [(1.6, 'pencil', -16)],
 'm46': [(0, 'grow', -20), (1.3, 'paper_lift', -13), (4.0, 'grow', -16), (4.65, 'cards_run', -13), (9.0, 'grow', -19), (15.2, 'paper_slap', -13), (16.4, 'grow', -16), (17.4, 'creak', -15), (23.05, 'settle', -7), (24.0, 'paper_lift', -10)] + M('settle', [25.5 + .32 * i for i in range(4)], -10) + M('paper_lift', [25.68 + .32 * i for i in range(4)], -16) + [(27.6, 'grow', -19), (31.4, 'grow', -16), (31.8, 'cards_run', -14), (33.95, 'settle', -7), (34.8, 'paper_lift', -10), (36.8, 'grow', -19), (41.5, 'grow', -16)] + M('settle', [40.6 + 1.0 + .675 + 1.35 * i for i in range(7)], -9) + M('gear_tooth', [41.0 + .225 * i for i in range(44)], -21) + [(50.2, 'grow', -19)],
 'm47': [(3.8, 'settle', -14), (3.9, 'el:hand_loom', -13, 1.0, 8.6, .5)],
 'm48': [(.05, 'settle', -12)] + M('thread', [.75 + i * .05 for i in range(0, 20, 3)], -20) + M('thread', [3.0, 3.8, 4.6, 6.0, 6.9, 8.8, 9.4], -11) + M('settle', [5.4, 7.95, 10.15], -17) + M('thread', WE, -12) + M('thread', [19.5 + r * .29 for r in range(15)], -14) + M('settle', [19.6 + r * .58 for r in range(8)], -18) + [(24.3, 'card', -15)],
 'm50': [(.3, 'paper_slap', -10), (.5, 'tap', -16), (.9, 'card', -19)],
 'm51': [(0, 'grow', -20), (3.0, 'grow', -16)] + M('weight', [4.4, 4.6, 4.8], -16) + [(9.6, 'settle', -13), (12.95, 'creak', -14), (13.4, 'gear_tooth', -10), (15.4, 'thread', -11), (16.0, 'cloth', -15), (19.5, 'gear_tooth', -13), (19.7, 'grow', -20), (22.0, 'grow', -16), (22.7, 'card', -9), (23.0, 'cards_run', -12), (23.4, 'gear_tooth', -9), (30.8, 'thread', -11), (35.0, 'gear_tooth', -13), (39.8, 'grow', -16), (42.7, 'tap', -14), (45.8, 'card', -9), (46.0, 'cards_run', -12), (46.4, 'gear_tooth', -9), (53.2, 'thread', -11), (59.4, 'grow', -19)],
 'm55': [(.1, 'settle', -14), (.2, 'el:hand_loom', -15, 7.2, 4.4, .3), (4.7, 'cards_run', -12), (5.6, 'card', -15), (6.6, 'card', -15), (7.6, 'card', -15)],
 'i-rule': [(0, 'card', -15), (.4, 'card', -19)],
 'm57': [(0, 'grow', -20)] + M('bead', [4.6 + i * .16 for i in range(8)], -17) + [(10.4, 'settle', -15), (15.4, 'box_close', -11)],
 'm58': [(2.0, 'paper_slap', -10), (2.2, 'tap', -16), (12.3, 'paper_lift', -12), (13.4, 'beads_run', -15)] + M('key', [16.2 + i * .1 for i in range(10)], -19) + [(17.6, 'weight', -13)],
 'fix2': [(.08, 'paper_slap', -8), (.5, 'pencil', -14), (1.4, 'pencil', -15), (1.7, 'el:calculating_engine', -17, .4, 3.4, .4), (6.5, 'paper_lift', -13)],
 'm61': [(0, 'grow', -18), (.2, 'el:calculating_engine', -20, .4, 3.4, .4), (3.6, 'el:calculating_engine', -20, .4, 3.4, .4), (7.0, 'el:calculating_engine', -20, .4, 3.4, .4)] + M('brass', [1.9, 3.4, 4.7, 6.0, 7.4, 9.2], -13) + [(13.4, 'cloth', -13), (13.8, 'el:punched_cards', -13, .4, 5.4, .4), (16.4, 'card', -11), (19.4, 'el:punched_cards', -16, .4, 5.4, .5), (25.6, 'cloth', -17)],
 'm62': [(.05, 'paper_slap', -11), (1.4, 'el:hand_loom', -17, 8.6, 4.2, .4), (1.6, 'card', -19), (2.6, 'card', -19)],
 'i-name': [(.05, 'card', -12), (4.15, 'flap', -8), (4.5, 'gear_tooth', -13), (6.4, 'card', -19), (7.0, 'pencil', -13), (7.4, 'settle', -13)],
 'm65': [(.05, 'settle', -15)],
 'm66': [(1.2, 'stone_small', -8), (2.3, 'clay', -10), (3.7, 'weight', -11), (5.4, 'brass', -9), (8.5, 'card', -9), (10.8, 'settle', -8)],
 'm67': [(.35, 'grow', -15), (.7, 'brass', -11), (1.5, 'beads_run', -13), (2.3, 'card', -11), (3.1, 'key', -10), (5.2, 'grow', -19)],
 'm68': M('stone_small', [.2, .32, .44, .56, .68], -16) + [(6.8, 'stones_slide', -9), (9.2, 'tap', -13), (9.95, 'tap', -13), (11.1, 'weight', -13), (13.6, 'creak', -15)] + M('weight', [16.6, 17.4, 18.3, 19.3], -9),
 'm69': [(0, 'grow', -20)] + sum([[(t, 'box_close', -10), (t + .35, 'tap', -14)] for t in (2.6, 5.2, 7.5, 9.8, 12.4)], []),
 'm70': [(0, 'grow', -20)] + M('settle', [3.4, 6.7, 7.6, 8.0], -14) + [(8.6, 'stone_small', -9), (10.5, 'cloth', -18), (11.2, 'pencil', -18)],
 'm71': [(6.8, 'grow', -18), (7.0, 'beads_run', -18), (10.6, 'settle', -12), (11.35, 'creak', -14), (12.1, 'thread', -13), (12.85, 'settle', -13)],
 'i-verse': [(.3, 'pencil', -19), (1.8, 'pencil', -19)],
 'm73': [(.1, 'settle', -15), (.2, 'el:punched_cards', -15, .4, 4.0, .4), (4.4, 'card', -16), (8.0, 'cloth', -17), (10.8, 'el:relay_room', -20, 4, 9.4, .6), (15.4, 'settle', -15)],
 'm75': [(.1, 'el:match_candle', -10, 1.2, 4.0, .5), (4.55, 'el:knife_switch_bulb', -7, 1.05, 1.6, .2), (4.9, 'hum_on', -20)],
 'm76': [(2.35, 'el:relay_room', -20, 6, 2.0, .3), (2.45, 'paper_slap', -11), (4.3, 'box_close', -10), (4.82, 'key', -11), (4.9, 'key', -13), (4.99, 'key', -12), (5.32, 'flap', -11), (6.5, 'tap', -12), (7.42, 'cloth', -14)],
 'r-ask': [(0, 'hum_on', -19), (.25, 'pencil', -12), (.65, 'pencil', -13)] + M('bead', [1.06 + i * .07 for i in range(11)], -22) + M('key', [1.86 + i * .09 for i in range(11)], -17) + M('paper_slap', [4.0, 4.85, 5.7], -13) + M('pencil', [4.35, 5.2, 6.05], -17),
 **{f'sep{n}': [(0, 'el:gear_on_wood', -11, 1.4, 1.55, .15), (1.42, 'el:gear_on_wood', -6, 3.9, .9, .1), (1.5, 'card', -13)] for n in range(2, 9)},
 'r-outro': [(4.6, 'cloth', -16)] + M('settle', [5.35, 5.57, 5.79, 6.01], -15) + [(13.9, 'cloth', -16), (14.6, 'box_open', -13)] + M('paper_lift', [15.75 + i * .75 for i in range(4)], -11) + [(19.1, 'cloth', -16), (24.1, 'cloth', -18), (32.3, 'cloth', -16), (34.95, 'button_down', -7), (35.0, 'stone_small', -8), (36.3, 'glass', -8), (36.32, 'stone_small', -13)],
}
def limit(x, top=10 ** (-1.5 / 20)):
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    w = int(R * .005); g = np.minimum(1, top / np.maximum(maximum_filter1d(np.abs(x).max(1), 2 * w + 1), 1e-9)); return (x * uniform_filter1d(g, w)[:, None]).astype('float32')
def durs():
    import re; s = open(RAM + 'index.tsx', encoding='utf8').read(); d = {k: int(v) / 30 for k, v in re.findall(r"\['([\w-]+)', \w+, (\d+)\]", s)}; d.update({f'sep{n}': 3.0 for n in range(2, 9)}); return d
def mix(ev, dur, music=None, extra=None):
    n = round(dur * R); y = np.zeros((n, 2), 'float32')
    for e in ev:
        t, s, db = e[:3]; x = get(s)
        if len(e) > 3: a, l, f = e[3:]; x = x[int(a * R):int((a + l) * R)].copy(); q = min(len(x) // 2, int(f * R)); x[:q] *= np.linspace(0, 1, q)[:, None]; x[-q:] *= np.linspace(1, 0, q)[:, None]
        x = x * 10 ** (db / 20) / max(1e-9, np.abs(x).max()); i = max(0, round(t * R)); x = x[:n - i].copy(); q = min(len(x), int(.06 * R)); x[-q:] *= np.linspace(1, 0, q)[:, None]; y[i:i + len(x)] += x
    if music:      # (file, from second, peak dB, [(second, gain 0..1), ...])
        f, a, db, K = music; x = rd(LIB + 'music/' + f)[int(a * R):int(a * R) + n]; x = x * 10 ** (db / 20) / np.abs(x).max(); g = np.interp(np.arange(len(x)) / R, *zip(*K)); y[:len(x)] += x * g[:, None]
    for t, p, db in extra or []: x = rd(p); x = x * 10 ** (db / 20) / np.abs(x).max(); i = round(t * R); x = x[:n - i]; y[i:i + len(x)] += x
    return y
MUSIC = {'r-outro': ('M10_pizzicato_mischief/pizzicato_mischief_reel60.wav', 0, -8, [(0, 0), (.05, 1), (24.0, 1), (26.0, .12), (31.6, .12), (32.6, 1), (40.6, 1), (42.35, 0)])}
if __name__ == '__main__':
    D = durs(); names = sys.argv[2:] or list(CLIPS); os.makedirs(sys.argv[1], exist_ok=True)
    for c in names:
        assert all(e[0] < D[c] for e in CLIPS[c]), (c, D[c]); y = limit(mix(CLIPS[c], D[c], MUSIC.get(c))); sf.write(f'{sys.argv[1]}/{c}.wav', y, R, subtype='PCM_24'); print(c, f'{D[c]:.1f}s', len(CLIPS[c]), 'sounds, peak', round(20 * np.log10(np.abs(y).max() + 1e-9), 1))
