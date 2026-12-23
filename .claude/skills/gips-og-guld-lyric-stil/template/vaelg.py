"""vaelg.py – hvilke ulige frames skal renderes rigtigt? (kameraspring, store afdækninger, og præcis på de hårdeste hændelser)"""
import json,glob,math
R={}
for p in glob.glob('fr/*/warp_*.json'): R.update({int(k):v for k,v in json.load(open(p)).items()})
# hændelser i selve 3D-verdenen der skal ligge præcist (sek)
EV=[2.62,4.28,5.97,7.89,10.53,11.25,13.45,14.92,16.28,16.55,17.28,17.51,17.68,17.93,19.45,20.92,22.53,23.25,23.66,23.90,24.27,24.39,25.50,26.92,28.80,28.93,29.11,29.29,31.46,31.75,32.52,33.69,34.80,35.61,36.74,37.37,38.50,38.80,40.30,40.61,43.20,44.57,46.02,46.41,47.48,48.07,49.52,49.95,50.33,52.30,53.94]
ev=set()
for t in EV:
    f=math.ceil(t*24-.35); 
    if f%2: ev.add(f)
bad={f for f,v in R.items() if v['ok']<.965 or v['a']<.925}; al=set(range(1,1319,2)); mis=sorted(al-set(R)); X=sorted(bad|(ev&al))
json.dump(X,open('plan.json','w')); print('warp-frames',len(R),'uden warp',len(mis),mis[:12],'| kamera/afdækning',len(bad),'| hændelser',len(ev),'| skal renderes',len(X)); print(X)
