import sys; sys.argv=['x','song16.wav']
exec(open('asr.py').read().split("if __name__")[0])
import numpy as np
for a,b,step,L in [(45.6,49.2,0.3,1.4),(50.9,54.9,0.3,1.4),(63.0,66.0,0.3,1.4),(23.4,24.6,0.2,1.2)]:
    x=a
    while x<b:
        print(f'{x:5.1f}-{x+L:5.1f} {dec_(x,x+L)}',flush=True); x+=step
