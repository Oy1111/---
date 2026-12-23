"""looptjek.py VIDEO.mp4 [STRIMMEL.jpg] – looper den færdige fil? Sammenligner overgangen sidste→første billede med almindelige naboer, og måler lydens spring ved loopet"""
import sys,subprocess,cv2,numpy as np
V=sys.argv[1]; v=cv2.VideoCapture(V); fps=v.get(5); N=int(v.get(7)); T=N/fps; k=max(4,round(fps/3)); S={}; f=0
while v.grab():
    if f<k or f>=N-k: S[f]=v.retrieve()[1]
    f+=1
if f!=N: sys.exit(f'filen siger {N} billeder, men {f} kan læses')
g=lambda i: cv2.GaussianBlur(cv2.resize(S[i%N],(270,480),interpolation=cv2.INTER_AREA),(0,0),1.5).astype(np.float32); d=lambda i: float(np.abs(g(i)-g(i+1)).mean()); nb=[d(i) for i in list(range(N-4,N-1))+[0,1,2]]; l=d(N-1)
print(f'billede: {N} billeder, {T:.3f} s | sidste→første {l:.2f}, naboer {min(nb):.2f}-{max(nb):.2f} →','OK' if l<=max(nb)*1.35+.15 else 'HOPPER')
sr=44100; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-map','0:a:0','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2); n=round(T*sr)
if len(a)<n-2: sys.exit(f'lyden er {(n-len(a))/sr*1000:.0f} ms for kort: der bliver et hul ved loopet')
a=a[:n]; j=float(np.abs(a[0]-a[-1]).max()); q=np.abs(np.diff(np.concatenate([a[-2205:],a[:2205]]),axis=0)); r=lambda s: 20*np.log10(np.sqrt((s**2).mean())+1e-9)
print(f'lyd: spring {j:.3f}, største trin lige omkring {np.delete(q,2204,0).max():.3f} →','OK' if j<=np.delete(q,2204,0).max()*1.2+.01 else 'KLIK',f'| niveau før/efter {r(a[-sr:]):.1f}/{r(a[:sr]):.1f} dB | top {20*np.log10(np.abs(a).max()+1e-9):.1f} dB')
if len(sys.argv)>2: cv2.imwrite(sys.argv[2],cv2.hconcat([cv2.resize(S[i%N],(216,384),interpolation=cv2.INTER_AREA) for i in range(N-6,N+3)]),[1,92])
