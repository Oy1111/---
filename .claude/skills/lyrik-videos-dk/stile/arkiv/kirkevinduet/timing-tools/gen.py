# Bygger src/data/timing.ts ud fra words_final.txt (sangtid) – video-tid = sangtid - OFF
import json, re
OFF = 7.13
TOTAL = 55.0
OUTRO = 49.05
lines = []; chunks = []
for raw in open('words_final.txt', encoding='utf8'):
    raw = raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    m = re.match(r'^\{(\w+)\}', raw); style = m.group(1); raw = raw[m.end():]
    li = []; cur = []
    for part in raw.split('|'):
        part = part.strip()
        if part == '/':
            chunks.append({'li': len(lines), 'style': style, 'words': cur}); cur = []; continue
        w, t = part.rsplit(' ', 1)
        key = w.startswith('*'); small = w.startswith('_'); w = w.lstrip('*_')
        wd = {'w': w, 't': round(float(t) - OFF, 3), 'key': key, 'small': small}
        li.append(wd); cur.append(wd)
    if cur: chunks.append({'li': len(lines), 'style': style, 'words': cur})
    lines.append(li)
for c in chunks: c['t0'] = c['words'][0]['t']
for i, c in enumerate(chunks):
    nx = chunks[i + 1] if i + 1 < len(chunks) else None
    last = c['words'][-1]['t']
    c['t1'] = round(min(nx['t0'] - 0.03, last + 1.6) if nx else last + 0.9, 3)
    c['t1'] = min(c['t1'], OUTRO - 0.05)
B = [round(b - OFF, 3) for b in json.load(open('beats.json')) if OFF <= b <= OFF + TOTAL]
LS = [l[0]['t'] for l in lines]
H = [[w['t'], 0.55] for l in lines for w in l if w['key']]
ts = f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s i sangen.
export type Word = {{ w: string; t: number; key: boolean; small: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const AUDIO_OFFSET = {OFF};
export const OUTRO = {OUTRO};
export const LINES: Word[][] = {json.dumps(lines, ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks, ensure_ascii=False)};
export const LINE_START: number[] = {json.dumps(LS)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(H)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
/** tid for ord i linje (første forekomst, eller n-te) */
export const wt = (line: number, word: string, n = 0) => LINES[line].filter((w) => norm(w.w) === word)[n]?.t ?? (() => {{ throw new Error(`mangler ord ${{word}} i linje ${{line}}`); }})();
export const ls = (line: number) => LINES[line][0].t;
'''
open('../src/data/timing.ts', 'w').write(ts)
print('lines', len(lines), 'chunks', len(chunks))
for i, c in enumerate(chunks): print(i, c['style'], f"{c['t0']:.2f}-{c['t1']:.2f}", ' '.join(('*' if w['key'] else '') + w['w'] for w in c['words']))
