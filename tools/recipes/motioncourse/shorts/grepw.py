import json,sys,re
TR=json.load(open(r'C:/_working pc/motion-course-transcript/transcript.json',encoding='utf-8'))
a,b=float(sys.argv[1]),float(sys.argv[2]); pat=re.compile(sys.argv[3]); ctx=int(sys.argv[4]) if len(sys.argv)>4 else 0
S=[s for s in TR if a<=s['start']<b]
for i,s in enumerate(S):
    if pat.search(s['text']):
        for k in range(max(0,i-ctx),min(len(S),i+ctx+1)):
            print(f"[{S[k]['start']:.1f}-{S[k]['end']:.1f}] {S[k]['text'][:160]}")
        print('--')
