import cv2,sys,numpy as np,concurrent.futures as cf,glob,os
def en(n,k=6,h=330):
    c=cv2.VideoCapture(f'film/raa/{n}.mp4');N=int(c.get(7));fps=c.get(5);A=[]
    for i in range(k):
        c.set(1,int((i+.5)*N/k)); ok,I=c.read()
        if not ok: I=np.zeros((h,h*9//16,3),np.uint8)
        H,W=I.shape[:2]; 
        b=min(W,int(H*9/16)*(1 if W<=H else 1)); x=(W-b)//2; I=cv2.resize(I[:,x:x+b],(h*9//16,h),interpolation=cv2.INTER_AREA); A.append(I)
    R=np.hstack(A); cv2.putText(R,f'{n} {N/fps:.0f}s {W}x{H} {fps:.0f}',(4,14),0,.45,(80,255,255),1); return R
ud,*n=sys.argv[1:]
with cf.ThreadPoolExecutor(4) as e: R=list(e.map(en,n))
if len(R)%2: R.append(np.zeros_like(R[0]))
cv2.imwrite(ud,np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),[1,88])
