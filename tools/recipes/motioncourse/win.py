import json,sys
segs=json.load(open(r'C:/_working pc/motion-course-transcript/transcript.json',encoding='utf-8'))
def p(t):
    h,m,s=t.split(":")
    return int(h)*3600+int(m)*60+float(s)
for a,b in zip(sys.argv[1::2],sys.argv[2::2]):
    A,B=p(a),p(b); print('=====',a,b)
    print(' '.join('[%d:%02d:%02d] %s'%(s['start']//3600,s['start']%3600//60,s['start']%60,s['text'].strip()) if i%6==0 else s['text'].strip() for i,s in enumerate([x for x in segs if A<=x['start']<B])))
