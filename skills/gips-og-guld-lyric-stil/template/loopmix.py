"""loopmix.py – samler loopet: byens verden glider over i startens verden, mens ansigtet fylder billedet (samme kamera, kun lyset skifter). Skriver fr/final/01307–01331.jpg"""
import cv2,numpy as np,os,shutil
f32=np.float32; A,B='fr/loopA','fr/loopB'; os.makedirs('fr/final/v1',exist_ok=True)
for f in range(1307,1332):
    a,b=[cv2.imread(q) if os.path.exists(q) else None for q in(f'{A}/{f:05d}.jpg',f'{B}/{f:05d}.jpg')]; u=min(1,max(0,(f-1320.5)/5.)); u=u*u*(3-2*u)
    if a is None: u=1.
    if b is None: u=0.
    q=(a if u==0 else b if u==1 else np.clip(a.astype(f32)*(1-u)+b.astype(f32)*u+.5,0,255).astype(np.uint8))
    for k in('','w'):
        p=f'fr/final/{k}{f:05d}.jpg'
        if os.path.exists(p) and not os.path.exists(f'fr/final/v1/{k}{f:05d}.jpg'): shutil.move(p,'fr/final/v1/')
    cv2.imwrite(f'fr/final/{f:05d}.jpg',q,[1,97]); print(f,round(u,2),end=' | ')
print()
