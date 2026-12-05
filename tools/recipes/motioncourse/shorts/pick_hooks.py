"""Hooks picked BY HAND (review 1, 2026-12-06) for the shorts whose transcript sentences were too long: (first words, last words) of
the phrase as Whisper wrote it -> MP3 range (cut in the quiet valley) -> work/shorts/hookw_NN.json, read by make_mc.hook_from_words.
None = no spoken hook (nothing strong enough). python -X utf8 pick_hooks.py  -> then make_mc.py <ids>"""
import json, sys
import make_mc as m
from mc_plan import PLAN
HOOKW = {
    '01': ('فالرسومات دي', 'هو Graphics'),                 # «الرسومات دي تعتبر كتابة.. ترجمتها الحرفية هي Graphics»
    '02': ('لو أنا هحرق', 'من الأوله جديد'),                # «لو هحرك علاء الدين.. هرسمه من الأول جديد»
    '05': ('عشرة في عشرة', 'زي الفل'),                     # 10x10 / 50x50 / 100x100 «زي الفل»
    '06': ('صورتلي 24 صورة', 'مش هلحق'),
    '09': ('في البليمير', 'تريم'),                          # «في البريمير أغلب الشغل عبارة عن تريم»
    '15': ('لو انا كبرت', 'مش هتبكسل'),                    # «كبرت الشاشة ألف سنة.. مش هتبكسل»
    '17': ('فلو جيت', 'مش عايز كده'),
    '26': ('الافكتات اللي', 'layer text'),
    '27': ('لو اتحكمت', 'بالشكل ده'),
    '36': ('كل الريبيتر', 'اوبرلاب'),
    '41': ('وتقدر', 'مختلفة'),                              # «قطات كتير وكل واحدة فيها سرعة مختلفة»
    '48': ('دلوقتي الـ', 'فيه 3D'),                         # «الـ After Effects الحديث بقى فيه 3D»
    '53': None,
    '55': ('فانت كده', 'اسهل ما يكون'),
    '56': ('تجربوا', 'من الكورس'),                          # «تجربوا تعملوا فيديو كمشروع تخرج لكم من الكورس»
}
norm = lambda s: s.replace('.', '').replace('،', '').replace('?', '').replace('؟', '').strip()
for pid, sel in HOOKW.items():
    if sys.argv[1:] and pid not in sys.argv[1:]: continue
    cache = m.WORK / f'hookw_{pid}.json'
    if sel is None: json.dump(None, open(cache, 'w')); print(pid, 'no hook'); continue
    row = next(r for r in PLAN if r[0] == pid); _, v, title, rng, typ, kw = row
    pieces = json.load(open(m.WORK / 'closing_pieces.json')) if v == 26 else m.pick(pid, v, rng, kw)
    p = json.load(open(m.WORK / f'props_{pid}.json', encoding='utf-8'))
    body = p['voice'][1:] if p['hookD'] > 0 else p['voice']
    words = json.load(open(m.WORK / f'words_{pid}.json', encoding='utf-8'))
    def mp3(x):
        for k, vv in enumerate(body):
            if vv['at'] <= x <= vv['at'] + vv['d']: return pieces[k][0] + x - vv['at']
    W = [dict(w=norm(w['w']), a=mp3(w['start']), b=mp3(w['end'])) for w in words if w['start'] >= p['hookD']]
    W = [w for w in W if w['a'] is not None and w['b'] is not None]
    s0, s1 = sel[0].split(), sel[1].split()
    hit = None
    for i in range(len(W)):
        if [w['w'] for w in W[i:i + len(s0)]] != s0: continue
        for j in range(i, len(W)):
            if W[j]['b'] - W[i]['a'] > 8.5: break
            if [w['w'] for w in W[j - len(s1) + 1:j + 1]] == s1: hit = (i, j); break
        if hit: break
    if not hit: print(pid, 'NOT FOUND', sel); continue
    i, j = hit; a, b = W[i]['a'], W[j]['b']
    h = (a - 0.12, b + 0.15) if v == 26 else (m.valley(a, a - 0.25, a - 0.02), m.valley(b, b + 0.05, b + 0.3))
    json.dump(h, open(cache, 'w'))
    print(pid, f'{h[1] - h[0]:.1f}s', ' '.join(w['w'] for w in W[i:j + 1]))
