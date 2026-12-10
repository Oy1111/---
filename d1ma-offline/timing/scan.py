import sys; sys.argv=['x','song16.wav']
exec(open('asr.py').read().split("if __name__")[0])
import json
out=[]
x=16.0
while x<84.0:
    out.append([round(x,2),dec_(x,x+0.8)]); print(out[-1],flush=True); x+=0.1
json.dump(out,open('scan.json','w'),ensure_ascii=False)
