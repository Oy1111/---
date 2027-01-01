# python3 strim.py ud.jpg trin start slut kolonner  -> billeder fra de faerdige dele, hvert trin'te
import cv2,numpy as np,sys
import os; S=os.environ.get('S',os.getcwd()+'/..')+'/'; ud,trin,a,b,k=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); N=1657; R=[]
G=[(i*N//12,(i+1)*N//12) for i in range(12)]; c=None; nu=-1
for f in range(int(a*30),int(b*30),trin):
    d=next(i for i,(p,q) in enumerate(G) if p<=f<q)
    if d!=nu: c=cv2.VideoCapture(S+f'r/dejlig_del/{d:02d}.mp4'); nu=d; pos=G[d][0]
    while pos<f: c.grab(); pos+=1
    ok,I=c.read(); pos+=1
    I=np.zeros((1920,1080,3),np.uint8) if not ok else I
    I=cv2.resize(I,(200,356),interpolation=cv2.INTER_AREA); cv2.putText(I,f'{f/30:.2f}',(4,14),0,.42,(0,255,255),1,16); R.append(I)
R+=[np.zeros_like(R[0])]*(-len(R)%k); cv2.imwrite(ud,np.vstack([np.hstack(R[i:i+k]) for i in range(0,len(R),k)]),[1,88])
