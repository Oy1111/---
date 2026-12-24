"""python3 ud.py arbejdsmappe: pakker de faerdige flammer (3 x 80 billeder) og de tre portraetter ud. Nye flammer: flammer/sim.py + ramp.py, nye portraetter: figurer/foto.py + portraet.py"""
import cv2,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/faerdig/';A=sys.argv[1]+'/'
for k in ('bred','hoej','hoej2'):
    os.makedirs(A+f'fire/{k}',exist_ok=True)
    for b in range(4):
        I=cv2.imread(H+f'{k}_{b}.webp',-1);h,w=I.shape[0]//4,I.shape[1]//5
        for i in range(20): r,s=divmod(i,5);cv2.imwrite(A+f'fire/{k}/f{b*20+i+1:03d}.png',I[r*h:r*h+h,s*w:s*w+w])
os.makedirs(A+'bl',exist_ok=True)
for n in ('foto_a','foto_b','portraet'): cv2.imwrite(A+f'bl/{n}.png',cv2.imread(H+n+'.webp'))
print('flammer og portraetter klar')
