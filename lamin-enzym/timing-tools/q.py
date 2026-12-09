import sys; sys.argv=['x','voc16.wav']
exec(open('asr.py').read().split("if __name__")[0])
for a,b in [(37.8,40.3),(38.6,40.2),(38.8,39.9),(39.0,40.0),(39.2,40.1),(39.3,39.9)]:
    print(a,b,'|',dec_(a,b),flush=True)
sys.argv=['x','song16.wav']
y,sr=sf.read('song16.wav'); y=y.astype(np.float32)
for a,b in [(37.8,40.3),(38.8,39.9),(39.2,40.1)]:
    print('MIX',a,b,'|',dec_(a,b),flush=True)
