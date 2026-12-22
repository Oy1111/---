import sys;sys.path.insert(0,'.')
from post import *
import glob
d,a,b,st,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];n=int(sys.argv[6])
fs=[f for f in sorted(glob.glob(d+'/*.exr')) if 'tmp' not in f and a<=int(f[-9:-4])<b];ims=[]
for f in fs[::st]:
    i=int(f[-9:-4]);rgb,z=load(f);im=(grade(rgb,z,i/30)[...,::-1]*255).astype(np.uint8);im=cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{i/30:.2f}',(4,16),0,.5,(255,255,255),1);ims.append(im)
while len(ims)%n: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]));print(len(fs))
