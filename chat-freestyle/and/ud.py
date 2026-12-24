"""pakker de 96 faerdige ande-udklip ud: faerdig/*.webp -> pak/*.npy (tre lyslag i roden og en kant, 460 x 460 x 10).
Saa skal Blender ikke koere (35 minutter). `python3 ud.py ind` pakker den anden vej, hvis udklippene bliver lavet om."""
import cv2,numpy as np,glob,os,sys
from concurrent.futures import ThreadPoolExecutor as T
os.chdir(os.path.dirname(os.path.abspath(__file__)));Q=[cv2.IMWRITE_WEBP_QUALITY,94]
def ind(f):
    a=np.load(f);n=os.path.basename(f)[:-4];al=a[...,9]                       # 2 x 2: dagslys, glans, kold kant, kanten
    cv2.imwrite(f'faerdig/{n}.webp',np.vstack([np.hstack([a[...,0:3],a[...,3:6]]),np.hstack([a[...,6:9],np.dstack([al]*3)])]),Q)
def ud(f):
    I=cv2.imread(f);h=I.shape[0]//2;np.save('pak/'+os.path.basename(f)[:-5]+'.npy',np.dstack([I[:h,:h],I[:h,h:],I[h:,:h],I[h:,h:,1:2]]))
if __name__=='__main__':
    inn=sys.argv[1:]==['ind'];F=sorted(glob.glob('pak/*.npy' if inn else 'faerdig/*.webp'));os.makedirs('faerdig' if inn else 'pak',exist_ok=True)
    with T(4) as p: list(p.map(ind if inn else ud,F))
    print(len(F),'udklip')
