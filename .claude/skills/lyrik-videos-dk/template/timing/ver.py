import sys, json, re
_a=sys.argv[1:];sys.argv=['x']
exec(open('/tmp/claude-0/s/123556048734/scratchpad/tools/wh.py').read().split("if __name__")[0])
src=open('/home/user/---/for-livet/timing.js').read()
S0=float(re.search(r'S0=([\d.]+)',src).group(1))
L=json.loads(re.search(r'const LINES=(\[.*\]);',src).group(1))
START=int(_a[0]) if _a else 0
for li,l in enumerate(L):
    if li<START: continue
    for k,(w,t,f) in enumerate(l['w']):
        if f&1 or k==0:
            a=t+S0
            print(f"L{li:02d} {w:14s} {a:6.2f} | {dec(a-.03,a+.7):28s} | -0.15: {dec(a-.18,a+.55):22s} | +0.15: {dec(a+.12,a+.85)}",flush=True)
