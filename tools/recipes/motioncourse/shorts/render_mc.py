"""Render the motion-course shorts (comp mc-short, style 32) -> output/shorts/NN_slug.mp4, levelled to -16 LUFS (two-pass loudnorm,
linear) and compressed (CRF 23). Bundle once with the slim public (motion-library/mcpub.sh <all ids>) into out/mcbundle first.
python -X utf8 render_mc.py [ids...]      (skips shorts whose final file exists; --force to redo)"""
import json, os, re, subprocess, sys, pathlib
ROOT = pathlib.Path(r'E:/root/output/_claude/Aly Shorosh - Content Creator/automations/video-maker')
ML = ROOT / 'motion-library'
P = ROOT / 'projects/2026-10-20 youtube motionGraphics course'
WORK, OUT = P / 'work/shorts', P / 'output/shorts'
RAW = pathlib.Path('D:/Temp/mc_raw'); TMP = pathlib.Path('D:/Temp/mc_tmp')
# review rounds write to a NEW folder (old versions are kept): --v2 -> output/shorts/v2 + D:/Temp/mc_raw/v2
if '--v2' in sys.argv: OUT, RAW = OUT / 'v2', RAW / 'v2'
# Aly 2026-12-06: «اعمل افضل فيديوهات بس مش كله و حطهملي في فولدر خاص» -> the BEST shorts only, renumbered 01.. in course order
# review 2 (2026-12-06, B1-B29): 01 + 56 out, 42 shorts in course order (57 = Roto Brush, sits after 46)
# review 3 (2026-12-06, C12/C14): 57 out (its Roto Brush part is now the start of 46), NEW 58 stabilizer after 55 -> still 42
BEST = ['07', '08', '09', '10', '11', '13', '14', '15', '16', '18', '19', '20', '21', '22', '23', '24', '25', '27', '28', '29', '30', '31',
        '32', '33', '34', '35', '36', '38', '39', '42', '43', '44', '45', '46', '47', '48', '49', '52', '53', '54', '55', '58']
BEST_DIR = 'أفضل الشورتس'
if '--best' in sys.argv: OUT, RAW = OUT / BEST_DIR, RAW / 'best'
def final_name(pid):
    n = f'{BEST.index(pid) + 1:02d}' if '--best' in sys.argv else pid
    return f'{n}_{SLUG[pid]}'
# file names (scene names of src/mcshort/scenes*.tsx)
SLUG = {'01': 'history', '02': 'animation-types', '03': 'graphic-plus-motion', '04': 'design-rules', '05': 'resolution', '06': 'frame-rate',
        '07': 'ae-interface', '08': 'new-composition', '09': 'timeline-layers', '10': 'anchor-point', '11': 'keyframes', '12': 'info-panel',
        '13': 'auto-orient', '14': 'render', '15': 'raster-vs-vector', '16': 'layers', '17': 'psd-to-ae', '18': 'vector-sublayers', '19': 'vector-zoom',
        '20': 'mood-board', '21': 'keyframe-types', '22': 'speed-graph', '23': 'value-graph', '24': 'motion-blur', '25': 'arabic-text',
        '26': 'effects-presets', '27': 'text-on-path', '28': 'source-text', '29': 'typewriter', '30': 'text-animator', '31': 'wave',
        '32': 'parenting-null', '33': 'pen-tool', '34': 'morph', '35': 'fill-stroke', '36': 'repeater', '37': 'breakdown', '38': 'track-matte',
        '39': 'masks', '40': 'harry-potter', '41': 'time-remap', '42': 'puppet-pin', '43': 'duik-rubberhose', '44': 'reference', '45': 'chroma-key',
        '46': 'rotoscoping', '47': '3d-layers', '48': '3d-plugins', '49': 'lip-sync', '50': 'blending-modes', '51': 'layer-styles', '52': 'workflow',
        '53': 'plugins', '54': 'content-aware-fill', '55': 'tracking', '56': 'course-closing', '57': 'roto-brush', '58': 'stabilize'}


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode: raise RuntimeError(r.stderr.decode('utf-8', 'ignore')[-1200:])
    return r.stderr.decode('utf-8', 'ignore')


def render(pid, force=False):
    final = OUT / f'{final_name(pid)}.mp4'
    if final.exists() and not force: print(pid, 'exists'); return
    RAW.mkdir(parents=True, exist_ok=True); TMP.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    raw = RAW / f'{pid}.mp4'
    env = dict(os.environ, TEMP=str(TMP), TMP=str(TMP))
    run(['npx.cmd' if os.name == 'nt' else 'npx', 'remotion', 'render', 'out/mcbundle', 'mc-short', str(raw), f'--props={WORK / f"props_{pid}.json"}',
         '--concurrency=6', '--timeout=240000', '--crf=18', '--log=error'], cwd=ML, env=env)
    st = run(['ffmpeg', '-hide_banner', '-i', str(raw), '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'])
    m = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-af', ln + ',aresample=48000', '-c:v', 'libx264', '-crf', '23', '-preset', 'medium',
         '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(final)])
    for f in TMP.glob('*'):
        subprocess.run(['cmd', '/c', 'rmdir', '/s', '/q', str(f)] if f.is_dir() else ['cmd', '/c', 'del', '/q', str(f)], capture_output=True)
    print(pid, 'done', final.name, flush=True)


if __name__ == '__main__':
    ids = [a for a in sys.argv[1:] if not a.startswith('--')] or (BEST if '--best' in sys.argv else sorted(SLUG))
    for pid in ids:
        try: render(pid, '--force' in sys.argv)
        except Exception as e: print(pid, 'FAILED', str(e)[-600:], flush=True)
