# Bygger src/data/timing.ts ud fra words.txt (lydtid, ankre med @) .
# Format pr. linje: {stil} ord ord *nøgleord@tid ~småord ...  ('/' = nyt tekst-bid i samme linje)
import json, re, os
H = os.path.dirname(os.path.abspath(__file__))
OFF = 16.4
ons = json.load(open(f'{H}/onsets.json'))
syl = lambda w: max(1, len(re.findall(r'[aeiouyæøå]+', w.lower())))
lines = []; chunks = []
for raw in open(f'{H}/words.txt', encoding='utf8'):
    raw = raw.strip()
    if not raw or raw.startswith('#'): continue
    style = 'gold'
    m = re.match(r'^\{(\w+)\}\s*', raw)
    if m: style = m.group(1); raw = raw[m.end():]
    toks = raw.split()
    ws = []; cuts = []
    for tk in toks:
        if tk == '/': cuts.append(len(ws)); continue
        t = None
        if '@' in tk: tk, t = tk.split('@'); t = float(t)
        ws.append({'w': tk.lstrip('*'), 'key': tk.startswith('*'), 't': t, 'raw': tk})
    # sidste ord uden anker: ekstrapolér
    anc = [i for i, w in enumerate(ws) if w['t'] is not None]
    assert anc and anc[0] == 0, raw
    if anc[-1] != len(ws) - 1:
        i0 = anc[-1]; s = sum(syl(w['w']) for w in ws[i0:-1])
        ws[-1]['t'] = ws[i0]['t'] + s * 0.16; anc.append(len(ws) - 1); ws[-1]['interp'] = True
    for a, b in zip(anc, anc[1:]):
        S = [syl(w['w']) for w in ws[a:b]]; tot = sum(S); acc = 0
        for k in range(a + 1, b):
            acc += S[k - a - 1]
            t = ws[a]['t'] + (ws[b]['t'] - ws[a]['t']) * acc / tot
            n = min(ons, key=lambda o: abs(o - t))
            ws[k]['t'] = n if abs(n - t) < 0.06 else t
    li = [{'w': w['w'], 't': round(w['t'] - OFF - 0.02, 3), 'key': w['key']} for w in ws]
    lines.append(li)
    bounds = [0] + cuts + [len(li)]
    for a, b in zip(bounds, bounds[1:]):
        chunks.append({'li': len(lines) - 1, 'style': style, 'words': li[a:b]})
for c in chunks: c['t0'] = c['words'][0]['t']
for i, c in enumerate(chunks):
    nx = chunks[i + 1] if i + 1 < len(chunks) else None
    last = c['words'][-1]['t']
    c['t1'] = round(min(nx['t0'] - 0.02, last + 1.2) if nx else last + 1.0, 3)
B = [round(b - OFF, 3) for b in json.load(open(f'{H}/beats.json')) if b >= OFF and b < OFF + 56]
HITS = [[w['t'], 0.8] for li in lines for w in li if w['key']]
FL = [[w['t'], 0.18, 0.25] for li in lines for w in li if w['key'] and len(w['w']) > 5][:0]
ts = f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const OFFSET = {OFF};
export const LINES: Word[][] = {json.dumps(lines, ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks, ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(HITS)};
export const FLASHES: [number, number, number][] = {json.dumps(FL)};
export const DIPS: [number, number][] = [];
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9]/g, "");
export const wordTimes = (line: number, word: string) => (line >= 0 && LINES[line] ? LINES[line].filter((w) => norm(w.w) === word).map((w) => w.t) : []);
'''
open(f'{H}/../src/data/timing.ts', 'w').write(ts)
print('lines', len(lines), 'chunks', len(chunks))
for i, l in enumerate(lines): print(i, ' '.join(f"{w['w']}:{w['t']+OFF:.2f}" for w in l))
