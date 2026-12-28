"""Check a finished export: every frame decoded (errors, black, frozen), loudness, and one sheet of frames.

    python check_export.py picture <video> [parts=6]     decode errors, black > 0.3 s, still picture > 4 s
    python check_export.py sound   <video>               loudness, peak, silence > 1.5 s
    python check_export.py sheet   <video> <out.jpg> 12 95.5 ...    frames at these seconds
"""
import re, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
t = lambda s: f'{int(s // 60):02d}:{s % 60:05.2f}'
run = lambda a: sp.run(a, capture_output=True, text=True, encoding='utf8', errors='replace').stderr
length = lambda v: float(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout)

def picture(v, parts=6):
    d = length(v); n = int(parts); step = d / n
    def one(i):
        o = run(['ffmpeg', '-hide_banner', '-nostats', '-ss', f'{i * step:.3f}', '-t', f'{step + .5:.3f}', '-i', v, '-an', '-vf',
                 'scale=480:-2,blackdetect=d=0.3:pix_th=0.06,freezedetect=n=0.0004:d=4', '-f', 'null', '-'])
        fr = re.findall(r'frame=\s*(\d+)', o); b = [(float(x) , float(y)) for x, y in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', o)]
        z = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', o)]; q = [float(x) for x in re.findall(r'freeze_duration: ([\d.]+)', o)]
        bad = [l for l in o.splitlines() if re.search(r'error|corrupt|invalid|concealing|missing', l, re.I)]
        return i * step, fr[-1] if fr else 0, b, list(zip(z, q + [None] * (len(z) - len(q)))), bad
    with ThreadPoolExecutor(n) as p: res = list(p.map(one, range(n)))
    print('length', t(d), 'frames decoded', sum(int(r[1]) for r in res), '(parts overlap by half a second)')
    for s, fr, b, z, bad in res:
        for x, y in b: print('black ', t(s + x), t(s + y))
        for x, q in z: print('still ', t(s + x), f'{q:.1f} s' if q else 'to the end of the part')
        for l in bad[:5]: print('ERROR ', t(s), l)
    print('decode errors', sum(len(r[4]) for r in res))

def sound(v):
    o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', v, '-vn', '-af', 'silencedetect=n=-55dB:d=1.5,ebur128=peak=true:framelog=quiet,astats=measure_perchannel=none', '-f', 'null', '-'])
    for a, b in re.findall(r'silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+)', o): print('quiet ', t(float(a)), t(float(b)))
    print('\n'.join(l.strip() for l in o.splitlines() if re.search(r'I: |LRA:|Peak:|Peak level|Number of samples|error', l)))

def sheet(v, out, *at):
    a = ['ffmpeg', '-v', 'error', '-y']
    for s in at: a += ['-ss', s, '-i', v]
    n = len(at); w = 4; f = ''.join(f'[{i}:v]trim=end_frame=1,scale=640:-2[a{i}];' for i in range(n))
    f += ''.join(f'[a{i}]' for i in range(n)) + f'xstack=inputs={n}:fill=black:layout=' + '|'.join(f'{640 * (i % w)}_{360 * (i // w)}' for i in range(n))
    print(run(a + ['-filter_complex', f, '-frames:v', '1', '-q:v', '3', out]) or out)

{'picture': picture, 'sound': sound, 'sheet': sheet}[sys.argv[1]](*sys.argv[2:])
