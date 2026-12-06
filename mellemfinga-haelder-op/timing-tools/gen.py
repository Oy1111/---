# Bygger src/data/timing.ts ud fra words.txt (sang-tid) -> video-tid (OFF)
import json, re, numpy as np
OFF=15.9; END=55.0
ons=np.array(json.load(open('onsets.json')))
lines=[];chunks=[]
for raw in open('words.txt',encoding='utf8'):
    raw=raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    style='gold'
    m=re.match(r'^\{(\w+)\}',raw)
    if m: style=m.group(1);raw=raw[m.end():]
    li=[];cur=[]
    for part in raw.split('|'):
        part=part.strip()
        if part=='/':
            chunks.append({'li':len(lines),'style':style,'words':cur});cur=[];continue
        w,t=part.rsplit(' ',1);t=float(t);key=w.startswith('*');w=w.lstrip('*')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.06: t=float(k)
        wd={'w':w,'t':round(t-OFF-0.04,3),'key':key};li.append(wd);cur.append(wd)
    if cur: chunks.append({'li':len(lines),'style':style,'words':cur})
    lines.append(li)
for c in chunks: c['t0']=c['words'][0]['t']
for i,c in enumerate(chunks):
    nx=chunks[i+1] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.6) if nx else END,3)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if OFF<=b<=OFF+END]
def wt(li,word,n=0):
    return [w['t'] for w in lines[li] if re.sub(r"[^a-zæøå0-9-]",'',w['w'].lower())==word][n]
H=[[wt(0,'klog'),.6],[wt(0,'dum'),.8],[wt(1,'blæst'),.5],[wt(2,'kaster'),.7],[wt(3,'stabler'),.5],[wt(4,'hælder'),.5],[wt(4,'hælder',1),.4],
   [wt(5,'molotov'),.4],[wt(6,'alibi'),.4],[wt(7,'rig'),.6],[wt(10,'uafhængig'),.8],[wt(11,'fuck'),1.0],[wt(12,'wahsh'),1.0],[wt(13,'drabt'),1.0],
   [wt(15,'ramt'),1.0],[wt(16,'peeeeng'),1.2],[wt(17,'sej'),.5],[wt(18,'sej'),.6],[wt(18,'sej',1),.7],[wt(18,'sej',2),.8],[wt(18,'dum'),1.0]]
F=[[wt(0,'klog'),.35,.4],[wt(7,'rig'),.35,.5],[wt(16,'peeeeng'),.8,.9],[wt(18,'sej'),.25,.3],[wt(18,'sej',1),.3,.3],[wt(18,'sej',2),.35,.3],[wt(18,'dum'),.5,.6]]
D=[[wt(13,'drabt')+0.15,0.25]]
ts=f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export const AUDIO_OFF = {OFF};
export type Word = {{ w: string; t: number; key: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(H)};
export const FLASHES: [number, number, number][] = {json.dumps(F)};
export const DIPS: [number, number][] = {json.dumps(D)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
export const wordTimes = (line: number, word: string) => (LINES[line] ?? []).filter((w) => norm(w.w) === word).map((w) => w.t);
'''
open('../src/data/timing.ts','w').write(ts)
print('lines',len(lines),'chunks',len(chunks))
for i,l in enumerate(lines): print(i, ' '.join(f"{w['w']}@{w['t']}" for w in l))
