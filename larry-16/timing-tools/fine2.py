import sys,json;sys.argv=['x','voc16.wav'];exec(open('tb.py').read().split("if __name__")[0])
import numpy as np
out=[]
for x in np.arange(30.0,62.0,0.1):  # vocals.wav starts at song 20.0
    out.append([round(float(x)+20,2),run(x,x+1.2)])
    if len(out)%20==0: json.dump(out,open('fine2.json','w'),ensure_ascii=False);print(x,flush=True)
json.dump(out,open('fine2.json','w'),ensure_ascii=False)
