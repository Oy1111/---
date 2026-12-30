"""ordtider i filmens tid (0 = slag 60 i sangen). Gennemsnit af mix og vokal, når de er enige, ellers rettelsen i FIX"""
import json
S0=31.72894736842105; D=1642/30; A,B=[json.load(open(f'../lyd/a_{q}.json')) for q in ('mix','vok')]
FIX={(6,'en'):31.50,(6,'smooth'):32.64,(30,'I',1):84.00,(30,'know'):84.20,(7,'Hun'):33.50,(13,'med'):47.80,(13,'hende'):48.02,(21,"Hvor'n"):63.60,(28,'døren'):79.05,(28,'for'):79.57,(28,'hende'):80.11,(12,'jeg'):45.12,(12,"svared'"):45.32}
O={}
for l in range(6,31):
    r=[]; n={}
    for a,b in zip(A[l],B[l]):
        w=a[0]; n[w]=n.get(w,-1)+1; k=(l,w,n[w]) if (l,w,n[w]) in FIX and n[w] else (l,w); t=FIX[k] if k in FIX and (len(k)==3 or n[w]==0 or (l,w,n[w]) in FIX) else (a[1]+b[1])/2 if abs(a[1]-b[1])<=.15 else None
        if t is None: print('uenig',l,w,a[1],b[1]); t=a[1]
        r.append((w,round(t-S0+(D if t<S0 else 0),2)))
    O[l]=r
if __name__=='__main__':
    for l in O: print(l,' '.join(f'{w}@{t}' for w,t in O[l]))
    json.dump(O,open('ord.json','w'),ensure_ascii=False)
