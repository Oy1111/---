# Bygger src/data/timing.ts: ordtider (align3 + håndrettelser), chunks, beats, hits, flashes
import json, re, librosa, numpy as np
OFF=14.6; OUTRO=53.55
al={int(k):v for k,v in json.load(open('align3.json')).items()}
T={li:[w[1] for w in al[li]] for li in al}
T[20]=[59.75,60.35,60.85,61.45,62.45,62.7,62.85,63.35]
T[21]=[63.6,64.2,64.7,65.3,66.35,66.6,66.8,67.3]
lines=[l.split() for l in open('lyrics.txt',encoding='utf8').read().strip().split('\n')]
# stil, chunk-starter (ordindeks), nøgleord (ordindeks)
SPEC={
0:('sign',[0],[2,3]),
1:('snake',[0,5],[4,9]),
2:('ring',[0,5],[3,4,6,7,8,9]),
3:('talk',[0,5],[3,8]),
4:('normal',[0,5],[6]),
5:('gold',[0],[4]),
6:('stamp',[0],[1,5]),
7:('neon',[0,4],[2,7]),
8:('kick',[0,5],[6,7]),
9:('knock',[0,4],[3,6]),
10:('siren',[0],[2,3]),
11:('yawn',[0],[2,6]),
12:('vanish',[0,5],[3,4]),
13:('normal',[0],[4]),
14:('smoke',[0,4],[3,6]),
15:('smoke',[0,4],[6,7]),
16:('heart',[0,4],[0,1,4]),
17:('call',[0,6,8],[5,6,8,9]),
18:('hook',[0,3],[2,5]),
19:('hook',[0,3],[2,4,5,6]),
20:('bigA',[0,4],[0,1,2,3,6,7]),
21:('bigA',[0,4],[0,1,2,3,6,7]),
}
ys,sr=librosa.load('vocals.wav',sr=22050,offset=4,duration=62)
ons=librosa.onset.onset_detect(y=ys,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)+14
L=[];C=[]
for li in range(22):
    st,cs,ks=SPEC[li];ws=[]
    for i,w in enumerate(lines[li]):
        t=T[li][i]
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.07: t=float(k)
        if ws and t-OFF-0.04<=ws[-1]['t']+0.08: t=max(T[li][i],ws[-1]['t']+OFF+0.04+0.12)
        w=w.replace('(','').replace(')','')
        ws.append({'w':w,'t':round(t-OFF-0.04,3),'key':i in ks})
    L.append(ws)
    for j,c in enumerate(cs):
        e=cs[j+1] if j+1<len(cs) else len(ws)
        C.append({'li':li,'style':st,'words':ws[c:e]})
for c in C: c['t0']=c['words'][0]['t']
for i,c in enumerate(C):
    nx=C[i+1] if i+1<len(C) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.5) if nx else last+1.2,3)
    c['t1']=min(c['t1'],OUTRO-0.05)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if OFF<=b<OFF+56]
def wt(li,w,n=0):
    r=[x['t'] for x in L[li] if re.sub(r"[^a-zæøå0-9]",'',x['w'].lower())==w]; return r[n]
HITS=[[wt(0,'a'),.6],[wt(1,'slanger'),.4],[wt(2,'ring'),.5],[wt(3,'sagen'),.4],[wt(4,'overlever'),.4],[wt(6,'nærige'),.5],
 [wt(8,'døren'),.9],[wt(9,'fuck'),.5],[wt(10,'panser'),.6],[wt(12,'væk'),.6],[wt(14,'habez'),.3],[wt(16,'altid'),.4],
 [wt(17,'kalder'),.8],[wt(19,'a'),1.0]]+[[x['t'],.55] for li in (20,21) for x in L[li] if x['w'].startswith('A')]
FL=[[wt(8,'døren'),.45,.35],[wt(17,'kalder'),.5,.45],[wt(19,'a'),.4,.4]]
ts=f'''// AUTO-GENERERET af timing-tools/build.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const AUDIO_OFFSET = {OFF};
export const OUTRO = {OUTRO};
export const LINES: Word[][] = {json.dumps(L,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(C,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(HITS)};
export const FLASHES: [number, number, number][] = {json.dumps(FL)};
export const DIPS: [number, number][] = [[{OUTRO}, 0.12]];
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9]/g, "");
export const wordTimes = (line: number, word: string) => LINES[line].filter((w) => norm(w.w) === word).map((w) => w.t);
export const lineStart = (line: number) => LINES[line][0].t;
export const lineEnd = (line: number) => LINES[line][LINES[line].length - 1].t + 0.5;
'''
open('../src/data/timing.ts','w').write(ts)
for i,l in enumerate(L): print(i,f"{l[0]['t']:6.2f}",' '.join(x['w'] for x in l))
