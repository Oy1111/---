# Bygger ../src/data/timing.ts, ../words.json, ../lines.json, ../beats.json fra words_manual.txt
import json
OFF=17.5
lines=[]
for raw in open('words_manual.txt',encoding='utf8'):
    raw=raw.strip()
    if not raw or raw.startswith('#'): continue
    li=[]
    for part in raw.split('|'):
        w,t=part.strip().rsplit(' ',1)
        key=w.startswith('*'); w=w.lstrip('*')
        li.append({'w':w,'t':round(float(t)-OFF,3),'key':key})
    lines.append(li)
for l in lines:
    for a,b in zip(l,l[1:]): assert b['t']>a['t'], (a,b)
words=[[w['w'],w['t']] for l in lines for w in l]
json.dump(words,open('../words.json','w'),ensure_ascii=False)
json.dump([[' '.join(w['w'] for w in l), l[0]['t'], l[-1]['t']] for l in lines],open('../lines.json','w'),ensure_ascii=False)
beats=[round(19.99+0.5*k-OFF,3) for k in range(-6,110) if 0<=19.99+0.5*k-OFF<=55.2]
json.dump(beats,open('../beats.json','w'))
ts=f'''// AUTO-GENERERET af timing-tools/gen.py (words_manual.txt). Videotid = lydtid - {OFF}s.
export const AUDIO_OFFSET = {OFF};
export type Word = {{ w: string; t: number; key: boolean }};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
/** beats (120 BPM); BEATS[0] er et downbeat */
export const BEATS: number[] = {json.dumps(beats)};
export const DROP = {round(19.99-OFF,3)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9]/g, "");
/** ordtid for ord i linje (n = forekomst i linjen) – kaster hvis ordet ikke findes */
export const at = (line: number, word: string, n = 0): number => {{
  const hits = LINES[line].filter((w) => norm(w.w) === norm(word));
  if (!hits[n]) throw new Error(`ord ikke fundet: ${{word}} i linje ${{line}}`);
  return hits[n].t;
}};
export const lineStart = (line: number) => LINES[line][0].t;
export const lineEnd = (line: number) => LINES[line][LINES[line].length - 1].t;
'''
open('../src/data/timing.ts','w').write(ts)
print(len(lines),'linjer',len(words),'ord', words[0], words[-1], 'beats', beats[:3])
