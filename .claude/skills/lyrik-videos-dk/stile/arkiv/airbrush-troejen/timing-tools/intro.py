import sys; sys.argv=['x','intro16.wav']
exec(open('asr.py').read().split("if __name__")[0])
for a,b in [(0,9.4),(0,3),(2,5),(4,7),(6,9.4),(0,5),(4.5,9.4)]:
    print(a,b, dec_(a,b),flush=True)
