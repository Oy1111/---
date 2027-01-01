"""lyden til det sømløse loop: 24 takter, sømmen lagt sammen over 35 ms, og halen af det sidste ord ligger hen over begyndelsen"""
import numpy as np, subprocess, sys
D=sys.argv[1]; START=28.518; N=1711; sr=44100
def ind(p): r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
m,v=ind(f'{D}/mix.wav'),ind(f'{D}/vocals.wav'); a=int(round(START*sr)); n=int(round(N/30*sr)); A=m[a:a+n].copy(); k=int(.035*sr); w=np.linspace(0,1,k)[:,None]
A[:k]=A[:k]*np.sin(w*np.pi/2)+m[a+n:a+n+k]*np.cos(w*np.pi/2)
h=int(1.6*sr); hale=v[a+n:a+n+h].copy(); env=np.ones(h); env[:k]=np.sin(np.linspace(0,np.pi/2,k)); ned=np.linspace(1,0,h)**1.6; A[:h]+=hale*(env*ned)[:,None]*.8
print('spids',round(abs(A).max(),3),'hale rms',round(float(np.sqrt((hale[:sr//2]**2).mean())),4),'mix rms',round(float(np.sqrt((A**2).mean())),4))
if abs(A).max()>.985: A*=.985/abs(A).max()
A.astype(np.float32).tofile(f'{D}/loop.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar','44100','-i',f'{D}/loop.f32','-c:a','pcm_s16le',f'{D}/loop.wav'])
d=np.abs(np.diff(np.concatenate([A[-2000:],A[:2000]]),axis=0)).max(1); print('spring i sømmen',round(float(d[1999]),4),'største nær ved',round(float(d.max()),4))
