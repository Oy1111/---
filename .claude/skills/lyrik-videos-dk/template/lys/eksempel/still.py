"""prøvebilleder: python3 still.py s4 1.0 1.9 ...  -> LYS_ROD/st/s4.png (side om side) og st/s4_1.00.png"""
import sti,os,sys,time,importlib
S=sti.ROD;os.makedirs(S+'/bolge',exist_ok=True);os.makedirs(S+'/st',exist_ok=True)
import numpy as np,cv2
import lys
m=importlib.import_module(sys.argv[1]);T=[float(x) for x in sys.argv[2:] if not x.startswith('-')];ren='-ren' in sys.argv;t0=time.time();V=m.bag(S+'/bolge');print('bag',round(time.time()-t0,1));R=[]
for t in T:
    t0=time.time();I=m.billede(t,V,ren);R.append(I);print(t,'%.2f s'%(time.time()-t0),flush=True);lys.gem(I,f'{S}/st/{sys.argv[1]}_{t:.2f}.png')
k=.5 if len(R)>1 else 1;A=np.hstack([cv2.resize(I,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) for I in R]);lys.gem(A,f'{S}/st/{sys.argv[1]}.png')
