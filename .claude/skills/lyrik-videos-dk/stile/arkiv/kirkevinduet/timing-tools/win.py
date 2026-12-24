import sys; sys.argv=['x','voc16.wav']
exec(open('asr.py').read().split("if __name__")[0])
import numpy as np
for a in np.arange(44.6,56.6,0.3):
    print(f'{a:5.1f}', dec_(a,a+1.8), flush=True)
