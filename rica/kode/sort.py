"""python3 sort.py bid ... : finder rent sorte flader i de faerdige bidder (ud/del##.mp4), fx et hjoerne, der ikke er daekket i en overgang. Koer 8 bidder i hver sin proces, saa tager det under 30 sekunder"""
import os,sys; os.environ.setdefault('OPENCV_FFMPEG_CAPTURE_OPTIONS','threads;1'); import cv2,numpy as np
ROD=os.environ.get('RICA',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); N=1650; BID=24; GR=.0015
for j in map(int,sys.argv[1:] or range(BID)):
    v=cv2.VideoCapture(os.path.join(ROD,'ud','del%02d.mp4'%j)); f=N*j//BID; R=[]
    while 1:
        ok,I=v.read()
        if not ok: break
        q=I[::6,::6].max(2)<=3; t=f/30; f+=1
        if t<4.4: q[195:220]=False                      # noten i starten er sort med vilje
        if q.mean()>GR: y,x=np.where(q); R.append('%.2f s %.1f %% (x %d-%d, y %d-%d)'%(t,100*q.mean(),x.min()*6,x.max()*6,y.min()*6,y.max()*6))
    print('del%02d'%j,len(R),' | '.join(R[:9]))
