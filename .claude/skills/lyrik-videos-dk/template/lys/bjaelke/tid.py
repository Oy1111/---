# ordtider i videoens tid: gennemsnit af vokal og mix, og hvor de er uenige, den der foelger moenstret i de andre omkvaed
import json; T0=12.965; R=[]
for a in ('1','2'):
    V=json.load(open(f'../lyd/v{a}.json')); M=json.load(open(f'../lyd/m{a}.json'))
    for v,m in zip(V,M): R.append([[x[0],round(((x[1]+y[1])/2 if abs(x[1]-y[1])<.2 else min(x[1],y[1]))-T0,3),round(max(x[2],y[2])-T0,3)] for x,y in zip(v,m)])
json.dump(R,open('ord.json','w'),ensure_ascii=False)
for i,l in enumerate(R): print(i,' '.join(f'{w}@{a}' for w,a,b in l))
