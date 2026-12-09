# words.txt (sang-tid) -> ../src/data/timing.ts + ../src/data/events.ts  (video-tid = sang-tid - OFF)
import json, re, numpy as np, librosa
OFF=12.5; DUR=55.0
y,sr=librosa.load('vocals.wav',sr=22050)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)
chunks=[];allw=[]
for raw in open('words.txt',encoding='utf8'):
    raw=raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    style='normal'
    m=re.search(r'\{(\w+)\}',raw)
    if m: style=m.group(1); raw=raw.replace(m.group(0),'')
    ws=[]
    for part in raw.split('|'):
        w,t=part.strip().rsplit(' ',1); t=float(t)
        key=w.startswith('*'); w=w.lstrip('*'); it=w.startswith('~'); w=w.lstrip('~')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.06: t=float(k)
        wd={'w':w.replace('_',' '),'t':round(t-OFF,3),'key':key}
        if it: wd['it']=True
        ws.append(wd); allw.append(wd)
    chunks.append({'style':style,'words':ws,'t0':ws[0]['t']})
for i,c in enumerate(chunks):
    nx=chunks[i+1] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.5) if nx else min(last+1.0,DUR-0.6),3)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if OFF<=b<OFF+DUR]
norm=lambda s: re.sub(r"[^a-zæøå0-9 ]",'',s.lower())
def W(word,i=0):
    r=[w['t'] for w in allw if norm(w['w'])==word]
    return r[i]
EV=dict(fordobler1=W('fordobler'),peng1=W('peng'),hen1=W('hen'),kontakt1=W('kontakt'),sverige1=W('sverige'),skjuta1=W('skjuta'),
 liv3=W('liv'),skejs=W('skejs'),walaal=W('walaal'),liv4=W('liv',1),lacag1=W('lacag'),fordobler2=W('fordobler',1),kontakt2=W('kontakt',1),
 sverige2=W('sverige',1),skjuta2=W('skjuta',1),liv7=W('liv',2),lacag2=W('lacag',1),hen7=W('hen',2),vihen=W('hen',3),satset=W('satset'),
 casino=W('casino'),allin=W('all in'),taskforce=W('task force'),ikk=W('ikk'),stop=W('stop'),goremal=W('gøremål'),stadig1=W('stadigvæk'),
 narko=W('narko'),sirener=W('sirener'),fart1=W('fart'),bagved=W('bagved'),orhoh=W('orhoh'),champagne=W('champagne'),dobblet=W('dobblet'),
 sugo=W('sugo'),udenfor1=W('udenfor'),habez=W('habez'),udenfor2=W('udenfor',1),end=54.2)
HITS=[[EV[k],s] for k,s in [('fordobler1',1),('skjuta1',.8),('skejs',.6),('lacag1',.6),('fordobler2',1),('skjuta2',1),('casino',.7),('allin',.8),('stop',.9),('fart1',.6),('champagne',1),('sugo',1),('habez',.7),('udenfor2',.6)]]
FL=[[EV['skjuta1']+0.05,.35,.4],[EV['skjuta2']+0.05,.45,.45],[EV['champagne'],.5,.5],[EV['sugo'],.35,.4],[EV['allin'],.25,.3]]
ts=f'''// AUTO-GENERERET af timing-tools/gen.py – video-tid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean; it?: boolean }};
export type Chunk = {{ style: string; words: Word[]; t0: number; t1: number }};
export const OFFSET = {OFF};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(HITS)};
export const FLASHES: [number, number, number][] = {json.dumps(FL)};
export const DIPS: [number, number][] = [];
'''
open('../src/data/timing.ts','w').write(ts)
open('../src/data/events.ts','w').write('// AUTO-GENERERET af gen.py\nexport const EV = '+json.dumps(EV,indent=1)+';\n')
print(len(chunks),'chunks'); print(EV)
