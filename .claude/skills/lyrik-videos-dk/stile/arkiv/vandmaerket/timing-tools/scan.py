import sys, json
exec(open('tb.py').read().split("if __name__")[0].replace("sys.argv[1]","'full16.wav'"))
st,en=float(sys.argv[1]),float(sys.argv[2]); out=[]; x=st
while x<en:
    out.append([round(x,2),run(x,x+0.8)]); print(out[-1],flush=True); x+=0.1
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
