"""EXR -> npy: plade/NAVN.npy float16 (h,w,8): hoej, lav, himmel, dx, dy (fra pixel til straaets rod, px), hvor langt oppe paa straaet, straaets tilfaeldige tal, jord"""
import sys, numpy as np
from exr import laes
PXM=982.
for s in sys.argv[2:]:
    p=sys.argv[1]; Q={k:laes(f'plade/{p}_{s}_{k}.exr') for k in('hoej','lav','himmel','rod','info')}; h,w=Q['hoej'].shape[:2]; pr=PXM*w/1400
    y,x=np.mgrid[0:h,0:w].astype(np.float32); jord=(Q['rod'][...,0]<-.9)&(Q['rod'][...,1]<-.9)
    dx=Q['rod'][...,0]*pr-(x+.5); dy=(h-Q['rod'][...,1]*pr)-(y+.5); dx[jord]=0; dy[jord]=0; print(s,h,w,'afvig',np.abs(dx).max(),np.abs(dy).max(),'jord',jord.mean(),[round(float(Q[k][...,0].mean()),3) for k in('hoej','lav','himmel')])
    np.save(f'm/{s}.npy',np.stack([Q['hoej'][...,0],Q['lav'][...,0],Q['himmel'][...,0],dx,dy,Q['info'][...,0],Q['info'][...,1],jord],-1).astype(np.float16))
