import sys,re;sys.argv=['x','a16.wav'];exec(open('tb.py').read().split("if __name__")[0])
for raw in open('words.txt',encoding='utf8'):
    for p in raw.strip().split('|'):
        w,t=p.rsplit(' ',1);t=float(t)
        if not w.startswith('*') and '#' not in w: continue
        print(f'{t:6.2f} {w:22s} -> {run(t-0.03,t+0.7)}',flush=True)
