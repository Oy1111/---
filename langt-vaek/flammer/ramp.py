# farver flamme-sprites om til filmens ild-rampe: python3 ramp.py ild ild2
import cv2,numpy as np,glob,os,sys
src,dst=sys.argv[1:3];os.makedirs(dst,exist_ok=True)
pos=[0,.22,.5,.8,1];R=np.array([(40,6,6),(120,20,14),(214,62,20),(255,158,56),(255,240,206)],np.float32)
for f in glob.glob(src+'/*.png'):
    a=cv2.imread(f,-1).astype(np.float32)/255;A=a[...,3];l=(a[...,2]*.45+a[...,1]*.45+a[...,0]*.10)*np.clip(A*1.4,0,1)
    o=np.dstack([np.interp(l,pos,R[:,c]) for c in (2,1,0)]+[np.clip(A*1.1,0,1)*255*np.clip(l/.18,0,1)])
    cv2.imwrite(dst+'/'+os.path.basename(f),o.astype(np.uint8))
