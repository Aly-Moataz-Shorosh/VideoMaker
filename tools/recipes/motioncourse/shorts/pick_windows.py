"""Candidate voice windows for every short: sentences (pause >= 0.55 s) inside the plan range, best contiguous window of
40-85 s by topic words + speech density (fillers and Q&A noise count against it). Prints the text so a human picks / fixes.
python -X utf8 pick_windows.py [ids...] > work/shorts/windows.txt"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mc_plan import PLAN

TR = json.load(open(r'C:/_working pc/motion-course-transcript/transcript.json', encoding='utf-8'))
W = [(w['word'].strip(), w['start'], w['end']) for s in TR for w in s.get('words', []) if w['word'].strip()]
FILL = re.compile(r'^(اه|آه|ماشي|طيب|تمام|حلو|يعني|ايوه|اوكي|اه اه)$')


def sentences(a, b):
    ws = [w for w in W if a <= w[1] < b]
    out, cur = [], []
    for w in ws:
        if cur and w[1] - cur[-1][2] >= 0.55:
            out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return [dict(a=s[0][1], b=s[-1][2], t=' '.join(x[0] for x in s), n=len(s)) for s in out]


def hms(s):
    s = int(s); return f'{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}'


def score(seq, kw):
    txt = ' '.join(s['t'] for s in seq)
    d = seq[-1]['b'] - seq[0]['a']
    words = sum(s['n'] for s in seq)
    hits = sum(txt.count(k) for k in kw)
    fill = sum(1 for s in seq if s['n'] <= 2 and FILL.match(s['t']))
    return hits * 3 + words / max(d, 1) * 10 - fill * 2


def main():
  ids = set(sys.argv[1:])
  for pid, ep, title, rng, typ, kw in PLAN:
      if rng is None or (ids and pid not in ids): continue
      S = sentences(*rng)
      best = []
      for i in range(len(S)):
          for j in range(i, len(S)):
              d = S[j]['b'] - S[i]['a']
              if d > 85: break
              if d >= 40: best.append((score(S[i:j + 1], kw), i, j))
      best.sort(reverse=True)
      picked = []
      for sc, i, j in best:
          if all(j < pi or i > pj for _, pi, pj in picked): picked.append((sc, i, j))
          if len(picked) == 2: break
      print(f'\n######## {pid} (ep {ep}) {title}  [{hms(rng[0])}-{hms(rng[1])}]')
      for k, (sc, i, j) in enumerate(picked):
          print(f'-- option {k + 1}  score {sc:.0f}  {hms(S[i]["a"])} -> {hms(S[j]["b"])} ({S[j]["b"] - S[i]["a"]:.0f}s)')
          print(' | '.join(f'[{S[x]["a"]:.1f}] {S[x]["t"]}' for x in range(i, j + 1)))


if __name__ == '__main__':
    main()
