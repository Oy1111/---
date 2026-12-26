"""kontaktark: python3 ark.py ud.jpg 'mappe/s_*.png' pr_række [bredde]"""
import cv2,sys,glob,numpy as np
F=sorted(glob.glob(sys.argv[2])); n=int(sys.argv[3]); b=int(sys.argv[4]) if len(sys.argv)>4 else 360; R=[]
for f in F: I=cv2.imread(f); I=cv2.resize(I,(b,int(b*16/9)),interpolation=cv2.INTER_AREA); cv2.putText(I,f[-10:-4],(6,20),0,.55,(80,255,255),2); R.append(I)
while len(R)%n: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]))
