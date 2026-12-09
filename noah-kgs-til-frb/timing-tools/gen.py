# Bygger src/data/timing.ts fra words.json (sangtid) -> videotid (OFF)
import json,re
OFF=8.3; END=55.0
W=json.load(open('words.json'))
L=[l.rstrip('\n') for l in open('lyrics.txt',encoding='utf8') if l.strip()]
lines=[]
for li in range(len(L)):
  ws=[{'w':w['w'],'t':round(w['t']-OFF,3),'key':w['key']} for w in W if w['li']==li]
  lines.append(ws)
starts=[l[0]['t'] for l in lines]
LN=[]
for i,l in enumerate(lines):
  nx=starts[i+1] if i+1<len(starts) else END
  LN.append({'t0':round(starts[i]-0.12,3),'t1':round(min(nx-0.12,l[-1]['t']+1.6),3),'words':l})
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if OFF<=b<OFF+END]
open('../src/data/timing.ts','w').write(f'''// AUTO-GENERERET af timing-tools/gen.py – videotid i sek (lyd-offset {OFF}s i sangen)
export type Word = {{ w: string; t: number; key: boolean }};
export type Line = {{ t0: number; t1: number; words: Word[] }};
export const LINES: Line[] = {json.dumps(LN,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const LS: number[] = {json.dumps(starts)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
export const wt = (line: number, word: string, n = 0) => LINES[line].words.filter((w) => norm(w.w) === word)[n]?.t ?? LINES[line].words[0].t;
''')
print(starts)
