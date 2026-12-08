import sys,re;sys.argv=['x','/tmp/beko/a16.wav'];exec(open('/tmp/beko/tb.py').read().split("if __name__")[0])
for raw in open('words_wl.txt',encoding='utf8'):
    raw=re.sub(r'^\{\w+\}','',raw.strip())
    if not raw or raw.startswith('#'):continue
    for p in raw.split('|'):
        p=p.strip()
        if p=='/' :continue
        w,t=p.rsplit(' ',1);t=float(t)
        if w.startswith('*'): print(f'{t:6.2f} {w:16} -> {run(t-0.03,t+0.7)}',flush=True)
