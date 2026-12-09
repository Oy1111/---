import sys,json,os;sys.argv=['x'];exec(open('tb.py').read().split("if __name__")[0])
import numpy as np
fn='fine.json'; out=json.load(open(fn)) if os.path.exists(fn) else []
done={o[0] for o in out}
for x in np.arange(16.5,73.0,0.1):
    x=round(float(x),2)
    if x in done: continue
    out.append([x,run(x,x+0.8)])
    if len(out)%10==0: json.dump(out,open(fn,'w'),ensure_ascii=False);print(x,flush=True)
json.dump(out,open(fn,'w'),ensure_ascii=False);print('DONE')
