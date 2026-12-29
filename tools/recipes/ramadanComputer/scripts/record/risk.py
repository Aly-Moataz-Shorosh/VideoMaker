"""Which experiments Aly has to try with his own hands before filming (his request, 29 Dec 2026: mark them VERY clearly).
RISK[ep] = [(level, title, [words of the script lines it lives in], how it can go wrong, what to do then)]
HIS RULE (29 Dec 2026): «اي حاجة ليها فيديو او مليون المية هتشتغل لو جربتها متعملهاش احمر».
level: "r" = he must try it: nobody filmed this exact experiment, or the result depends on HIS part · "g" = the card's video shows the same experiment working, no need to try (his note, same day) · "y" = it will work for sure.
Only "r" is marked inside the script lines and in the list. A title equal to a TRY card marks that card too.
He tried one and it worked → add its (ep, title) to DONE, build.py N, and `python record/risk_list.py`."""
DONE = set()
RISK = {
# 2: [("r", "اسم الكارت", ["كلام من سطر السكريبت"], "ممكن يحصل إيه", "ساعتها نعمل إيه")],
}
TAG = {"r": "⚠️ جرّبها الأول: ممكن تطلع غلط", "g": "✅ متجربة في الفيديو: مش لازم تجربها", "y": "👌 مضمونة: مش لازم تجربها"}
def of(ep): return [x for x in RISK.get(ep, []) if (ep, x[1]) not in DONE]
def check(ep, m):
    """every key = exactly one script line; returns the problems"""
    A = [r[0] for s in m.S for r in s[1]]; T = [t[0] for t in m.TRY]; o = []
    for lv, t, K, bad, plan in RISK.get(ep, []):
        for k in K:
            n = sum(k in a for a in A)
            if n != 1: o.append(f"ep{ep} {t}: {n} lines for «{k}»")
        if t not in T and lv == "r" : o.append(f"ep{ep} no card: {t}")
    for c in m.TRY:
        if "متجربتش" in c[3] + c[1] and c[0] not in [x[1] for x in RISK.get(ep, [])]: o.append(f"ep{ep} card without a mark: {c[0]}")
    return o
