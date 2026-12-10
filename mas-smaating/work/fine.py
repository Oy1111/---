import sys,json;sys.argv=['x','song16.wav'];exec(open('tb.py').read().split("if __name__")[0])
import numpy as np
out=[]
for x in np.arange(13.8,70.0,0.1):
    out.append([round(float(x),2),run(x,x+0.8)])
    if len(out)%50==0: json.dump(out,open('scan.json','w'),ensure_ascii=False);print(round(x,1),flush=True)
json.dump(out,open('scan.json','w'),ensure_ascii=False);print('DONE')
