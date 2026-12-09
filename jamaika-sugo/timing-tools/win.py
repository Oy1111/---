import sys;ARGS=sys.argv[1:];sys.argv=['x','a16.wav'];exec(open('tb.py').read().split("if __name__")[0])
for p in ARGS:
    s,e=map(float,p.split(':'));print(s,e,run(s,e),flush=True)
