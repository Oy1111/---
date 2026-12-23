"""ordtjek.py VIDEO.mp4 – kontrol af den FÆRDIGE fil: billedet lige før og lige efter hvert nøgleord side om side i test/ordtjek.jpg"""
import cv2,numpy as np,os,sys
from words import L
v=cv2.VideoCapture(sys.argv[1]); fps=v.get(cv2.CAP_PROP_FPS); N=int(v.get(cv2.CAP_PROP_FRAME_COUNT)); K=[(tx,tw) for l in L for tx,tw,k in l if k=='K']
vil={}
for i,(tx,tw) in enumerate(K): vil.setdefault(max(0,int(np.floor(tw*fps-1.5))),[]).append((i,0)); vil.setdefault(min(N-1,int(np.ceil(tw*fps+2))),[]).append((i,1))
B={}; f=0
while v.grab():
    if f in vil:
        a=cv2.resize(v.retrieve()[1],(180,320),interpolation=cv2.INTER_AREA)[:200]
        for q in vil[f]: B[q]=a
    f+=1
I=[]
for i,(tx,tw) in enumerate(K):
    p=cv2.resize(cv2.hconcat([B[i,0],B[i,1]]),(300,166),interpolation=cv2.INTER_AREA); cv2.putText(p,f'{tx} {tw:.2f}',(3,160),0,.4,(0,220,255),1,cv2.LINE_AA); cv2.line(p,(150,0),(150,166),(0,0,255),1); I.append(p)
while len(I)%6: I.append(I[0]*0)
os.makedirs('test',exist_ok=True); cv2.imwrite('test/ordtjek.jpg',cv2.vconcat([cv2.hconcat(I[k:k+6]) for k in range(0,len(I),6)]),[1,91]); print(len(K),'nøgleord,',f,'frames,',fps,'fps')
