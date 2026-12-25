"""The sentences written on every drawing, with its line and the next one: does the picture say the conclusion too early? python record/review/labels.py 7 8"""
import sys,re,importlib,html
sys.path.insert(0,"record"); sys.stdout.reconfigure(encoding="utf8")
for n in map(int,sys.argv[1:]):
    e=importlib.import_module(f"ep{n:02d}"); R=[x for _,r in e.S for x in r]
    for i,x in enumerate(R):
        if len(x)<3: continue
        lab=[html.unescape(m) for m in re.findall(r"<text[^>]*>([^<]*)</text>",x[2])]
        lab=[l for l in lab if re.search("[\u0621-\u064a]",l) and len(l.split())>=2]
        if lab: print(f"[{n}.{i+1}] {x[0][-95:]}\n    رسمة: {' | '.join(dict.fromkeys(lab))}\n    بعده: {(R[i+1][0] if i+1<len(R) else '')[:85]}")
