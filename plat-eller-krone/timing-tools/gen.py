# Bygger src/data/timing.ts ud fra words_pek.txt (lydtid) + chunk-markup
import json, re, numpy as np, librosa
OFF=16.4; VOFF=10.0  # vocals_seg.wav starter ved 10 s
y,sr=librosa.load('vocals_seg.wav',sr=22050)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)+VOFF
lines=[];chunks=[]
for raw in open('words_pek.txt',encoding='utf8'):
    raw=raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    style='normal'
    m=re.match(r'^\{(\w+)\}',raw)
    if m: style=m.group(1);raw=raw[m.end():]
    li=[];cur=[]
    for part in raw.split('|'):
        part=part.strip()
        if part=='/':
            chunks.append({'li':len(lines),'style':style,'words':cur});cur=[];continue
        w,t=part.rsplit(' ',1);t=float(t);key=w.startswith('*');w=w.lstrip('*')
        it=w.startswith('~');w=w.lstrip('~')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.07: t=float(k)
        wd={'w':w,'t':round(t-OFF-0.04,3),'key':key}
        if it: wd['it']=True
        li.append(wd);cur.append(wd)
    if cur: chunks.append({'li':len(lines),'style':style,'words':cur})
    lines.append(li)
OUTRO=54.9
for c in chunks: c['t0']=c['words'][0]['t']
for i,c in enumerate(chunks):
    nx=chunks[i+1] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.5) if nx else last+1.2,3)
    c['t1']=min(c['t1'],OUTRO)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if OFF<=b<OFF+56]
def wts(li,word): return [w['t'] for w in lines[li] if re.sub(r"[^a-zæøå0-9-]",'',w['w'].lower())==word]
H=[]
for li,w,s in json.load(open('hits.json')):
    ts_=wts(li,w)
    if not ts_: print('MANGLER',li,w);continue
    H.append([ts_[0],s])
F=[]
for li,w,s,d in json.load(open('flashes.json')):
    ts_=wts(li,w)
    if not ts_: print('MANGLER F',li,w);continue
    F.append([ts_[0],s,d])
ts=f'''// AUTO-GENERERET af gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean; it?: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const OFFSET = {OFF};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(H)};
export const FLASHES: [number, number, number][] = {json.dumps(F)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
export const wordTimes = (line: number, word: string) => (line >= 0 ? LINES[line].filter((w) => norm(w.w) === word).map((w) => w.t) : []);
export const lineOf = (line: number) => (line >= 0 ? LINES[line] : []);
'''
open('../src/data/timing.ts','w').write(ts)
print('lines',len(lines),'chunks',len(chunks))
for i,l in enumerate(lines): print(i, l[0]['t'], l[-1]['t'], ' '.join(w['w'] for w in l)[:60])
