"""lysstyrke pr. billede (blink), sorte/frosne billeder, loop-overgang og lyd mod billede"""
import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]); L=[];P=None;D=[];F=[]
while 1:
    ok,I=c.read()
    if not ok: break
    g=cv2.resize(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),(54,96),interpolation=cv2.INTER_AREA).astype(np.float32); L.append(((g/255)**2.2).mean())
    if P is not None: D.append(np.abs(g-P).mean())
    P=g
    if len(F)==0: F.append(g)
    sidst=g
L=np.array(L); print(len(L),'billeder. mørkeste %.3f lyseste %.3f'%(L.min(),L.max()),'mindste ændring %.2f'%min(D),'loop: sidste->første',round(float(np.abs(sidst-F[0]).mean()),1),'største ændring',round(max(D),1))
# blink: modsatte spring på mindst 10 %, WCAG
E=[];sidste=L[0];ret=0
for i in range(1,len(L)):
    d=L[i]-sidste
    if abs(d)>=.10 and min(L[i],sidste)<.8 and np.sign(d)!=ret: E.append(i);ret=np.sign(d);sidste=L[i]
    elif np.sign(d)==ret or ret==0: sidste=L[i] if np.sign(d)==ret else sidste
m=max(sum(1 for e in E if a<=e<a+30) for a in range(len(L))); print('spring ved billede',E,'flest i ét sekund:',m,'= ca.',m/2,'blink')
