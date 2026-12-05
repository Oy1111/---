# Bygger src/data/timing.ts ud fra words.txt (sangtid) – OFF = klippets start i sangen
import json, re, numpy as np, librosa
OFF=8.3; DUR=55.0; VOFF=7.0
y,sr=librosa.load('/tmp/claude-0/s/472245137905/scratchpad/h/vocals_seg.wav',sr=22050)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)+VOFF
lines=[];chunks=[]
for raw in open('words.txt',encoding='utf8'):
    raw=raw.rstrip('\n')
    if not raw.strip(): continue
    style='gold'
    m=re.match(r'^\{(\w+)\}',raw)
    if m: style=m.group(1);raw=raw[m.end():]
    li=[];cur=[]
    for part in raw.split('|'):
        part=part.strip()
        if part.startswith('/'):
            if cur: chunks.append({'li':len(lines),'style':style,'words':cur});cur=[]
            part=part[1:].strip()
        w,t=part.rsplit(' ',1);t=float(t)
        key=w.startswith('*');ital=w.startswith('~');w=w.lstrip('*~')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.06: t=float(k)
        wd={'w':w,'t':round(t-OFF-0.04,3),'key':key,'it':ital};li.append(wd);cur.append(wd)
    if cur: chunks.append({'li':len(lines),'style':style,'words':cur})
    lines.append(li)
for c in chunks: c['t0']=c['words'][0]['t']
for i,c in enumerate(chunks):
    nx=chunks[i+1] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.3) if nx else DUR,3)
yb,srb=librosa.load('/tmp/claude-0/s/472245137905/scratchpad/h/mix44.wav',sr=22050)
tempo,b=librosa.beat.beat_track(y=yb,sr=srb,units='time')
B=[round(float(x)-OFF,3) for x in b if OFF<=x<=OFF+DUR]
# hits: alle nøgleord, ekstra kraft på udvalgte
strong={'brækker':.7,'nakken':.8,'game,':.5,'godt':.5,'kop':.5,'nok':.6,'flot':.6,'s1,':1.0,'lonely':.4,'hellig':.6,'racks':.7,'snapchat':.5,'back':.6,'sov':.5,'to':.6,'tænder':.7,'oktober':.6,'halloween':1.0,'halloween,':.8,'fin':.7}
H=[]
for li in lines:
    for w in li:
        s=strong.get(w['w'].lower())
        if s: H.append([w['t'],s])
F=[[h[0],0.35*h[1],0.35] for h in H if h[1]>=0.7]
out=['// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset %.1fs.'%OFF,
'export type Word = { w: string; t: number; key: boolean; it: boolean };',
'export type Chunk = { li: number; style: string; words: Word[]; t0: number; t1: number };',
'export const LINES: Word[][] = '+json.dumps(lines,ensure_ascii=False)+';',
'export const CHUNKS: Chunk[] = '+json.dumps(chunks,ensure_ascii=False)+';',
'export const BEATS: number[] = '+json.dumps(B)+';',
'export const HITS: [number, number][] = '+json.dumps(H)+';',
'export const FLASHES: [number, number, number][] = '+json.dumps(F)+';',
'export const DIPS: [number, number][] = [];',
'const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");',
'export const wordTimes = (line: number, word: string) => (line >= 0 && LINES[line] ? LINES[line].filter((w) => norm(w.w) === word).map((w) => w.t) : []);',
'export const lineStart = (line: number) => LINES[line][0].t;']
open('../src/data/timing.ts','w').write('\n'.join(out)+'\n')
print(len(lines),'linjer',len(chunks),'bidder',len(B),'beats', 'tempo',tempo)
for i,l in enumerate(lines): print(i, l[0]['t'], l[-1]['t'], ' '.join(w['w'] for w in l)[:60])
