import sys; sys.argv=['x','song16.wav']
exec(open('asr.py').read().split("if __name__")[0])
for a in [8.5,8.7,8.8,8.9,9.0,9.1]:
    print(a, dec_(a,a+0.8), '|', dec_(a,a+1.6), flush=True)
