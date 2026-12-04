# Bygger ../src/timing.ts ud fra words.txt (lydtid). Video-tid = lyd - OFF
import json, re, numpy as np, librosa
OFF=4.5; DUR=55.0
y,sr=librosa.load('vocals.wav',sr=22050,duration=60)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)
chunks=[];EV={}
for raw in open('words.txt',encoding='utf8'):
    raw=raw.strip()
    if not raw: continue
    ws=[]
    for p in raw.split('|'):
        w,t=p.rsplit(' ',1);t=float(t)
        m=re.search(r'#(\w+)',w); tag=m.group(1) if m else None; w=re.sub(r'#\w+','',w)
        key=w.startswith('*'); it=w.startswith('~'); w=w.lstrip('*~')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.06: t=float(k)
        t=round(t-OFF,3)
        if tag: EV[tag]=t
        ws.append({'w':w,'t':t,'key':key,'it':it})
    chunks.append({'words':ws,'t0':ws[0]['t']})
for i,c in enumerate(chunks):
    nx=chunks[i+1]['t0'] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx-0.03,last+1.6) if nx else last+1.5,3)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if b>=OFF]
open('../src/timing.ts','w',encoding='utf8').write(f'''// AUTO-GENERERET af timing-tools/gen.py – tider i video-sek. Lyd-offset {OFF}s
export type Word = {{ w: string; t: number; key: boolean; it: boolean }};
export type Chunk = {{ words: Word[]; t0: number; t1: number }};
export const AUDIO_OFFSET = {OFF};
export const DURATION_S = {DUR};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const EV: Record<string, number> = {json.dumps(EV)};
export const BEATS: number[] = {json.dumps(B)};
''')
print(len(chunks),'chunks',json.dumps(EV))
