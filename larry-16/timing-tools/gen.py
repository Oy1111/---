# Bygger src/data/timing.ts. Linjer: scene ink start slut | tekst   (*nøgleord, ~kursiv, ord@tid = fast tid)
import json, re, numpy as np, librosa
OFF=24.6; CUT=(999,999); VOFF=20.0  # vocals.wav starter ved sang 20.0
def v(s):  # sangtid -> videotid
    return s-OFF if s<CUT[0] else s-OFF-(CUT[1]-CUT[0])
y,sr=librosa.load('vocals.wav',sr=22050)
hop=220; e=librosa.feature.rms(y=y,frame_length=1024,hop_length=hop)[0]; dt=hop/sr
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.05)+VOFF
syl=lambda w: max(1,len(re.findall(r'[aeiouyæøå]+',w.lower())))
lines=[];scenes=[];uv=[];hits=[]
for raw in open('lyrics.txt',encoding='utf8'):
    raw=raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    head,txt=raw.split('|',1)
    sc,ink,a,b=head.split(); a=float(a); b=float(b)
    toks=txt.split()
    ws=[];fixed={}
    for i,tk in enumerate(toks):
        m=re.match(r'^(.*)@([\d.]+)$',tk)
        if m: tk=m.group(1); fixed[i]=float(m.group(2))
        ws.append(tk)
    S=[syl(w.strip('*~')) for w in ws]
    fixed.setdefault(0,a)
    anc=sorted(fixed.items())+[(len(ws),b)]
    T=[0.0]*len(ws)
    for (i0,t0),(i1,t1) in zip(anc,anc[1:]):
        tot=sum(S[i0:i1]); c=0
        for i in range(i0,i1):
            T[i]=t0+(t1-t0)*c/tot*0.85 if i not in fixed else fixed[i]; c+=S[i]
            if i not in fixed:
                k=ons[np.argmin(abs(ons-T[i]))]
                if abs(k-T[i])<=.07: T[i]=float(k)
    out=[]
    for i,w in enumerate(ws):
        key=w.startswith('*'); it=w.startswith('~'); w=w.lstrip('*~')
        out.append({'w':w,'t':round(v(T[i]),3),'key':key,'it':it})
    for i in range(1,len(out)): out[i]['t']=max(out[i]['t'],out[i-1]['t']+0.06)
    scenes.append([round(v(a)-0.05,3),sc,int(ink),len(lines)])
    lines.append(out)
OUTRO=v(78.3); TOTAL=55.0
chunks=[]
for li,l in enumerate(lines):
    # del lange linjer i to bidder ved komma/nøgleord
    chunks.append({'li':li,'words':l})
for i,c in enumerate(chunks):
    c['t0']=c['words'][0]['t']
for i,c in enumerate(chunks):
    nx=chunks[i+1]['t0'] if i+1<len(chunks) else OUTRO
    c['t1']=round(min(nx-0.03,c['words'][-1]['t']+1.6),3)
scenes[0][0]=0
B=[round(v(b),3) for b in json.load(open('beats.json')) if OFF<=b<OFF+58 and not (CUT[0]<=b<CUT[1])]
H=[[w['t'],1] for l in lines for w in l if w['key']]
UV=[[v(41.25),v(42.7)]]
ts=f'''// AUTO-GENERERET af timing-tools/gen.py – videotid i sek. Sang-offset {OFF}s, klip {CUT}.
export type Word = {{ w: string; t: number; key: boolean; it: boolean }};
export type Chunk = {{ li: number; words: Word[]; t0: number; t1: number }};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const SCENES: [number, string, number, number][] = {json.dumps(scenes,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(H)};
export const UV: [number, number][] = {json.dumps(UV)};
export const OUTRO = {OUTRO:.3f};
export const TOTAL = {TOTAL};
'''
open('../src/data/timing.ts','w').write(ts)
print('lines',len(lines))
for l in lines: print(' '.join(f"{w['w']}@{w['t']+OFF if w['t']+OFF<CUT[0] else w['t']+OFF+CUT[1]-CUT[0]:.2f}" for w in l))
