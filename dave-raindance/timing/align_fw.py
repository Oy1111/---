import json, re, difflib, sys
W = [w for seg in json.load(open(sys.argv[1])) for w in seg]
norm = lambda s: re.sub(r"[^a-z]", "", s.lower().replace("'", ""))
L = [l.strip() for l in open("lyrics.txt") if l.strip()]
U = [(w, li) for li, l in enumerate(L) for w in l.split()]
a = [norm(w) for w, _ in U]; b = [norm(w[0]) for w in W]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
t = [None]*len(U); src = ['']*len(U)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(i2-i1): t[i1+k] = W[j1+k][1]; src[i1+k] = '='
    elif op == 'replace':
        n, m = i2-i1, j2-j1
        for k in range(n):
            jj = j1 + min(m-1, int(k*m/n)); 
            if k < m: jj = j1+k
            t[i1+k] = W[jj][1] if (k < m) else None; src[i1+k] = '~' + W[jj][0]
# interpolate missing
for i in range(len(t)):
    if t[i] is None:
        p = max([j for j in range(i) if t[j] is not None], default=None)
        n = min([j for j in range(i+1, len(t)) if t[j] is not None], default=None)
        if p is not None and n is not None: t[i] = t[p] + (t[n]-t[p])*(i-p)/(n-p); src[i]='?'
        elif p is not None: t[i] = t[p] + 0.25*(i-p); src[i]='?'
for i in range(1, len(t)):
    if t[i] <= t[i-1]: t[i] = t[i-1] + 0.05
out = [[w, round(t[i], 3), li] for i, (w, li) in enumerate(U)]
cur = -1
for i, (w, tt, li) in enumerate(out):
    if li != cur: print(); print(f"L{li:<2}", end=' '); cur = li
    print(f"{w}@{tt:.2f}{src[i] if src[i]!='=' else ''}", end='  ')
print()
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False)
