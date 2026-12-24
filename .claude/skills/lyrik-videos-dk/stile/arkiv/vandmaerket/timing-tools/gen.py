import json, re
CLIP=18.1; TOTAL=55.0; HOOK2=9.14
W=json.load(open('words_raw.json'))
ons=json.load(open('onsets.json'))
byl={}
for w,t,l in W: byl.setdefault(l,[]).append([w,t])
# grov-rettelser fra scan-læsning
OV={(5,1):29.75,(5,2):30.25,(5,3):30.45,(5,4):30.7,(5,5):30.9,(5,6):31.15,(6,3):32.4,(6,4):32.75,(6,5):33.05,
    (7,2):35.55,(7,3):35.85,(12,1):46.05,(12,2):46.3,(12,3):46.85,(12,4):47.05,(13,2):48.2,(13,3):48.65,(13,4):49.35,
    (16,2):56.15,(17,1):57.15,(17,2):57.3,(0,1):18.49,(0,3):18.9,(0,4):19.05,(0,5):19.3,(0,6):19.45,(0,7):19.62}
# ankre (verificerede nøgleord/linjestarter)
AN={(0,0):18.32,(0,2):18.66,(1,0):20.29,(1,8):21.87,(2,0):22.57,(2,8):24.21,(3,0):24.65,(3,5):26.61,(4,0):27.10,(4,8):28.8,
    (5,0):29.2,(6,0):31.6,(6,6):33.4,(7,0):34.12,(7,1):34.62,(8,0):36.6,(8,4):37.7,(9,0):38.45,(9,6):39.64,(10,0):40.6,(10,1):40.9,
    (11,0):42.1,(11,5):43.42,(12,0):45.3,(13,0):47.9,(13,5):49.65,(14,0):50.25,(14,8):51.8,(15,0):52.7,(15,5):54.2,
    (16,0):54.95,(16,1):55.65,(17,0):57.0,(17,8):58.72,(18,0):59.42,(18,10):61.05,(19,0):61.55,(19,11):63.68}
for k,v in OV.items(): byl[k[0]][k[1]][1]=v
for k,v in AN.items(): byl[k[0]][k[1]][1]=v
syl=lambda w: max(1,len(re.findall(r'[aeiouyæøå]+',w.lower())))
def fix_line(l,end):
    ws=byl[l]; anc=[i for i in range(len(ws)) if (l,i) in AN]+[len(ws)]
    if anc[0]!=0: anc=[0]+anc
    times=[w[1] for w in ws]+[end]
    for a,b in zip(anc[:-1],anc[1:]):
        ta,tb=times[a],times[b] if b<len(ws) else end
        inner=list(range(a+1,b))
        ok=all(ta<times[i]<tb for i in inner) and all(times[i]<times[j] for i,j in zip(inner,inner[1:]))
        if not ok:
            # stavelses-fordeling mellem ankrene (sidste segment: brug ord-længde, stop ~ ved end-0.15)
            span=(tb-ta) if b<len(ws) else min(tb-ta, 0.22*sum(syl(ws[i][0]) for i in range(a,b)))
            S=[syl(ws[i][0]) for i in range(a,b)]; tot=sum(S); c=0
            for i,sv in zip(range(a,b),S):
                if i>a: ws[i][1]=ta+span*c/tot
                c+=sv
    # snap ikke-ankre til nærmeste vokal-onset (±0.08) og hold rækkefølgen
    for i,w in enumerate(ws):
        if (l,i) in AN: continue
        near=min(ons,key=lambda o:abs(o-w[1]))
        if abs(near-w[1])<0.08: w[1]=near
    for i in range(1,len(ws)):
        if ws[i][1]<ws[i-1][1]+0.07: ws[i][1]=ws[i-1][1]+0.07
starts=[byl[l][0][1] for l in range(20)]
for l in range(20): fix_line(l, starts[l+1] if l<19 else 64.0)
lines=[[ [w,t] for w,t in byl[l]] for l in range(20)]
lines+= [[[w,t+HOOK2] for w,t in lines[l]] for l in range(16,20)]
KEY={0:'ender,',1:'hajtænder',2:'gelænder',3:'december',4:'para,',5:'Sort',6:'Benz',7:'overvægt',8:'opera',9:'hæver,',10:'soleklart,',11:'olietragt,',12:"Skarpskytter',",13:'blokvold',14:'ægte',15:'nægter',16:'bagmand,',17:'sengekant',18:'penge',19:'kan'}
ITA={0:'hvis',1:'G,',2:"lig'som",3:'ligesom',4:'og',5:'eller',6:'og',8:'som',9:'og',10:'at',11:'som',12:'der',13:'er',14:'den',15:'med',17:'til',18:'et',19:'et'}
DISP={'Fuck':'F*ck'}
out=[]
for li,ws in enumerate(lines):
    base=li if li<20 else li-4
    k=KEY.get(base); it=ITA.get(base)
    st=ws[0][1]-CLIP
    en=(lines[li+1][0][1] if li+1<len(lines) else CLIP+TOTAL)-CLIP
    wl=[]
    for w,t in ws:
        kind='k' if w==k else ('i' if w==it else 'n')
        disp=DISP.get(w,w).rstrip(',').replace(' -','')
        wl.append([disp,round(t-CLIP,3),kind])
    out.append({'start':round(st,3),'end':round(en,3),'words':wl})
grid=json.load(open('grid.json'))
beats=[round(b-CLIP,3) for b in grid['beats'] if CLIP-1<b<CLIP+TOTAL+1]
# downbeats: fase k=0 (18.323 + n*4*per)
per=grid['per']; db=[round(18.323+n*4*per-CLIP,3) for n in range(-1,26) if -1< 18.323+n*4*per-CLIP < TOTAL+1]
ts='// Genereret af timing-tools/gen.py – ret tider dér\n'
ts+=f'export const CLIP = {CLIP};\nexport const TOTAL = {TOTAL};\nexport const HOOK2 = {HOOK2};\n'
ts+='export const LINES: {start: number; end: number; words: [string, number, string][]}[] = '+json.dumps(out,ensure_ascii=False)+';\n'
ts+='export const BEATS: number[] = '+json.dumps(beats)+';\nexport const DOWNBEATS: number[] = '+json.dumps(db)+';\n'
open('../src/data/timing.ts','w').write(ts)
json.dump(out,open('lines.json','w'),ensure_ascii=False)
for i,l in enumerate(out): print(i, f"{l['start']:6.2f}-{l['end']:6.2f}", ' '.join(f"{w}@{t:.2f}{'*' if k=='k' else ''}" for w,t,k in l['words']))
