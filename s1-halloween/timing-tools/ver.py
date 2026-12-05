import sys,re;sys.argv=['x','/tmp/claude-0/s/472245137905/scratchpad/h/mix16.wav'];exec(open('/tmp/claude-0/s/472245137905/scratchpad/h/tb.py').read().split("if __name__")[0])
for raw in open('words.txt',encoding='utf8'):
    raw=re.sub(r'^\{\w+\}','',raw.strip())
    for p in raw.split('|'):
        p=p.strip()
        if p.startswith('/'): p=p[1:].strip()
        if not p: continue
        w,t=p.rsplit(' ',1);t=float(t)
        print(f'{t:6.2f} {w.lstrip("*~"):12s} -> {run(t-0.03,t+0.7)}',flush=True)
