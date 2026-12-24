import json
OFF = 20.025; TOTAL = 53.925  # 20 takter à 2.69625 s (hook 1 + vers 1) -> hook 2 starter lige efter SLUT = samme lyd som START
W = json.load(open("words_median.json"))
ovr = {(5,0):33.10,(11,0):47.55,(18,2):59.83,(18,3):60.00,(18,4):60.18,(21,2):63.40,(21,3):63.84,(21,4):63.91,(21,5):64.03,(21,6):64.08,(22,0):64.39,(22,1):64.75,(22,2):65.05,(22,3):65.23,(22,4):65.40,(24,0):67.27,(24,1):67.85,(24,2):68.12,(24,3):68.26,(27,0):71.36,(27,1):71.87,(27,2):72.15,(27,3):72.30}
per = {}
for w, t, li in W: per.setdefault(li, []).append([w, t])
for (li, k), v in ovr.items(): per[li][k][1] = v
mk = [l.rstrip("\n") for l in open("markup.txt") if l.strip() and not l.startswith("#")]
chunks, lines = [], []
for li, m in enumerate(mk):
    toks = m.split(); wi = 0; cur = []; line = []
    for tk in toks:
        if tk == "/": chunks.append({"li": li, "words": cur}); cur = []; continue
        key = tk.startswith("*") or tk.startswith('"*')
        clean = tk.strip("*") if tk.count("*") >= 2 or tk.startswith("*") else tk
        clean = clean.replace("\"*", "\"").replace("*,", ",").replace("*?", "?").replace("?\"*", "?\"")
        if key: clean = clean.lstrip("*").rstrip("*")
        w0, t0 = per[li][wi]; wi += 1
        d = {"w": clean, "t": round(t0 - OFF, 3), "key": key}
        cur.append(d); line.append(d)
    if cur: chunks.append({"li": li, "words": cur})
    lines.append(line)
    assert wi == len(per[li]), (li, wi, len(per[li]))
for c in chunks: c["t0"] = c["words"][0]["t"]
for i, c in enumerate(chunks):
    nx = chunks[i + 1]["t0"] if i + 1 < len(chunks) else TOTAL
    c["t1"] = round(min(nx - .08, c["words"][-1]["t"] + 1.6), 3)
B0, BAR = 0.028 + 8 * 2.69625 - OFF, 2.69625
beats = [round(B0 + k * BAR / 4, 3) for k in range(-8, 90) if 0 <= B0 + k * BAR / 4 < TOTAL]
bars = [round(B0 + k * BAR, 3) for k in range(-2, 24) if 0 <= B0 + k * BAR < TOTAL]
js = f"""// AUTO fra timing/gen.py · videotid = sangtid - {OFF}
const TOTAL = {TOTAL};
const LINES = {json.dumps(lines, ensure_ascii=False)};
const CHUNKS = {json.dumps(chunks, ensure_ascii=False)};
const BEATS = {json.dumps(beats)};
const BARS = {json.dumps(bars)};
const normW = s => s.toLowerCase().replace(/[^a-z]/g, '');
function at(li, word, n = 0) {{ const m = LINES[li].filter(w => normW(w.w) === word); if (!m.length) throw new Error('mangler ' + li + ' ' + word); return m[Math.min(n, m.length - 1)].t; }}
const lineStart = li => LINES[li][0].t, lineEnd = li => LINES[li][LINES[li].length - 1].t;
"""
open("../timing.js", "w").write(js)
for c in chunks: print(f"{c['t0']:6.2f}-{c['t1']:6.2f} L{c['li']:<2} " + " ".join(("*" if w["key"] else "") + w["w"] for w in c["words"]))
print(len(beats), "slag ·", bars)
