"""python3 sek.py ud.png bredde kolonner t1 t2 ... : hurtigt ark af enkelte tider (to processer paa en gang bruges ved at kalde den to gange)"""
from samlet import *
ud,b,k=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=[float(q) for q in sys.argv[4:]];o=[];h=b*16//9
for t in T:
    i=int(round(t*30));d=cv2.resize(u8(billede(i%N)),(b,h),interpolation=cv2.INTER_AREA).copy();cv2.putText(d,'%.2f'%(i/30),(5,14),0,.42,(255,255,0),1);o.append(d)
while len(o)%k: o.append(np.zeros((h,b,3),np.uint8))
cv2.imwrite(ud,np.vstack([np.hstack(o[i:i+k]) for i in range(0,len(o),k)])[:,:,::-1])
