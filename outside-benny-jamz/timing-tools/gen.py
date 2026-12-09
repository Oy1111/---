# Bygger src/data/timing.ts ud fra words_v2.txt (lydtid i sek.) – snapper til vokal-onsets (±0,06 s).
# Kør fra timing-tools/ med vocals.wav liggende her (fra sep.py).  OFF = lydens starttid i videoen.
import json, re, sys, numpy as np, librosa
OFF = 15.95
y, sr = librosa.load('vocals.wav', sr=22050, offset=10, duration=70)
ons = librosa.onset.onset_detect(y=y, sr=sr, hop_length=128, backtrack=True, units='time', delta=.04) + 10
lines = []
for raw in open('words_v2.txt', encoding='utf8'):
    raw = raw.strip()
    if not raw: continue
    li = []
    for part in raw.split('|'):
        w, t = part.strip().rsplit(' ', 1); t = float(t)
        key = w.startswith('*'); w = w.lstrip('*')
        k = ons[np.argmin(abs(ons - t))]
        if abs(k - t) <= .06: t = float(k)
        li.append({'w': w, 't': round(t - OFF, 3), 'key': key})
    lines.append(li)
B = [round(b - OFF, 3) for b in json.load(open('beats.json')) if b >= OFF - 1]
ts = f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean }};
export const OFF = {OFF};
export const LINES: Word[][] = {json.dumps(lines, ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
/** tider for et ord i en bestemt linje (aldrig "n-te forekomst" på tværs af linjer) */
export const wt = (line: number, word: string, n = 0) => LINES[line].filter((w) => norm(w.w) === norm(word)).map((w) => w.t)[n] ?? (() => {{ throw new Error("mangler ord " + word + " i linje " + line); }})();
export const lineStart = (line: number) => LINES[line][0].t;
export const lineEnd = (line: number) => LINES[line][LINES[line].length - 1].t;
'''
open('../src/data/timing.ts', 'w').write(ts)
for i, l in enumerate(lines): print(i, l[0]['t'], l[-1]['t'], ' '.join(w['w'] for w in l)[:60])
