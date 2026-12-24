import sys,json;st=float(sys.argv[1]);en=float(sys.argv[2]);out=sys.argv[3];sys.argv=['x','full16.wav'];exec(open('tb.py').read().split("if __name__")[0])
import numpy as np
res=[]
for x in np.arange(st+0.6,en,0.15):
    res.append([round(float(x),2),run(st,x)]);print(res[-1],flush=True)
json.dump(res,open(out,'w'),ensure_ascii=False)
