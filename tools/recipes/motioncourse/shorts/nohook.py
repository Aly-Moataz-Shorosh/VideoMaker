"""Aly 2026-12-06 (review 1, note 8): «الجليتش شكله مش مريح. خلاص شغل ال video بدون hook احسن» -> the shorts start from their own
beginning: no hook sentence, no rewind, no result-first scene. Strips the hook out of existing props WITHOUT re-transcribing (the body
words are the same, only shifted by hookD) and writes the words .sig so make_mc.py (NOHOOK = True) will not redo Whisper.
python -X utf8 nohook.py [ids]"""
import json, sys
from make_mc import WORK

FIRST_MIN = 8.0          # first explainer not before 8 s


def strip(pid):
    pf = WORK / f'props_{pid}.json'
    p = json.load(open(pf, encoding='utf-8'))
    H = p['hookD']
    if H > 0:
        sh = lambda x: round(x - H, 3)
        p['voice'] = [dict(v, at=sh(v['at'])) for v in p['voice'][1:]]
        p['shots'] = [dict(s, at=sh(s['at'])) for s in p['shots'][1:]]
        p['words'] = [dict(w, start=round(w['start'] - H, 2), end=round(w['end'] - H, 2)) for w in p['words'] if w['start'] >= H - 0.05]
        p['pills'] = [dict(q, t=sh(q['t'])) for q in p['pills'] if q['t'] >= H]
        p['sfx'] = [dict(s, t=sh(s['t'])) for s in p['sfx']
                    if not any(k in s['file'] for k in ('swoop_down', 'rewind', 'pop_2')) and s['t'] - H >= 0]
        p['scenes'] = [dict(s, t=sh(s['t'])) for s in p['scenes'] if s['phase'] != 9]
        if p['end']: p['end']['at'] = sh(p['end']['at'])
        p['duration'] = sh(p['duration'])
    else:
        p['scenes'] = [s for s in p['scenes'] if s['phase'] != 9]
        p['sfx'] = [s for s in p['sfx'] if not any(k in s['file'] for k in ('swoop_down', 'rewind', 'pop_2'))]
    total = p['end']['at'] if p['end'] else p['duration']
    sc = p['scenes']
    if sc and sc[0]['t'] < FIRST_MIN:                    # first explainer moves to 8 s (its whoosh pair moves too)
        old = sc[0]['t']; sc[0]['t'] = FIRST_MIN
        for s in p['sfx']:
            if abs(s['t'] - old) < 0.01: s['t'] = FIRST_MIN
            elif abs(s['t'] - (old + sc[0]['d'])) < 0.01: s['t'] = round(FIRST_MIN + sc[0]['d'], 2)
        if len(sc) > 1 and sc[1]['t'] < sc[0]['t'] + sc[0]['d'] + 14:
            drop = sc.pop(1)
            p['sfx'] = [s for s in p['sfx'] if not (abs(s['t'] - drop['t']) < 0.01 or abs(s['t'] - drop['t'] - drop['d']) < 0.01)]
    p['hook'], p['hookD'], p['hookShow'] = '', 0, 0
    json.dump(p, open(pf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(p['words'], open(WORK / f'words_{pid}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    (WORK / f'words_{pid}.sig').write_text(json.dumps([[v['file'], v['at']] for v in p['voice']]))
    print(pid, f'{p["duration"]:.1f}s', 'scenes', [(s['t'], s['d']) for s in p['scenes']])


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted(f.stem[6:] for f in WORK.glob('props_*.json'))
    for pid in ids: strip(pid)
