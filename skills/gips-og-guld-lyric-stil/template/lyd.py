"""Lydklip: sangen 96,0–151,0 s. Instrumentalsporet bruges kun i de første 0,9 s og i den allersidste hale, så nabolinjernes ord ikke høres."""
import sys,subprocess,numpy as np,wave
SR=44100; MP=sys.argv[1]; ACC=sys.argv[2]   # sangen og instrumentalsporet (fra 80,0 s i sangen, fx lavet med spleeter)
def dec(p,ss,d): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
D=55.0; full=dec(MP,0,160); x=full[int(96.0*SR):int((96.0+D)*SR)]; acc=dec(ACC,0,75)
# ret stemmens forskydning ind mod originalen
a=full[int(100*SR):int(104*SR)].mean(1); best=None
for lag in range(-2600,2601,1):
    b=acc[int(20*SR)+lag:int(24*SR)+lag:16].mean(1); q=a[::16][:len(b)]; c=float((q*b).sum()/np.sqrt((q*q).sum()*(b*b).sum()))
    if best is None or c>best[0]: best=(c,lag)
print('korrelation',round(best[0],3),'forskydning',best[1],'samples'); lag=best[1]; y=acc[int(16.0*SR)+lag:int(16.0*SR)+lag+len(x)]; n=len(x); t=np.arange(n)/SR
def s(u): u=np.clip(u,0,1); return u*u*(3-2*u)
w=s((t-.80)/.14)*(1-s((t-54.42)/.12)); m=x*w[:,None]+y[:n]*(1-w[:,None]); m*=(s(t/.012)*(1-s((t-54.25)/.72))**1.0)[:,None]
pk=np.abs(m).max(); m*=min(1,.90/pk); print('peak',round(float(pk),3),'længde',n/SR)
q=(np.clip(m,-1,1)*32767).astype(np.int16)
with wave.open('lyd.wav','wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(q.tobytes())
for a0 in range(0,55,5): print(a0,round(20*np.log10(np.sqrt((m[a0*SR:(a0+5)*SR]**2).mean())+1e-9),1),end=' | ')
print()
