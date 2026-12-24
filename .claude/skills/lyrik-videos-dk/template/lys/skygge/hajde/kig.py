"""kontaktark af de renderede bidder i ud/: HAJDE=projektmappen python3 kig.py NAVN start slut skridt [kolonner] -> st/NAVN.jpg"""
import sys,cv2,numpy as np
n,a,b,s=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);kol=int(sys.argv[5]) if len(sys.argv)>5 else 10
import os;os.chdir(os.environ.get('HAJDE',os.path.dirname(os.path.dirname(os.path.abspath(__file__)))));os.makedirs('st',exist_ok=True);gr=[1640*i//24 for i in range(25)];B=[];cap=None;cur=-1;pos=0
for f in [int(round(q*30)) for q in np.arange(a,b,s)]:
    j=max(i for i in range(24) if gr[i]<=f)
    if j!=cur: cap=cv2.VideoCapture('ud/del%02d.mp4'%j);cur=j;pos=gr[j]
    ok=True
    while pos<=f and ok: ok,I=cap.read();pos+=1
    if not ok: break
    B.append(cv2.putText(cv2.resize(I,(324,576),interpolation=cv2.INTER_AREA),'%.2f'%(f/30),(6,566),0,.55,(0,0,255),2))
while len(B)%kol: B.append(np.zeros_like(B[0]))
cv2.imwrite('st/%s.jpg'%n,np.vstack([np.hstack(B[i:i+kol]) for i in range(0,len(B),kol)]),[1,88])
