"""skoven (Poly Haven, CC0) -> tekstur med 3 lag: albedo (kvadratrod), himmelmaske, sky-lysstyrke. Taet paa kameraet = lysere, saa lampelys falder rigtigt"""
import cv2,numpy as np
h=np.load('../ph/skov8k.npy').astype(np.float32);L=h[...,0]*.0722+h[...,1]*.7152+h[...,2]*.2126;H,W=L.shape
# himlens lokale lysstyrke: maksimum i store felter, saa sloeret
s=cv2.resize(L,(W//16,H//16),interpolation=cv2.INTER_AREA);p=16;s=np.concatenate([s[:,-p:],s,s[:,:p]],1);s=cv2.dilate(s,np.ones((15,15)));s=cv2.GaussianBlur(s,(0,0),9)[:,p:-p];v0=int(.47*s.shape[0]);s[v0:]=s[v0];S=np.clip(cv2.resize(s,(W,H),interpolation=cv2.INTER_LINEAR),1.15,2.3)
q=L/np.maximum(S,1e-3);m=np.clip((q-.13)/(.55-.13),0,1);m=m*m*(3-2*m);hz=H//2;ram=np.clip((hz+30-np.arange(H))/60.,0,1)[:,None];m*=ram
# den aegte lille aa i fotoet spejler ogsaa himlen
Z=np.zeros((1000,2000),np.uint8);cv2.fillPoly(Z,[np.array([(1462,555),(1510,552),(1530,610),(1580,632),(1660,632),(1775,592),(1790,600),(1700,660),(1600,682),(1500,676),(1448,640)])],255);Z=cv2.resize(cv2.GaussianBlur(Z,(0,0),3),(W,H))/255.;m=np.maximum(m,Z*np.clip((L-.25)/.7,0,1)*.6)
# taet paa: traestammer som polygoner i et 2000x1000 billede
D=np.full((1000,2000),.42,np.float32)
def pol(p,k): cv2.fillPoly(D,[np.array(p,np.int32)],k)
D[500:]=1.
D[:]=.42+(D-.42)*np.clip((np.arange(1000)-486)/60.,0,1)[:,None]
pol([(1470,60),(1445,180),(1425,250),(1412,330),(1405,420),(1395,520),(1370,600),(1325,650),(1330,695),(1420,705),(1500,692),(1450,600),(1452,500),(1453,400),(1453,300),(1462,200),(1500,60)],2.0)
pol([(400,30),(470,100),(462,160),(462,250),(460,330),(452,420),(430,500),(385,560),(420,595),(480,575),(545,500),(522,420),(514,330),(514,220),(528,130),(600,40)],1.9)
pol([(1000,60),(945,130),(928,200),(912,300),(898,400),(876,490),(915,508),(932,420),(939,320),(950,220),(970,150),(1030,80)],1.5)
pol([(1700,165),(1757,210),(1776,280),(1781,400),(1782,520),(1770,612),(1812,604),(1808,500),(1803,400),(1799,280),(1784,208)],1.7)
pol([(1168,374),(1258,374),(1256,528),(1170,528)],1.05)
pol([(180,105),(238,200),(262,280),(272,380),(284,492),(304,492),(293,380),(283,280),(258,200)],1.3);pol([(0,280),(8,280),(24,400),(28,546),(0,550)],1.3)
D=cv2.GaussianBlur(D,(0,0),2.2);D=cv2.resize(D,(W,H),interpolation=cv2.INTER_LINEAR)
a=np.clip(L/.30,0,1.3);kant=cv2.dilate(m.astype(np.float32),np.ones((7,7)))>.04;kant[hz+20:]=False;er=cv2.erode(a.astype(np.float32),np.ones((5,5)));er=cv2.GaussianBlur(er,(0,0),1.2);a=np.where(kant,np.minimum(a,er*1.15),a)
lo=cv2.GaussianBlur(cv2.resize(a.astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),10);lo=cv2.resize(lo,(W,H));a=np.clip(lo+(a-lo)*1.45,0,1.3)
a=np.clip(a*D/2.0*(1-np.clip(m*1.1,0,1)),0,1)
sk=np.clip(L/np.maximum(S,1e-3),0,1.6)/1.6;sk=np.where(m>.5,sk,.5);b=cv2.GaussianBlur(cv2.resize(np.where(m>.5,sk,0).astype(np.float32),(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),6);w=cv2.GaussianBlur(cv2.resize((m>.5).astype(np.float32),(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),6);b=cv2.resize(b/np.maximum(w,1e-3),(W,H));sk=np.where(w.max()*0+m>.6,sk,b)
T=np.dstack([np.sqrt(a)*255,m*255,np.clip(sk,0,1)*255]).round().clip(0,255).astype(np.uint8);np.save('skov.npy',T)
k=cv2.resize(T,(2000,1000),interpolation=cv2.INTER_AREA);print(T.shape,T.reshape(-1,3).mean(0).round(1))
