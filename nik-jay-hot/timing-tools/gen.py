# Bygger src/data/timing.ts ud fra words_hot.txt (sangtid) – OFF = klippets start i sangen
import json, re, numpy as np, librosa
OFF=10.0; DUR=55.0
y,sr=librosa.load('vocals.wav',sr=22050,duration=70)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)
lines=[];chunks=[];styles=[]
for raw in open('words_hot.txt',encoding='utf8'):
    raw=raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    style='default'
    m=re.match(r'^\{(\w+)\}',raw)
    if m: style=m.group(1);raw=raw[m.end():]
    li=[];cur=[]
    for part in raw.split('|'):
        part=part.strip()
        if part=='/':
            chunks.append({'li':len(lines),'style':style,'words':cur});cur=[];continue
        w,t=part.rsplit(' ',1);t=float(t);key=w.startswith('*');w=w.lstrip('*')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.07: t=float(k)
        wd={'w':w,'t':round(t-OFF-0.04,3),'key':key};li.append(wd);cur.append(wd)
    if cur: chunks.append({'li':len(lines),'style':style,'words':cur})
    lines.append(li);styles.append(style)
OUTRO=51.75
for c in chunks: c['t0']=c['words'][0]['t']
for i,c in enumerate(chunks):
    nx=chunks[i+1] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.3) if nx else min(last+0.9,OUTRO-0.05),3)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if OFF<=b<=OFF+DUR]
ts=f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const OFFSET = {OFF};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const OUTRO = {OUTRO};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
/** tid for linje i (første ord) */
export const L = (i: number) => LINES[i][0].t;
/** tid for ord nr. n (0 = første) med teksten w i linje i */
export const WT = (i: number, w: string, n = 0) => {{
  const a = LINES[i].filter((x) => norm(x.w) === w);
  if (!a.length) throw new Error(`mangler ord ${{w}} i linje ${{i}}`);
  return a[Math.min(n, a.length - 1)].t;
}};
'''
open('../src/data/timing.ts','w').write(ts)
print('lines',len(lines),'chunks',len(chunks))
for i,l in enumerate(lines): print(i,l[0]['t'],' '.join(w['w'] for w in l)[:40])
