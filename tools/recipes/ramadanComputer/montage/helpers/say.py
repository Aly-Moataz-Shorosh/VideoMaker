"""His words by second: RAM_EP=1 python say.py 2036 2056 [shift]      seconds of HIS cut. The words come from the episode's folder, or from knowledge/transcripts/ when the episode is already on the hard disk."""
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from ep import EP, E, P
import json,sys; sys.stdout.reconfigure(encoding='utf-8')
w=json.load(open(next(q for q in (E+'/montage_work/src/ep_words.json',P+f'/knowledge/transcripts/ep{int(EP[2:]):02d}/data/ep_words.json') if _o.path.exists(q)),encoding='utf8')); a,b=float(sys.argv[1]),float(sys.argv[2]); z=float(sys.argv[3]) if len(sys.argv)>3 else 0
k=[q for q in w[0] if isinstance(w[0][q],list)][0]
for s in w:
    if s['e']>a and s['s']<b: print(round(s['s']-z,1),' '.join(f"{x[0].strip()}[{x[1]-z:.1f}]" for x in s[k] if a<=x[1]<b))
