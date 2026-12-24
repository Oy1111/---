import sys, json, numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open('/tmp/claude-0/s/123556048734/scratchpad/tools/wh.py').read().split("if __name__")[0])
a0,a1,out=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; W=float(sys.argv[4]) if len(sys.argv)>4 else 0.8; STEP=float(sys.argv[5]) if len(sys.argv)>5 else 0.1
res=[]
for x in np.arange(a0,a1,STEP):
    res.append([round(float(x),2),dec(x,x+W)])
    if len(res)%20==0: json.dump(res,open(out,'w'),ensure_ascii=False)
json.dump(res,open(out,'w'),ensure_ascii=False); print('DONE')
