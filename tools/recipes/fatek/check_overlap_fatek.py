"""OVERLAP LAW check for comp `fatek-episode` (Aly 2026-11-23 + ep01 note «take care from overlap»).
Boxes = the fixed layout of src/fatek/Episode.tsx (keep both in sync) + text widths estimated per character.
Usage: python check_overlap_fatek.py <props.json>   -> prints every overlap / out-of-safe-area and 'OVERLAPS 0' when clean."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
P = json.load(open(sys.argv[1], encoding='utf-8'))
SAFE = (96, 60, 1824, 960)
def inter(a, b): return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
def tw(text, px, k=.52): return len(text) * px * k                    # Safaa / Cairo average glyph width
bad = 0
def chk(name, boxes):
    global bad
    ks = list(boxes)
    for i, a in enumerate(ks):
        b0 = boxes[a]
        if b0[0] < SAFE[0] - 1 or b0[1] < SAFE[1] - 1 or b0[2] > SAFE[2] + 1 or b0[3] > SAFE[3] + 1:
            print(f'{name}: {a} outside safe area {b0}'); bad += 1
        for b in ks[i + 1:]:
            if inter(b0, boxes[b]): print(f'{name}: {a} x {b}'); bad += 1
for s in P['segs']:
    if s['kind'] == 'hook':
        for l in s['lines']:
            w = min(1680, tw(l['text'], 92) + 140); lines = 1 + int(tw(l['text'], 92) // 1540)
            chk('hook', {'line': (960 - w / 2, 330, 960 + w / 2, 330 + 80 + lines * 115), 'circle': (1515, 673, 1765, 923)})
    if s['kind'] != 'item': continue
    n = s['n']
    # studio head: title ONLY at the bottom (Aly note 4), one line, centred on the desk front, inside the safe area
    w = tw(s['title'], 38) + 130; sw = tw('المصدر: ' + s['src'], 22, .5) + 40
    chk(f'item {n} studio', {'lower3': (960 - w / 2, 862, 960 + w / 2, 958), 'cartoon hands+mug': (700, 680, 1560, 805)})
    if w > 1728 or sw > 1728: print(f'item {n}: lower third too wide'); bad += 1
    tl = tw(s['title'], 58) + 120 + (70 if s.get('logo') else 0)
    boxes = {'title': (1824 - tl, 66, 1824, 136), 'source': (1824 - tw(s['src'], 22, .5), 140, 1824, 172),
             'page': (96, 196, 1176, 916), 'facts': (1230, 196, 1824, 656), 'circle': (1515, 673, 1765, 923)}
    if s.get('qr'): boxes['qr'] = (1240, 712, 1400, 872)
    chk(f'item {n}', boxes)
    for x in s['facts']:                                              # each card must fit its column width (wrap max 2 lines)
        if tw(x['big'], 38 if len(x['big']) > 18 else 46) > 2 * 540: print(f'item {n}: fact too long «{x["big"]}»'); bad += 1
print('OVERLAPS', bad)
