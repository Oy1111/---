# Bygger src/data/timing.ts ud fra words_h1.txt + words_v.txt (lydtid). Hook 2 = hook 1 + H2OFF.
import json, re, numpy as np, librosa
OFF=13.0; H2OFF=40.05; OUTRO=53.8
y,sr=librosa.load('vocals.wav',sr=22050,duration=70)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)
def shift(line,d):
    m=re.match(r'^(\{\w+\})?(.*)$',line); pre=m.group(1) or ''
    parts=[]
    for p in m.group(2).split('|'):
        p=p.strip()
        if p=='/': parts.append(p); continue
        w,t=p.rsplit(' ',1); parts.append(f'{w} {float(t)+d:.2f}')
    return pre+'|'.join(parts)
h1=[l.rstrip('\n') for l in open('words_h1.txt',encoding='utf8') if l.strip()]
vv=[l.rstrip('\n') for l in open('words_v.txt',encoding='utf8') if l.strip()]
src=h1+vv+[shift(l,H2OFF) for l in h1]
lines=[];chunks=[]
for raw in src:
    style='normal'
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
    c['t1']=round(min(nx['t0']-0.02,last+1.3) if nx else last+1.2,3)
    c['t1']=min(c['t1'],OUTRO-0.05)
bb=json.load(open('beats.json'))
while bb[-1]<OFF+56: bb.append(round(bb[-1]+0.6269,3))
B=[round(b-OFF,3) for b in bb if b>=OFF]
norm=lambda s: re.sub(r"[^a-zæøå0-9-]",'',s.lower())
def wts(li,word): return [w['t'] for w in lines[li] if norm(w['w'])==word]
HL=[[0,'dum',.5],[1,'tilbage',.5],[1,'back',.6],[2,'kitkat',1.0],[3,'stepper',.8],[3,'os',.6],[5,'gentage',.5],[6,'guap',.6],[7,'stepper',.8],[7,'os',.6],
    [8,'ferie',.6],[9,'topfart',.8],[10,'rotter',.5],[11,'tomsnak',.6],[13,'kompakt',.6],[15,'vent',1.0],[16,'vision',.5],[17,'familieportræt',.5],[18,'madras',.6],[19,'interess',.6],[21,'willy',.7],[22,'booth',.6],[23,'tj',.6],[23,'ud',1.0]]
HL+= [[l+24,w,s] for l,w,s in HL if l<8]
H=[]
for li,w,s in HL:
    ts_=wts(li,w)
    if not ts_: print('MANGLER',li,w); continue
    H.append([ts_[0],s])
for li in (4,12,20,28):
    for w in lines[li]: H.append([w['t'],.25])
H.sort()
F=[[wts(li,w)[0],s,d] for li,w,s,d in [[2,'kitkat',.25,.2],[15,'vent',.3,.3],[23,'ud',.3,.25],[26,'kitkat',.25,.2],[27,'stepper',.2,.2],[31,'stepper',.25,.25]]]
ts=f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s, hook 2 = hook 1 + {H2OFF}s.
export type Word = {{ w: string; t: number; key: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps([[round(a,3),b] for a,b in H])};
export const FLASHES: [number, number, number][] = {json.dumps(F)};
export const DIPS: [number, number][] = [[{OUTRO}, 0.1]];
export const OUTRO = {OUTRO};
export const H2 = {round(H2OFF,3)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
export const wordTimes = (line: number, word: string) => (line >= 0 && LINES[line] ? LINES[line].filter((w) => norm(w.w) === word).map((w) => w.t) : []);
'''
open('../src/data/timing.ts','w').write(ts)
print('lines',len(lines),'chunks',len(chunks),'hits',len(H))
