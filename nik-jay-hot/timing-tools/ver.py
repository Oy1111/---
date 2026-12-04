import sys,re,json;sys.argv=['x','a16.wav'];exec(open('tb.py').read().split("if __name__")[0])
rows=[]
for raw in open('words_hot.txt',encoding='utf8'):
    if raw.startswith('#') or not raw.strip(): continue
    raw=re.sub(r'^\{\w+\}','',raw.strip())
    for part in raw.split('|'):
        part=part.strip()
        if part=='/' : continue
        w,t=part.rsplit(' ',1);t=float(t)
        print(f'{t:6.2f} {w:15s} -> {run(t-0.03,t+0.7)}',flush=True)
