"""OVERLAP LAW check for comp `fatek-episode` (Aly 2026-11-23 + ep01 note «take care from overlap»).
Boxes = the fixed layout of src/fatek/Episode.tsx (keep both in sync) + text widths estimated per character.
Usage: python check_overlap_fatek.py <props.json>   -> prints every overlap / out-of-safe-area and 'OVERLAPS 0' when clean."""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
P = json.load(open(sys.argv[1], encoding='utf-8'))
SAFE = (96, 30, 1824, 1032)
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
    chk(f'item {n} studio', {'lower3': (1824 - w, 862, 1824, 958), 'cartoon hands+mug': (700, 680, 1560, 805)})
    if w > 1728 or sw > 1728: print(f'item {n}: lower third too wide'); bad += 1
    tl = tw(s['title'], 58) + 120 + (70 if s.get('logo') else 0)
    boxes = {'title': (1824 - tl, 66, 1824, 136), 'source': (1824 - tw(s['src'], 22, .5), 140, 1824, 172),
             'page': (100, 186, 1176, 914), 'facts': (1230, 196, 1824, 656), 'circle': (1515, 673, 1765, 923)}
    if s.get('qrs'): boxes['qr'] = (1240, 712, 1400, 872)          # logos hide once a QR shows (same slot)
    elif s.get('logos'): boxes['logo'] = (1236, 700, 1492, 850)
    if s.get('badges'): boxes['badge'] = (110, 138, 110 + max(tw(bd['text'], 32) for bd in s['badges']) + 50, 182)   # one badge at a time
    boxes['captions'] = (210, 972, 1710, 1030)
    chk(f'item {n}', boxes)
    if s.get('logos') or s.get('badges'):
        sb = {'lower3': (1824 - (tw(s['title'], 38) + 130), 862, 1824, 958), 'studio logo': (830, 96, 1090, 216), 'captions': (210, 972, 1710, 1030)}
        for bd in s.get('badges', []): sb['studio badge'] = (420, 110, 420 + tw(bd['text'], 34) + 50, 162)
        chk(f'item {n} studio+', sb)
    for x in s['facts']:                                              # each card must fit its column width (wrap max 2 lines)
        if tw(x['big'], 38 if len(x['big']) > 18 else 46) > 2 * 540: print(f'item {n}: fact too long «{x["big"]}»'); bad += 1
print('OVERLAPS', bad)
