import cv2,sys,glob,os,numpy as np
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ps=sys.argv[4:] or sorted(glob.glob('cp/*.jpg')); I=[]
for p in ps:
    i=cv2.resize(cv2.imread(p),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(i,os.path.basename(p)[:-4],(6,i.shape[0]-8),cv2.FONT_HERSHEY_SIMPLEX,.45,(0,220,255),1,cv2.LINE_AA); I.append(i)
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite(o,cv2.vconcat([cv2.hconcat(I[k:k+c]) for k in range(0,len(I),c)]),[1,90])
