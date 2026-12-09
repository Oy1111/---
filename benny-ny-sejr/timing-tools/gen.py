# Bygger src/data/timing.ts ud fra words.txt (ankre i sangtid) – ord fordelt efter stavelser og snappet til vokal-onsets
import json, re, numpy as np, librosa
OFF=36.5; VOFF=30.0; END=91.5
y,sr=librosa.load('vocals.wav',sr=22050)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)+VOFF
syl=lambda w: max(1,len(re.findall(r'[aeiouyæøå]+',w.lower())))
raw=[l.rstrip('\n') for l in open('words.txt',encoding='utf8') if l.strip()]
parsed=[]
for r in raw:
    m=re.match(r'^\{(\w+)\}\s*',r); style=m.group(1); r=r[m.end():]
    toks=r.split(); segs=[]; cur=None; chunkid=0
    for tk in toks:
        if re.fullmatch(r'\d+(\.\d+)?',tk): cur={'t':float(tk),'w':[]}; segs.append(cur); continue
        if tk=='/': chunkid+=1; continue
        cur['w'].append((tk,chunkid))
    parsed.append((style,segs))
starts=[p[1][0]['t'] for p in parsed]
lines=[];chunks=[]
for li,(style,segs) in enumerate(parsed):
    lineEnd = starts[li+1]-0.15 if li+1<len(parsed) else END-0.2
    if li in (18,19): lineEnd=min(lineEnd, segs[-1]['t']+1.3)
    words=[]
    for si,s in enumerate(segs):
        e = segs[si+1]['t']-0.06 if si+1<len(segs) else lineEnd
        S=np.array([syl(w) for w,_ in s['w']],float)
        dur=min(e-s['t'], S.sum()*0.19+0.1)
        cum=np.concatenate([[0],np.cumsum(S)])[:-1]/S.sum()*dur
        for (w,c),x in zip(s['w'],cum):
            t=s['t']+x
            k=ons[np.argmin(abs(ons-t))]
            if abs(k-t)<=.07 and x>0: t=float(k)
            key=w.startswith('*') or w.startswith('"*')
            w2=w.replace('*','')
            words.append({'w':w2,'t':round(t-OFF-0.03,3),'key':key,'c':c})
    lines.append([{'w':d['w'],'t':d['t'],'key':d['key']} for d in words])
    for c in sorted(set(d['c'] for d in words)):
        ws=[{'w':d['w'],'t':d['t'],'key':d['key']} for d in words if d['c']==c]
        chunks.append({'li':li,'style':style,'words':ws})
for c in chunks: c['t0']=c['words'][0]['t']
for i,c in enumerate(chunks):
    nx=chunks[i+1] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.3) if nx else 55.0,3)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if OFF<=b<=END]
norm=lambda s: re.sub(r"[^a-zæøå0-9'-]","",s.lower())
def wts(li,word): return [w['t'] for w in lines[li] if norm(w['w'])==word]
HITS=[[0,'zone',0.6],[0,'zone',0.6,1],[1,'gmt',0.8],[2,'grader',0.6],[3,'kronraget',0.9],[4,'sejr',1.0],[5,'by',0.7],[6,'drejer',0.6],[7,'hovedregner',0.7],[9,'skørt',0.6],[10,'kørt',1.0],[11,'cuttet',1.0],[12,'høj',0.9],[14,'trøjer',0.5],[15,'øsregner',1.2],[17,'vejer',0.5],[18,'sandhed',0.8],[19,'sejr',1.0],[20,'sejr',1.0],[21,'sejr',1.3]]
H=[]
for h in HITS:
    ts=wts(h[0],h[1])
    if not ts: print('MANGLER',h); continue
    H.append([ts[h[3] if len(h)>3 else 0],h[2]])
F=[[wts(4,'sejr')[0],0.55,0.5],[wts(5,'by')[0],0.6,0.35],[wts(10,'kørt')[0],0.8,0.6],[wts(15,'øsregner')[0],0.7,0.5],[wts(19,'sejr')[0],0.4,0.45],[wts(20,'sejr')[0],0.4,0.45],[wts(21,'sejr')[0],0.5,0.6],[wts(12,'høj')[0],0.4,0.4]]
ts=f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number; rows?: Word[][] }};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(H)};
export const FLASHES: [number, number, number][] = {json.dumps(F)};
export const DIPS: [number, number][] = [];
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9'-]/g, "");
export const wordTimes = (line: number, word: string) => (line >= 0 && line < LINES.length ? LINES[line].filter((w) => norm(w.w) === word).map((w) => w.t) : []);
/** første ord i linjen */
export const LS = (li: number) => (li < LINES.length ? LINES[li][0].t : 55);
/** start på næste linje (eller videoens slutning) */
export const LE = (li: number) => (li + 1 < LINES.length ? LINES[li + 1][0].t - 0.1 : 55);
/** tid for et ord i en linje (i = n'te forekomst); falder tilbage til linjestart */
export const wt = (li: number, word: string, i = 0) => wordTimes(li, word)[i] ?? LS(li);
'''
open('../src/data/timing.ts','w').write(ts)
print('lines',len(lines),'chunks',len(chunks))
for li,l in enumerate(lines): print(li,' '.join(f"{w['w']}@{w['t']+OFF:.2f}" for w in l))
