import sys; sys.argv=['x','voc16.wav']
exec(open('asr.py').read().split("if __name__")[0])
keys=set(sys.argv_keys) if False else None
for line in open('words_manual.txt',encoding='utf8'):
    if line.startswith('#') or not line.strip(): continue
    li,rest=line.split(':',1)
    for tok in rest.split():
        w,t=tok.rsplit('@',1); t=float(t)
        if int(li)<6: continue
        if len(w.strip(",.'–"))<4: continue
        print(f"{li:>2} {t:6.2f} {w:<12} | {dec_(t-0.03,t+0.7)}",flush=True)
