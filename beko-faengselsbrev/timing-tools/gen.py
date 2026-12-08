# Bygger src/data/timing.ts ud fra words_wl.txt (lydtid). Lyd-offset OFF.
import json, re, numpy as np, librosa
OFF = 10.2
OUTRO = 52.5
y, sr = librosa.load('/tmp/beko/a16.wav', sr=22050, offset=OFF - 1, duration=58)
ons = librosa.onset.onset_detect(y=y, sr=sr, hop_length=128, backtrack=True, units='time', delta=.04) + OFF - 1
lines = []; chunks = []
for raw in open('words_wl.txt', encoding='utf8'):
    raw = raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    style = 'normal'
    m = re.match(r'^\{(\w+)\}', raw)
    if m: style = m.group(1); raw = raw[m.end():]
    li = []; cur = []
    for part in raw.split('|'):
        part = part.strip()
        if part == '/':
            chunks.append({'li': len(lines), 'style': style, 'words': cur}); cur = []; continue
        w, t = part.rsplit(' ', 1); t = float(t); key = w.startswith('*'); w = w.lstrip('*')
        st = None
        if '@' in w: w, st = w.split('@')
        k = ons[np.argmin(abs(ons - t))]
        if abs(k - t) <= .07: t = float(k)
        wd = {'w': w, 't': round(t - OFF - 0.04, 3), 'key': key}
        if st: wd['st'] = st
        li.append(wd); cur.append(wd)
    if cur: chunks.append({'li': len(lines), 'style': style, 'words': cur})
    lines.append(li)
for c in chunks: c['t0'] = c['words'][0]['t']
for i, c in enumerate(chunks):
    nx = chunks[i + 1] if i + 1 < len(chunks) else None
    last = c['words'][-1]['t']
    c['t1'] = round(min(nx['t0'] - 0.02, last + 1.5) if nx else last + 1.2, 3)
    c['t1'] = min(c['t1'], OUTRO - 0.05)
B = [round(b - OFF, 3) for b in json.load(open('beats.json')) if OFF <= b < OFF + 56]
def wt(li, i): return lines[li][i]['t']
H = [[wt(0,3),.6],[wt(1,2),.4],[wt(2,1),.4],[wt(3,6),.4],[wt(4,10),.6],[wt(5,4),.4],[wt(6,9),.5],[wt(7,6),.6],[wt(7,7),.5],[wt(8,4),.4],[wt(9,4),.7],[wt(10,3),.5],
     [wt(11,7),.5],[wt(11,13),.7],[wt(12,7),.6],[wt(12,12),.5],[wt(13,1),.7],[wt(13,3),.8],[wt(13,10),.6],[wt(14,2),.6],[wt(14,4),.6],[wt(14,6),.7],[wt(15,1),.8],[wt(15,3),.8],[wt(15,5),1.0],[wt(15,7),.6]]
F = [[wt(0,3),.35,.3],[wt(13,3),.5,.35],[wt(15,5),.5,.6],[wt(12,12),.3,.6]]
D = [[OUTRO, 0.12]]
SC = [[0, 'world', -1], [OUTRO, 'outro', -1]]
ts = f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean; st?: string }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const OFF = {OFF};
export const OUTRO = {OUTRO};
export const LINES: Word[][] = {json.dumps(lines, ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks, ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(H)};
export const FLASHES: [number, number, number][] = {json.dumps(F)};
export const DIPS: [number, number][] = {json.dumps(D)};
export const SCENES: [number, string, number][] = {json.dumps(SC, ensure_ascii=False)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
export const wordTimes = (line: number, word: string) => (line >= 0 ? LINES[line].filter((w) => norm(w.w) === word).map((w) => w.t) : []);
'''
open('../src/data/timing.ts', 'w').write(ts)
print('lines', len(lines), 'chunks', len(chunks), 'beats', len(B), B[:6])
for l in lines: print(' '.join(f"{w['w']}:{w['t']:.2f}" for w in l))
