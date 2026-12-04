# Provisorisk words.txt: fordel ord efter stavelser inden for hver linjes spænd
import json,re
sp=json.load(open('spans.json'))
syl=lambda w:max(1,len(re.findall(r'[aeiouyæøå]+',w.lower())))
out=[]
for (a,b),raw in zip(sp,[l.rstrip('\n') for l in open('lyrics.txt',encoding='utf8') if l.strip()]):
    m=re.match(r'^\{\w+\}',raw);pre=m.group(0) if m else '';raw=raw[len(pre):]
    toks=raw.split();ws=[x for x in toks if x!='/'];S=sum(syl(x) for x in ws);c=0;parts=[]
    for x in toks:
        if x=='/': parts.append('/');continue
        parts.append(f'{x} {a+(b-a)*c/S*0.92:.2f}');c+=syl(x)
    out.append(pre+' | '.join(parts))
open('words.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
