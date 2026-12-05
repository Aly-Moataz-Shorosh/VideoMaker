"""Props for a «فاتك إيه؟» vertical reel cut from one episode item (comp fatek-reel, src/fatek/Reel.tsx). Zero HeyGen credits:
same presenter render + voice as the episode (vFrom of the item), shots/facts/logos/QRs/captions of that item, CTA end card.
Usage: python make_reel_ep02.py <episode props.json> <item n> <out props.json> [episode QR png in public]"""
import json, os, shutil, sys
sys.stdout.reconfigure(encoding='utf-8')
src, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
qr = sys.argv[4] if len(sys.argv) > 4 else ''
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, '..', '..', '..', 'motion-library', 'public')
P = json.load(open(src, encoding='utf-8'))
it = [s for s in P['segs'] if s['kind'] == 'item' and s.get('n') == n][0]
a, d = it['from_'], it['dur']
shots = []
for k, s in enumerate(it['shots']):
    x = dict(at=0 if k == 0 else s['at'], src=s['src'])                 # first picture from frame 0 (visual first frame), not after the studio head
    if s.get('video'): x.update(video=True, vfrom=s.get('vfrom', 0))
    shots.append(x)
caps = [dict(from_=c['from_'] - a, to=min(c['to'], a + d) - a, words=[dict(t=w['t'] - a, w=w['w']) for w in c['words']])
        for c in P['caps'] if a <= c['from_'] < a + d - 15]          # a caption starting in the last 0.5 s belongs to the next item
lead = [c for c in P['caps'] if a - 60 <= c['from_'] < a]                 # the item's first words: the episode maps them onto the sting (1 frame),
if lead and caps:                                                            # but the reel starts on them -> show that block from frame 0
    c = lead[-1]; e = caps[0]['from_']; n = len(c['words'])
    caps.insert(0, dict(from_=0, to=e, words=[dict(t=round(k * e / max(1, n)), w=w['w']) for k, w in enumerate(c['words'])]))
ep = os.path.basename(os.path.dirname(P['presenter']))                     # e.g. ep02
thumb_pub = f'projects/fatek/{ep}/{ep}_thumb.jpg'
R = dict(presenter=P['presenter'], voice=P['voice'], bed='projects/fatek/bed_A.wav', vFrom=it['vFrom'], dur=d,
         title=it['title'], src=it['src'], shots=shots, facts=it.get('facts', []), logos=it.get('logos', []), qrs=it.get('qrs', []), caps=caps,
         end=dict(thumb=thumb_pub, qr=qr, name=f'فاتك إيه؟ · الحلقة {int(ep[2:])}', count='فيها 16 خبر',
                  line='لو عايز تشوف النشرة بتاعت الأسبوع كاملة، خش على الحلقة من الـ QR ده', dur=150))
json.dump(R, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('reel', it['title'], '| frames', d, '+', R['end']['dur'], '| caps', len(caps), '| shots', len(shots), '| qr', qr or '(none yet)')
if not os.path.exists(os.path.join(PUB, thumb_pub)): print('!! copy the episode thumbnail to public/' + thumb_pub)
