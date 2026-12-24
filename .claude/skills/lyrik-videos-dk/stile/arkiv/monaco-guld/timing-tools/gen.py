import json, re, numpy as np, librosa
OFF=17.6; END=OFF+55
y,sr=librosa.load('vocals.wav',sr=22050,offset=14,duration=62)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)+14
lines=[]
for raw in open('words.txt',encoding='utf8'):
    raw=raw.strip()
    if not raw or raw.startswith('#'): continue
    words=[];ck=0;chunk=0
    for p in raw.split('|'):
        p=p.strip()
        if p=='/': chunk+=1; continue
        w,t=p.rsplit(' ',1);t=float(t)
        key=w.startswith('*');it=w.startswith('~');w=w.lstrip('*~')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.07: t=float(k)
        words.append({'w':w,'t':round(t-OFF-0.04,3),'key':key,'it':it,'c':chunk})
    lines.append({'words':words})
b=json.load(open('beats.json'))
B=[round(x-OFF,3) for x in b if OFF<=x<=END]
open('../src/data/timing.ts','w').write(f'''// AUTO-GENERERET af timing-tools/gen.py – videotid i sek. Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean; it: boolean; c: number }};
export const OFF = {OFF};
export const LINES: {{ words: Word[] }}[] = {json.dumps(lines,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
''')
print(len(lines),'linjer',len(B),'beats')
