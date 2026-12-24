"""python3 enkelt.py: leder efter enkelte billeder, der ikke hoerer til (som det paa 54,87 s): billedet ligger langt fra baade det foer og det efter, mens de to ligner hinanden. Finder ogsaa sorte huller mellem to lyse billeder"""
import subprocess,os,numpy as np,concurrent.futures as cf
R=os.path.dirname(os.path.abspath(__file__))+'/ud'
def les(j): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f'{R}/del{j:02d}.mp4','-vf','scale=108:192:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,192,108,3).astype(np.int16)
with cf.ThreadPoolExecutor(4) as P: V=np.concatenate(list(P.map(les,range(24))))
n=len(V);print(n,'billeder')
A=np.array([np.abs(V[(i+1)%n]-V[i]).mean() for i in range(n)])          # i -> i+1
B=np.array([np.abs(V[(i+1)%n]-V[i-1]).mean() for i in range(n)])        # hen over i
q=np.minimum(A,np.roll(A,1))/(B+.6)
o=np.argsort(-q)[:14]
for i in o: print(i,'%.3f s'%(i/30),'forrige %.1f naeste %.1f hen over %.1f  forhold %.2f'%(A[i-1],A[i],B[i],q[i]))
L=V.mean((1,2,3));H=[(min(max(L[(i-k)%n] for k in range(1,7)),max(L[(i+k)%n] for k in range(1,7)))-L[i],i) for i in range(n) if L[i]<=min(L[i-1],L[(i+1)%n])]
print('sorte huller (moerkt billede mellem to lyse; over 55 blinker det):',[('%.2f s'%(i/30),round(d)) for d,i in sorted(H,reverse=True)[:8]])
print('loop: sidste -> foerste %.2f, snit %.2f, stoerste %.1f ved %d'%(A[-1],A.mean(),A.max(),A.argmax()))
