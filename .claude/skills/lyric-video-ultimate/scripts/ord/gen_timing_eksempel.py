# Eksempel (Raindance): words_median.json + markup.txt (*nøgle*, " / " deler en linje i bidder) + manuelle overrides -> ../timing.js
# Tilpas OFF (afsnittets start i sangen), TOTAL og ovr {(linje, ordindeks): sangtid}.
import json, re
OFF = 17.0; TOTAL = 55.5
W = json.load(open("words_median.json"))
ovr = {(1,0):19.20,(5,0):28.05,(10,0):39.00,(13,0):45.66,(14,0):48.60,(14,1):48.80,(14,2):49.00,(16,0):53.60,(16,1):53.72,(16,2):53.88,
       (19,0):63.72,(20,0):65.92,(21,0):67.90,(22,0):70.55,(22,1):70.85,(17,0):57.62}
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
        clean = tk.replace("*", "")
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
beats = [round(b - OFF, 3) for b in json.load(open("beats_raw.json")) if OFF <= b <= OFF + TOTAL]
js = f"""// AUTO fra timing/gen.py · videotid = sangtid - {OFF}
const TOTAL = {TOTAL};
const LINES = {json.dumps(lines, ensure_ascii=False)};
const CHUNKS = {json.dumps(chunks, ensure_ascii=False)};
const BEATS = {json.dumps(beats)};
const normW = s => s.toLowerCase().replace(/[^a-z]/g, '');
// tid for ord i linje (n'te forekomst i DEN linje)
function at(li, word, n = 0) {{ const m = LINES[li].filter(w => normW(w.w) === word); if (!m.length) throw new Error('mangler ' + li + ' ' + word); return m[Math.min(n, m.length - 1)].t; }}
const lineStart = li => LINES[li][0].t, lineEnd = li => LINES[li][LINES[li].length - 1].t;
"""
open("../timing.js", "w").write(js)
for c in chunks: print(f"{c['t0']:6.2f}-{c['t1']:6.2f} L{c['li']:<2} " + " ".join(("*" if w["key"] else "") + w["w"] for w in c["words"]))
