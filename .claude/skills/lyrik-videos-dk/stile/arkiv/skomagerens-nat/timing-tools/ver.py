import sys,json
sys.argv=['x','vocals16.wav']
exec(open('asr.py').read().split("if __name__")[0])
L=[l for l in open('words_manual.txt',encoding='utf8') if l.strip() and not l.startswith('#')]
for li,l in enumerate(L):
    for part in l.split('|'):
        w,t=part.strip().rsplit(' ',1)
        if w.startswith('*'):
            t=float(t); print(f'L{li:<2} {t:6.2f} {w:<14} | {dec_(t-0.03,t+0.7)}',flush=True)
