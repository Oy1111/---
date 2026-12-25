# prøvebilleder i fire processer, fejl pr. billede: t.py ud.jpg kolonner bredde n1 n2 ...
import sys,os,traceback; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'eksempel')); from multiprocessing import Pool
def en(n):
    import cv2,film,numpy as np
    b=int(sys.argv[3])
    try: I=cv2.resize(film.billede(n%film.N),(b,b*16//9),interpolation=cv2.INTER_AREA)
    except Exception: print(n,traceback.format_exc().splitlines()[-3:],flush=True); I=np.zeros((b*16//9,b,3),'u1')
    cv2.putText(I,f'{n}',(4,b*16//9-6),0,.5,(80,255,255),1); return I
if __name__=='__main__':
    import cv2,numpy as np
    k=int(sys.argv[2]); n=[int(x) for x in sys.argv[4:]]
    with Pool(4) as p: A=p.map(en,n,chunksize=2)
    while len(A)%k: A.append(np.zeros_like(A[0]))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(A[i:i+k]) for i in range(0,len(A),k)]),[1,90])
