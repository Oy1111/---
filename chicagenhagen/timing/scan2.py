import sys,json; A,B=float(sys.argv[1]),float(sys.argv[2]); sys.argv=['x','song16.wav']
exec(open('asr.py').read().split("if __name__")[0])
out=[]; x=A
while x<B:
    out.append([round(x,2),dec_(x,x+0.8)]); print(out[-1],flush=True); x+=0.1
json.dump(out,open(f'scan_{int(A)}.json','w'),ensure_ascii=False)
