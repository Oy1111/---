"""python3 mand.py udklip.png ud.png [bredde] : giver et frit udklip (png med alfa) en ujaevn, hvid saksekant som paa et papirklip"""
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1],-1); M=a[...,3]; ys,xs=np.where(M>8); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; p=40; a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT); Q=(a[...,3]>127).astype(np.uint8)*255
D=cv2.dilate(Q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(37,37))); D[-p+4:]=0; c=max(cv2.findContours(D,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len); K=np.zeros_like(Q); cv2.fillPoly(K,[cv2.approxPolyDP(c,3.4,True)],255,cv2.LINE_AA)
i=cv2.GaussianBlur(cv2.erode(Q,np.ones((3,3),np.uint8)),(0,0),1.1).astype(np.float32)[...,None]/255; r=a[...,:3].astype(np.float32)*i+np.array([238,244,247],np.float32)*(1-i); g=np.dstack([r,K]).astype(np.uint8); b=int(sys.argv[3]) if len(sys.argv)>3 else g.shape[1]; cv2.imwrite(sys.argv[2],cv2.resize(g,(b,g.shape[0]*b//g.shape[1]),interpolation=cv2.INTER_AREA)); print(b,'bred')
