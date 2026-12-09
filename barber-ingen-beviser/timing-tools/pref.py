import sys,json;sys.argv=['x'];exec(open('tb.py').read().split("if __name__")[0])
import numpy as np
out={}
for s in [16.0,19.8,23.8,27.8,31.8,35.8,39.8,43.8,48.3,52.3,56.6,64.6]:
    rows=[]
    for e in np.arange(s+0.3,s+4.6,0.15):
        rows.append([round(float(e),2),run(s,e)])
    out[s]=rows; json.dump(out,open('pref.json','w'),ensure_ascii=False); print(s,flush=True)
print('DONE')
