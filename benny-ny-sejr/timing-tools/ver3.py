import sys,json;sys.argv=['x','a16.wav'];exec(open('tb.py').read().split("if __name__")[0])
for li,w,t in json.load(open('keys.json')):
    print(f'{li:2d} {t:6.2f} {w:14s} -> {run(t-0.03,t+0.7)}',flush=True)
