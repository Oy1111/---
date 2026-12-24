"""python3 kig.py UD.jpg KOL BREDDE t1 t2 ... | python3 kig.py UD.jpg KOL BREDDE --fra A --til B --trin S      billeder fra de faerdige bidder"""
import sys,subprocess,os,cv2,numpy as np
R=os.path.dirname(os.path.abspath(__file__));N=1654
def bil(i):
    i%=N;j=next(q for q in range(24) if N*q//24<=i<N*(q+1)//24);f=f'{R}/ud/del{j:02d}.mp4'
    if not os.path.exists(f): return None
    k=i-N*j//24;q=subprocess.run(['ffmpeg','-v','error','-ss','%.4f'%(max(0,k/30-.001)),'-i',f,'-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(q,np.uint8).reshape(1920,1080,3) if len(q)==1080*1920*3 else None
if __name__=='__main__':
    ud,kol,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);a=sys.argv[4:]
    if a[0]=='--fra': f,t,s=float(a[1]),float(a[3]),float(a[5]);T=list(np.arange(f,t-1e-6,s))
    else: T=[float(q) for q in a]
    U=[]
    for t in T:
        I=bil(int(round(t*30)));h=b*16//9
        J=np.zeros((h,b,3),np.uint8) if I is None else cv2.resize(I,(b,h),interpolation=cv2.INTER_AREA);cv2.putText(J,'%.2f'%t,(6,h-8),0,.5,(0,0,0),3);cv2.putText(J,'%.2f'%t,(6,h-8),0,.5,(80,220,255),1);U.append(J)
    while len(U)%kol: U.append(np.zeros_like(U[0]))
    cv2.imwrite(ud,np.vstack([np.hstack(U[i:i+kol]) for i in range(0,len(U),kol)]),[1,88])
