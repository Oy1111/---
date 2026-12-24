import sys;SPECS=sys.argv[1:];sys.argv=['x','voc16.wav'];exec(open('tb.py').read().split("if __name__")[0])
OFF=13.0
import numpy as np
for spec in SPECS:
    t=float(spec)
    for c in np.arange(t-0.24,t+0.25,0.08):
        print(f'{c:7.2f} | {run(c-OFF,c+0.55-OFF)}',flush=True)
    print('---')
