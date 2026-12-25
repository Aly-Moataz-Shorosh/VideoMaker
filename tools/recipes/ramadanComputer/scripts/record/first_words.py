"""First time every English word / unit is said across the scripts, in order. Each line must be the line that names it (Aly, note S3). python record/first_words.py"""
import importlib,re,sys
from build import EPS
sys.stdout.reconfigure(encoding="utf8"); seen={}
AR="جهد تيار مقاومة شحنة مجال دايرة عازل موصل مكثف مولد مغناطيس ملتيميتر ميجا جيجا كيلو مللي ميلي بايت درج صباع نط طبقة خوارزمية متوسط تربيع نسبة احتمال راوتر سيرفر فلتر بيكسل".split()
for n in EPS:
    e=importlib.import_module(f"ep{n:02d}")
    for t,r in e.S:
        for x in r:
            for w in re.findall(r"[A-Za-z][A-Za-z'\-]*(?: [A-Z][A-Za-z'\-]*)*",x[0]):
                k=w.lower().rstrip("s")
                if k not in seen:
                    seen[k]=1; i=x[0].index(w); print(f"{n:>2} {w} ‖ {x[0][max(0,i-55):i+len(w)+45]}")
            for w in AR:
                if w in x[0] and w not in seen:
                    seen[w]=1; i=x[0].index(w); print(f"{n:>2} [{w}] ‖ {x[0][max(0,i-55):i+len(w)+45]}")
