import sys;f=sys.argv[1];pairs=sys.argv[2:];sys.argv=['x',f];exec(open('tb.py').read().split("if __name__")[0])
for p in pairs:
    p0,p1=map(float,p.split(":"));print(p,run(p0-20,p1-20) if "voc" in f else run(p0,p1),flush=True)
