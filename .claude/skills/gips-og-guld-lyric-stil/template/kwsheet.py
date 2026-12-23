import cv2,sys,numpy as np
out=sys.argv[1]; rows=[]
for a in sys.argv[2:]:
    nm,fr=a.split('/'); ims=[]
    for f in fr.split(','):
        q=cv2.imread(f'kw/{nm}/{f}.png',-1)
        if q is None: continue
        bg=np.full(q.shape[:2]+(3,),205 if nm.endswith('dark') or nm.endswith('gold') else 62,np.float32); al=q[...,3:]/255.; ims.append((q[...,:3]*al+bg*(1-al)).astype(np.uint8))
    h=min(i.shape[0] for i in ims); rows.append(cv2.hconcat([cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h)) for i in ims]))
W=max(r.shape[1] for r in rows); rows=[cv2.copyMakeBorder(r,0,6,0,W-r.shape[1],cv2.BORDER_CONSTANT) for r in rows]; o=cv2.vconcat(rows); s=min(1,2000/W); cv2.imwrite(out,cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA))
