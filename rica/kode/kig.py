"""python3 kig.py ud.jpg kolonner bredde 1.2 3.4 9.2-10.4:3 ... : billeder fra de faerdige bidder (fra-til:trin i billeder)"""
import sys,os,cv2,numpy as np,collections
UD=os.path.join(os.environ.get('RICA',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')),'ud'); N,K=1650,24; kol,br=int(sys.argv[2]),int(sys.argv[3]); F=[]
for q in sys.argv[4:]:
    if '-' in q: a,r=q.split('-'); b,s=(r.split(':')+['1'])[:2]; F+=list(range(round(float(a)*30),round(float(b)*30)+1,int(s)))
    else: F.append(round(float(q)*30))
D=collections.defaultdict(list); [D[next(j for j in range(K) if N*j//K<=f%N<N*(j+1)//K)].append(f%N) for f in F]; B={}
for j,L in D.items():
    p='%s/del%02d.mp4'%(UD,j)
    if not os.path.exists(p): continue
    v=cv2.VideoCapture(p); i=N*j//K; L=set(L)
    while v.grab():
        if i in L: im=cv2.resize(v.retrieve()[1],(br,br*16//9),interpolation=cv2.INTER_AREA); cv2.putText(im,'%.2f'%(i/30),(4,14),0,.42,(0,0,0),3); cv2.putText(im,'%.2f'%(i/30),(4,14),0,.42,(0,255,255),1); B[i]=im
        i+=1
O=[B.get(f%N,np.zeros((br*16//9,br,3),np.uint8)) for f in F]; O+=[np.zeros_like(O[0])]*(-len(O)%kol); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(O[i:i+kol]) for i in range(0,len(O),kol)]),[1,88])
