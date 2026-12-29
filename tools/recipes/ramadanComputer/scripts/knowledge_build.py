"""the knowledge file of the series (note 127, 29 Dec 2026): body below + the sources table made from research/evidence.json. python build.py = المعرفة_كلها.md + PDF"""
import json, os, re, subprocess, sys, importlib
sys.stdout.reconfigure(encoding="utf8"); H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H); sys.path.insert(0, K + "/record")
B = open(H + "/body.md", encoding="utf8").read()
ev = {r["id"]: r for r in json.load(open(K + "/research/evidence.json", encoding="utf8"))}
used, lab = {}, {}
for n in range(1, 31):
    m = importlib.import_module(f"ep{n:02d}")
    for k, v in m.SRC: lab.setdefault(k, v)
    for k in re.findall(r"\[(E\d+)\]", str(m.S)): used.setdefault(k, []).append(n)
ids = sorted({k for k in re.findall(r"E\d+", B)} | {k for k in ev if int(k[1:]) >= 414}, key=lambda x: int(x[1:]))
miss = [k for k in ids if k not in ev or not ev[k]["found"]]; assert not miss, miss
LAB = json.load(open(H + "/labels.json", encoding="utf8")) if os.path.exists(H + "/labels.json") else {}
rows = "\n".join(f"| {k} | {lab.get(k) or LAB.get(k, '')} | {ev[k]['quote'].replace('|', '/')} | [{ev[k]['url'].split('/')[2].replace('www.', '')}]({ev[k]['url'].replace('|', '%7C').replace(')', '%29')}) | {' و '.join(str(x) for x in sorted(set(used.get(k, [])))) or 'مرجع بس'} |" for k in ids)
B += f"\n## 18. كل المصادر بالأرقام\n\nالجملة مكتوبة زي ما هي في مصدرها. وصورة الصفحة والسطر متعلّم عليه: `research/shots/` باسم الرقم.\n\n| الرقم | بيقول إيه | الجملة بالحرف | الصفحة | في الحلقة |\n|---|---|---|---|---|\n{rows}\n"
nolab = [k for k in ids if not (lab.get(k) or LAB.get(k))]; print("no label:", nolab)
p = H + "/المعرفة_كلها.md"; open(p, "w", encoding="utf8", newline="\n").write(B); print(len(ids), "sources,", len(B.split()), "words"); subprocess.run([sys.executable, K + "/md2pdf.py", p])
