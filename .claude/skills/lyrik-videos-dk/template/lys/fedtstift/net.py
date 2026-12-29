import cv2,numpy as np,sys
A=[]
for n in sys.argv[2:]:
    a=cv2.imread(f'pl/{n}.png'); a=np.clip(a*1.25,0,255).astype(np.uint8)
    for k in range(100,2400,100): cv2.line(a,(0,k),(1350,k),(0,160,220) if k%500 else (60,60,255),1)
    for k in range(100,1350,100): cv2.line(a,(k,0),(k,2400),(0,160,220) if k%500 else (60,60,255),1)
    a=cv2.resize(a,(495,880),interpolation=3)
    for k in range(200,2400,200): cv2.putText(a,str(k),(0,int(k*880/2400)+4),0,.36,(80,255,120),1)
    for k in range(200,1350,200): cv2.putText(a,str(k),(int(k*495/1350)-10,10),0,.34,(80,255,120),1)
    A.append(a)
cv2.imwrite(sys.argv[1],np.hstack(A))
