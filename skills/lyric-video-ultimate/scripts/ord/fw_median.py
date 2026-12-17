"""Justér alle kørsler i multi.json mod sangteksten (difflib) og tag medianen pr. ord.
Brug: python fw_median.py lyrics.txt [multi.json] [words_median.json]
Udskriver linje for linje: ord@tid, [spredning] når kørslerne er uenige >0,15 s, ?? når ordet aldrig blev hørt
(sæt dem manuelt i gen-scriptets overrides). Output: [[ord, tid, linje], …] i sangtid.
"""
import json, re, sys, difflib, statistics as st
lyr = sys.argv[1]; mj = sys.argv[2] if len(sys.argv) > 2 else 'multi.json'; out = sys.argv[3] if len(sys.argv) > 3 else 'words_median.json'
# talesprogs-former (dansk) -> den skrevne form, som Whisper skriver (hva' -> hvad, sku' -> skulle …)
ALIAS = {'hva': 'hvad', 'sku': 'skulle', 'ikk': 'ikke', 'ik': 'ikke', 'troed': 'troede', 'havd': 'havde', 'ku': 'kunne', 'find': 'finde',
         'ha': 'have', 'mer': 'mere', 'gir': 'giver', 'ka': 'kan', 'la': 'lad', 'sgu': 'sgu', 'vil': 'vil', 'plejed': 'plejede', 'gør': 'gøre', 'skål': 'skåle', 'forsvind': 'forsvinde'}
def norm(s):
    w = re.sub(r"[^a-z0-9æøå]", "", s.lower().replace("'", "").replace("’", ""))
    return ALIAS.get(w, w)
L = [l.strip() for l in open(lyr) if l.strip()]
U = [(w, li) for li, l in enumerate(L) for w in l.split()]
A = [norm(w) for w, _ in U]
allt = [[] for _ in U]
for r in json.load(open(mj)):
    W = r['words']; B = [norm(w[0]) for w in W]
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1): allt[i1 + k].append(W[j1 + k][1])
def cmed(ts, w=0.6):
    # gentagne hooks: kørsler kan matche et ord til den forrige gentagelse -> tag medianen af den STØRSTE klynge (vindue w s)
    if not ts: return None
    s = sorted(ts); best = (0, 0, 0)
    for i in range(len(s)):
        j = i
        while j + 1 < len(s) and s[j + 1] - s[i] <= w: j += 1
        if j - i + 1 > best[0]: best = (j - i + 1, i, j)
    return st.median(s[best[1]:best[2] + 1])
med = [cmed(ts) for ts in allt]
# monoton: et ord kan ikke komme før det forrige
for i in range(1, len(med)):
    if med[i] is not None and med[i - 1] is not None and med[i] < med[i - 1]: med[i] = med[i - 1] + 0.02
# huller: interpolér lineært mellem naboer, så rækkefølgen holder
for i, m in enumerate(med):
    if m is None:
        p = next((med[j] for j in range(i - 1, -1, -1) if med[j] is not None), None); n = next((med[j] for j in range(i + 1, len(med)) if med[j] is not None), None)
        med[i] = (p + n) / 2 if p is not None and n is not None else (p or n)
cur = -1
for i, (w, li) in enumerate(U):
    if li != cur: print(); print(f'L{li:<2}', end=' '); cur = li
    ts = [x for x in allt[i] if abs(x - med[i]) < 1.0]; sp = (max(ts) - min(ts)) if ts else -1
    print(f'{w}@{med[i]:.2f}' + (f'[{sp:.2f}]' if sp > .15 else '') + ('' if ts else '??'), end='  ')
print()
json.dump([[w, med[i], li] for i, (w, li) in enumerate(U)], open(out, 'w'), ensure_ascii=False)
