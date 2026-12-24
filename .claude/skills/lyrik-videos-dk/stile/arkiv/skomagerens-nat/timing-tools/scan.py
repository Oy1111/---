import sys, json
sys.argv=['x','vocals16.wav']
exec(open('asr.py').read().split("if __name__")[0])
out=[]; x=float(17.0)
while x<69.0:
    out.append([round(x,2),dec_(x,x+0.8)]); print(out[-1],flush=True); x+=0.1
json.dump(out,open('scan.json','w'),ensure_ascii=False)
