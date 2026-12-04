import sys;sys.argv=['x','a16.wav'];exec(open('tb.py').read().split("if __name__")[0])
import sys as S
for q in S.stdin.read().split():
    s,e=map(float,q.split(','));print(s,e,run(s,e),flush=True)
