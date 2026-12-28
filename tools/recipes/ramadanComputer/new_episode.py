"""Start episode N of «كومبيوتر من الصفر»:   python new_episode.py 2
Makes input/epN with the shared things in it (series colour, depth picture, correction card), empty plan / sounds files for it, and prints what to do next. Writes over nothing."""
import os, sys, shutil
sys.stdout.reconfigure(encoding='utf-8'); N = int(sys.argv[1]); H = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(os.path.join(H, '..', '..', '..')); P = os.path.join(V, 'projects', '2026-12-07 youtube ramadanComputer')
E = os.path.join(P, 'input', f'ep{N}'); S = os.path.join(P, 'knowledge', 'shared_montage'); M = os.path.join(H, 'montage')
for d in ('montage_media', 'montage_work/ex', 'montage_work/src', 'montage_work/luts', 'assets/films', 'assets/templates', 'assets/thumbnail'): os.makedirs(os.path.join(E, d), exist_ok=True)
os.makedirs(os.path.join(P, 'output', f'ep{N:02d}'), exist_ok=True); os.makedirs(os.path.join(P, 'knowledge', 'transcripts', f'ep{N:02d}', 'data'), exist_ok=True)
os.makedirs(os.environ.get('RAM_TMP', 'G:/Temp/ram'), exist_ok=True)      # my work folder; it is deleted after every episode
def bring(a, b):
    b = os.path.join(E, b)
    if not os.path.exists(b): shutil.copy2(os.path.join(S, a), b)
    print('  ', os.path.relpath(b, P))
print('shared things:'); bring('colour_series.cube', 'montage_media/colour_series.cube'); bring('depth.png', 'montage_media/depth.png'); bring('colour_series_as_premiere.cube', 'montage_work/luts/series_as_premiere.cube'); bring('correction_card.aep', 'assets/templates/correction_card.aep')
def make(name, text):
    f = os.path.join(M, name)
    if os.path.exists(f): print('   already there:', name); return
    open(f, 'w', encoding='utf-8', newline='\n').write(text); print('   made:', name)
print('code of the episode:')
make(f'plan_ep{N}.py', f'"""Episode {N}: every marker as one row, like plan_ep1.py (read its first lines and C there).\nC = [(scene id, second of HIS cut, length, style, marker number or \'idea\', \'alpha\' | \'full\'), ...]      ids start with e{N}-, so episode 1 stays as it is\nSEP = [(second, number, \'line one|line two\'), ...]      the separators"""\nC = []\nSEP = []\n')
make(f'sounds_ep{N}.py', f'"""Episode {N}: the sound of every scene. Copy the engine (rd, get, mix, limit, R, RAM, LIB) and the way of writing events from sounds_ep1.py; sounds come from brand/sound-library first."""\nfrom sounds_ep1 import *      # the engine; the events below are this episode\'s own\n')
print(f'''next:
 1. he puts the recording, his cut "ep{N} edited.prproj" (with markers) and instrustions.txt in  input/ep{N}/
 2. export RAM_EP={N}
 3. words: python tools/transcribe.py <recording or light copy> <input/ep{N}/montage_work/src>      cut and markers: python montage/timeline.py "<ep{N} edited.prproj>" "<input/ep{N}/montage_work>"
 4. list ALL markers + his notes as numbered rows in knowledge/montage_notes.md (new block «الحلقة {N}»), plan them in plan_ep{N}.py, stills first
 5. build: copy build_ep1.py to build_ep{N}.py and change what belongs to episode 1 (intro frame 4362, end second, gaps, lone sounds). Later his edits: edit_ep1.py + round2.py the same way
 rules and gates: .claude/skills/ramadan-computer/SKILL.md, look docs/48, Premiere and export docs/47''')
