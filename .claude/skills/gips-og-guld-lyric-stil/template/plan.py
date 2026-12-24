import cv2,sys,os,numpy as np
# plan.py UD KOL t1 t2 ...  : små frames (render først, ellers still) med tekstzone-linjer hver 10 %
out,cols=sys.argv[1],int(sys.argv[2]); T=[float(x) for x in sys.argv[3:]]; ims=[]
def find(t):
    q=f'test/s_{t:05.2f}.jpg'
    if os.environ.get('STILL') and os.path.exists(q): return q,t
    f=round(t*24)
    for g in (f,f+1,f-1,f+2,f-2):
        for d in('block','stage','final'):
            p=f'fr/{d}/{g:05d}.jpg'
            if os.path.exists(p): return p,g/24
    p=f'test/s_{t:05.2f}.jpg'
    return (p,t) if os.path.exists(p) else (None,t)
for t in T:
    p,tt=find(t); im=cv2.imread(p) if p else np.zeros((1280,720,3),np.uint8); im=cv2.resize(im,(252,448),interpolation=cv2.INTER_AREA)
    for k in range(1,10): cv2.line(im,(0,int(448*k/10)),(8 if k%5 else 20,int(448*k/10)),(0,0,255),1)
    cv2.putText(im,f'{tt:.2f}'+('' if p and 'fr/' in p else ' s'),(6,440),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,220,255),1,cv2.LINE_AA); ims.append(im)
while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,cv2.vconcat([cv2.hconcat(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,88])
