import json, re, difflib, statistics as st
norm = lambda s: re.sub(r"[^a-z]", "", s.lower().replace("'", ""))
L = [l.strip() for l in open("lyrics.txt") if l.strip()]
U = [(w, li) for li, l in enumerate(L) for w in l.split()]
a = [norm(w) for w, _ in U]
runs = json.load(open("multi.json"))
allt = [[] for _ in U]
for r in runs:
    W = r["words"]; b = [norm(w[0]) for w in W]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): allt[i1 + k].append((W[j1 + k][1], r["model"][0]))
        elif op == "replace" and (i2 - i1) == (j2 - j1):
            for k in range(i2 - i1): allt[i1 + k].append((W[j1 + k][1], r["model"][0] + "~"))
med = []
for i, (w, li) in enumerate(U):
    ts = [x[0] for x in allt[i]]
    med.append(st.median(ts) if ts else None)
cur = -1
for i, (w, li) in enumerate(U):
    if li != cur: print(); print(f"L{li:<2}", end=" "); cur = li
    ts = [x[0] for x in allt[i]]
    sp = (max(ts) - min(ts)) if ts else -1
    print(f"{w}@{med[i] if med[i] else 0:.2f}" + (f"[{sp:.2f}]" if sp > .15 else "") + ("" if ts else "??"), end="  ")
print()
json.dump([[w, med[i], li] for i, (w, li) in enumerate(U)], open("words_median.json", "w"))
