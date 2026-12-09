import json, re
OFF=5.8; C2=14.774
lines=[]
raw=[l.strip() for l in open('words.txt',encoding='utf8') if l.strip() and not l.startswith('#')]
def parse(r,add=0):
    out=[]
    for p in r.split('|'):
        w,t=p.rsplit(' ',1); key=w.startswith('*'); it=w.startswith('~'); w=w.lstrip('*~')
        out.append({'w':w,'t':round(float(t)+add-OFF,3),'key':key,'it':it})
    return out
ch=[parse(r) for r in raw[:5]]
ch2=[parse(r,C2) for r in raw[:5]]
vs=[parse(r) for r in raw[5:]]
lines=ch+ch2+vs
beats=[round(b-OFF,3) for b in json.load(open('beats.json')) if b>=OFF and b<OFF+55]
ts='// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (s). Lyd-offset %.1f s, omkvæd 2 = +%.3f s\n'%(OFF,C2)
ts+='export type Word = { w: string; t: number; key: boolean; it: boolean };\n'
ts+='export const LINES: Word[][] = '+json.dumps(lines,ensure_ascii=False)+';\n'
ts+='export const BEATS: number[] = '+json.dumps(beats)+';\n'
ts+='export const C2 = %.3f;\nexport const OFF = %.1f;\n'%(C2,OFF)
open('../src/data/timing.ts','w').write(ts)
print(len(lines),'linjer', len(beats),'beats')
for i,l in enumerate(lines): print(i, l[0]['t'], ' '.join(w['w'] for w in l))
