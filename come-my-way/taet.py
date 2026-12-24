"""python3 taet.py [hver=24]: regner hvert 24. billede om for sig selv og sammenligner med de faerdige bidder i ud/. Fire processer, ca. to minutter.
Finder fejl, der samler sig op fra billede til billede og derfor ikke kan ses paa enkelte stills (BOOM og POW blev braendt hvide paa den maade). Over 12 = se billedet i log/taet_NNNN.jpg"""
import os,subprocess,sys
R=os.path.dirname(os.path.abspath(__file__))
if len(sys.argv)<4:
    k=sys.argv[1] if len(sys.argv)>1 else "24";os.makedirs(R+'/log',exist_ok=True);E={**os.environ,'LYS_ROD':R,'OMP_NUM_THREADS':'1'}
    sys.exit(max(p.wait() for p in [subprocess.Popen([sys.executable,os.path.abspath(__file__),k,str(r),'x'],env=E,stderr=subprocess.DEVNULL) for r in range(4)]))
k,r=int(sys.argv[1]),int(sys.argv[2]);sys.argv=['x'];sys.path[:0]=[os.path.realpath(R+'/kode'),R]
from kig import bil
from tekst import *
cv2.setNumThreads(1);U=[]
for f in list(range(4,1654,k))[r::4]:
    J=bil(f)
    if J is None: continue
    I=(np.clip(film_(f/30),0,1)*255+.5).astype(np.uint8)[...,::-1];a,b=(cv2.blur(cv2.resize(q,(135,240),interpolation=cv2.INTER_AREA),(9,9)).astype(int) for q in(I,J));d=int(np.abs(a-b).max());U.append((d,f))
    if d>12: cv2.imwrite(f'{R}/log/taet_{f:04d}.jpg',np.hstack([cv2.resize(q,(360,640),interpolation=cv2.INTER_AREA) for q in(I,J)]))
print(f'del {r}: {len(U)} billeder, de stoerste forskelle (forskel, billede):',sorted(U,reverse=True)[:5],flush=True)
