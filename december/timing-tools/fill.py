# fletter CTC-tider (vokal + mix) ind i markup.txt -> tekst.txt. Manuelle rettelser i FIX (linje, ordnr) -> mp3-tid
import json, numpy as np, re
D='/tmp/claude-0/s/123556048734/scratchpad/dec/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
FIX={(1,0):12.62,(1,1):12.86,(1,2):13.12,(6,0):26.55,(6,1):26.73,(9,3):34.65,(9,4):34.87,(9,5):35.15,(9,6):35.29,(9,7):35.45,
     (10,0):36.86,(12,4):43.12,(13,6):45.98,(14,0):50.5}
out=[]
for li,raw in enumerate(l for l in open('markup.txt',encoding='utf8') if l.strip() and not l.startswith('#')):
    toks=raw.split();wi=0;res=[]
    for tk in toks:
        if tk=='|':res.append('|');continue
        a,b=v[li][wi][1],m[li][wi][1]
        t=FIX.get((li,wi),(a+b)/2 if abs(a-b)<=.15 else a)
        res.append(f'{tk}@{t:.2f}');wi+=1
    assert wi==len(v[li]),(li,wi,len(v[li]))
    out.append(' '.join(res))
open('tekst.txt','w',encoding='utf8').write('\n'.join(out)+'\n');print('\n'.join(out))
