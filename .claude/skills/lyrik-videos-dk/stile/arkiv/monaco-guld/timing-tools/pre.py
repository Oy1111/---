import sys,json;sys.argv=['x','a16.wav'];exec(open('tb.py').read().split("if __name__")[0])
import numpy as np
st=float(sys.argv[-2]) if False else None
res={}
for s0 in [16.5,26.0,35.0,44.0,52.0,60.0,66.0]:
    rows=[]
    for x in np.arange(s0+0.3,min(s0+10,74),0.12):
        rows.append([round(float(x),2),run(s0,x)])
    res[s0]=rows
json.dump(res,open('prefix.json','w'),ensure_ascii=False);print('done')
