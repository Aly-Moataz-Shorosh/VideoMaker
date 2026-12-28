import json,sys
w=json.load(open('G:/Temp/ram/ep_words.json',encoding='utf8')); a,b=float(sys.argv[1]),float(sys.argv[2]); z=float(sys.argv[3]) if len(sys.argv)>3 else 0
k=[q for q in w[0] if isinstance(w[0][q],list)][0]
for s in w:
    if s['e']>a and s['s']<b: print(round(s['s']-z,1),' '.join(f"{x[0].strip()}[{x[1]-z:.1f}]" for x in s[k] if a<=x[1]<b))
