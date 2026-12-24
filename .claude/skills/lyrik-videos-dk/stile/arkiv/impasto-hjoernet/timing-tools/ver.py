import sys,re;fn=sys.argv[1];src=sys.argv[2] if len(sys.argv)>2 else 'song16.wav';only=sys.argv[3] if len(sys.argv)>3 else ''
sys.argv=['x',src];exec(open('tb.py').read().split("if __name__")[0])
for li,raw in enumerate(open(fn,encoding='utf8')):
    if only and str(li) not in only.split(','): continue
    for p in raw.strip().split('|'):
        p=p.strip()
        if not p: continue
        w,t=p.rsplit(' ',1);t=float(t)
        if only or w.startswith('*'):
            print(f'L{li:<2} {t:6.2f} {w.lstrip("*"):14s} -> {run(t-0.03,t+0.7)}',flush=True)
