"""lyd.py SANG.mp3 INSTRUMENTAL.wav – lydklip der looper: sangen 96,0–151,5 s = 55,5 s = 148 slag ved 160 bpm.
Instrumentalsporet bruges de første 0,9 s og i halen, så nabolinjernes ord ikke høres. Halen er takten lige FØR klippets start, så sidste sample går direkte over i den første."""
import subprocess,numpy as np,wave,sys
SR=44100; S0=96.0; T=55.5; A0=80.0; P0=.375; SP=54.79    # SP: lilletrommen, hvor musikken lige FØR klippets start tager over
def dec(p,ss,d): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
n=round(T*SR); full=dec(sys.argv[1],0,160); x=full[int(S0*SR):int(S0*SR)+n]; acc=dec(sys.argv[2],0,80)
# ret stemmens forskydning ind mod originalen
a=full[int(100*SR):int(104*SR)].mean(1); best=None; mixd=acc
for lag in range(-2600,2601,1):
    b=mixd[int(20*SR)+lag:int(24*SR)+lag:16].mean(1); q=a[::16][:len(b)]; c=float((q*b).sum()/np.sqrt((q*q).sum()*(b*b).sum()))
    if best is None or c>best[0]: best=(c,lag)
print('korrelation',round(best[0],3),'forskydning',best[1],'samples'); lag=best[1]; o=int((S0-A0)*SR)+lag; t=np.arange(n)/SR
def s(u): u=np.clip(u,0,1); return u*u*(3-2*u)
y=acc[o:o+n]; hale=acc[np.clip(np.arange(o-n,o),0,None)]     # hale[i] = musikken der fører op til klippets start
w=s((t-.80)/.14); m=x*w[:,None]+y*(1-w[:,None]); c=s((t-(SP-.060))/.040)[:,None]; m=m*(1-c)+hale*c
pk=np.abs(m).max(); m*=min(1,.90/pk); print('peak',round(float(pk),3),'længde',n/SR,'spring ved loop',np.abs(m[0]-m[-1]).round(4),'typisk spring',float(np.abs(np.diff(m[:SR,0])).mean().round(4)))
def skriv(p,m):
    with wave.open(p,'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(m,-1,1)*32767).astype(np.int16).tobytes())
skriv('lyd.wav',m); skriv('test/looptest.wav',np.concatenate([m[-6*SR:],m[:6*SR]]))
