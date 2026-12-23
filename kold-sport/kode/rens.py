"""fjerner coverets paatrykte titel, logo og label fra et udklip (personen roeres ikke): python3 rens.py ind.png ud.png graense x0,y0,x1,y1 ...
Felterne er maalt i et billede paa 2000x2000 og skaleres selv. Lyse pixels i feltet erstattes med stoffet rundt om plus lidt korn."""
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1],-1);G=int(sys.argv[3]);rng=np.random.default_rng(1);S=a.shape[1]/2000
for b in sys.argv[4:]:
    x0,y0,x1,y1=(int(round(int(q)*S)) for q in b.split(','));p=int(60*S);X0,Y0,X1,Y1=max(0,x0-p),max(0,y0-p),min(a.shape[1],x1+p),min(a.shape[0],y1+p);r=a[Y0:Y1,X0:X1,:3].astype(np.float32);i=np.zeros(r.shape[:2],np.uint8);i[y0-Y0:y1-Y0,x0-X0:x1-X0]=1;k=int(15*S)|1
    m=cv2.dilate(((r.min(2)>G)&(i>0)).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)));ok=((1-m)*(a[Y0:Y1,X0:X1,3]>200)).astype(np.float32);f=cv2.GaussianBlur(r*ok[...,None],(0,0),14*S)/np.maximum(cv2.GaussianBlur(ok,(0,0),14*S),1e-4)[...,None]
    h=r-cv2.GaussianBlur(r,(0,0),5*S);sd=float(np.median(np.abs(h[ok>0]))*1.48);n=cv2.GaussianBlur(rng.normal(0,1,m.shape).astype(np.float32),(0,0),.9);n*=sd/n.std();ms=cv2.GaussianBlur(m.astype(np.float32),(0,0),2*S)[...,None];a[Y0:Y1,X0:X1,:3]=np.clip(r*(1-ms)+(f+n[...,None])*ms,0,255).astype(np.uint8);print(b,'maske %.3f korn %.1f'%(m.mean(),sd))
cv2.imwrite(sys.argv[2],a)
