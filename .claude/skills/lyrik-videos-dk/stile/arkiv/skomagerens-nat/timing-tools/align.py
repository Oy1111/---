"""Align lyric words to the fine Whisper scan ([x, x+0.8] windows, step 0.1).
A word starts at time x when the window starting at x begins with that word.
Monotonic DP: score = similarity(word_i+word_i+1, window text prefix) - gap penalty.
Output: words.json [[word, t], ...] with line index."""
import json, re, difflib, numpy as np, sys

scan = json.load(open("scan.json"))
T = np.array([s[0] for s in scan])
TXT = [s[1] for s in scan]


def norm(s):
    s = s.lower()
    s = s.replace("aa", "å").replace("usl","uesel").replace("100","hundrede").replace("’", "'").replace("′", "'")
    s = re.sub(r"[^a-zæøå ]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


lines = [l.strip() for l in open("lyrics.txt", encoding="utf8") if l.strip()]
words = []
for li, l in enumerate(lines):
    for w in l.split():
        words.append((w, li))
N, M = len(words), len(T)
nw = [norm(w) for w, _ in words]
ntx = [norm(t) for t in TXT]
syl = lambda w: max(1, len(re.findall(r"[aeiouyæøå]+", w)))

S = np.zeros((N, M))
for i in range(N):
    tgt = (nw[i] + " " + (nw[i + 1] if i + 1 < N else "")).strip()
    tgt = tgt.replace(" ", "")
    for j in range(M):
        tx = ntx[j].replace(" ", "")
        if not tx:
            continue
        a = difflib.SequenceMatcher(None, tgt, tx[: len(tgt) + 1]).ratio()
        b = difflib.SequenceMatcher(None, nw[i].replace(" ", ""), tx[: len(nw[i]) + 1]).ratio()
        S[i, j] = max(a, b * 0.9)

# DP
lam = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
NEG = -1e9
dp = np.full((N, M), NEG)
bk = np.zeros((N, M), int)
dp[0] = S[0] - 0.02 * T  # prefer early start
for i in range(1, N):
    exp = syl(nw[i - 1]) * 0.15
    if words[i][1] != words[i - 1][1]:
        exp += 0.1
    for j in range(1, M):
        best, arg = NEG, 0
        for jp in range(max(0, j - 30), j):
            gap = T[j] - T[jp]
            pen = lam * abs(gap - exp) / max(exp, 0.15)
            if gap < 0.08:
                pen += 5
            v = dp[i - 1, jp] - pen
            if v > best:
                best, arg = v, jp
        dp[i, j] = best + S[i, j]
        bk[i, j] = arg
j = int(np.argmax(dp[N - 1]))
path = [0] * N
for i in range(N - 1, -1, -1):
    path[i] = j
    j = bk[i, j]
out = []
for i, (w, li) in enumerate(words):
    out.append([w, round(float(T[path[i]]), 2), li, round(float(S[i, path[i]]), 2), TXT[path[i]]])
for o in out:
    print(f"{o[1]:6.2f}  {o[3]:.2f}  L{o[2]:<2} {o[0]:<16} | {o[4]}")
json.dump([[o[0], o[1], o[2]] for o in out], open("words_raw.json", "w"), ensure_ascii=False)
