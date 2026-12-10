#!/usr/bin/env python3
"""words_manual.txt → src/data/timing.ts (+ words.json) til Remotion.

words_manual.txt: én linje pr. tekstlinje, "ord tid | ord tid ...", lydtid i sekunder,
'*' foran nøgleord, '#' = kommentar. Videotid = lydtid - OFFSET.
brug: python3 manual2ts.py words_manual.txt OFFSET BPM FØRSTE_DOWNBEAT_LYDTID LÆNGDE_S ud/timing.ts
Giver LINES, BEATS, at(linje, ord, n) (kaster hvis ordet mangler), lineStart/lineEnd.
"""
import json, sys
src, off, bpm, db0, dur, dst = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
lines = []
for raw in open(src, encoding="utf8"):
    raw = raw.strip()
    if not raw or raw.startswith("#"):
        continue
    li = []
    for part in raw.split("|"):
        w, t = part.strip().rsplit(" ", 1)
        key = w.startswith("*")
        li.append({"w": w.lstrip("*"), "t": round(float(t.rstrip("?")) - off, 3), "key": key})
    lines.append(li)
flat = [w for l in lines for w in l]
for a, b in zip(flat, flat[1:]):
    assert b["t"] > a["t"], ("tider skal stige", a, b)
beat = 60.0 / bpm
k0 = -int((db0 - off) / beat) - 1
beats = [round(db0 + beat * k - off, 3) for k in range(k0, k0 + int(dur / beat) + 4) if 0 <= db0 + beat * k - off <= dur + 0.2]
ts = f"""// AUTO-GENERERET af manual2ts.py. Videotid = lydtid - {off}s.
export const AUDIO_OFFSET = {off};
export type Word = {{ w: string; t: number; key: boolean }};
export const LINES: Word[][] = {json.dumps(lines, ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(beats)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9]/g, "");
/** ordtid for ord i linje (n = forekomst i linjen) – kaster hvis ordet ikke findes */
export const at = (line: number, word: string, n = 0): number => {{
  const hits = LINES[line].filter((w) => norm(w.w) === norm(word));
  if (!hits[n]) throw new Error(`ord ikke fundet: ${{word}} i linje ${{line}}`);
  return hits[n].t;
}};
export const lineStart = (line: number) => LINES[line][0].t;
export const lineEnd = (line: number) => LINES[line][LINES[line].length - 1].t;
"""
open(dst, "w", encoding="utf8").write(ts)
print(len(lines), "linjer", len(flat), "ord ->", dst)
