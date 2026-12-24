import sys; sys.argv=['x','song16.wav']
exec(open('asr.py').read().split("if __name__")[0])
a,b,w,st=map(float,sys.argv_ if False else [8,70,2.6,1.3])
x=a
while x<b:
    print(f'{x:6.2f}', dec_(x,x+w),flush=True); x+=st
