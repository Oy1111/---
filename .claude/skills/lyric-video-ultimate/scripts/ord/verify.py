import sys,json; sys.argv=['x','song16.wav']
exec(open('asr.py').read().split("if __name__")[0])
W=json.load(open('words.json'))
keys=sys.stdin.read().split()
seen=set()
for i,(w,t,li) in enumerate(W):
    k=w.strip('*!_",.?–').lower()
    if k in keys and (k,li) not in seen:
        seen.add((k,li)); print(f'{t:6.2f} {w:<16} | {dec_(t-0.03,t+0.7)}',flush=True)
