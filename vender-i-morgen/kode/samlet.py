"""hele filmen: python3 samlet.py ark ud.png t0 t1 trin | vid a b ud.mp4 | bil i ud.png"""
import sys,subprocess,time
from scener3 import *
import scener1 as s1m,scener2 as s2m,scener3 as s3m
SCENER=[(0,s0),(1.50,s1),(4.90,s3),(7.74,s4b),(8.70,s4c),(10.355,s5),(12.40,s6a),(13.27,s6b),(14.32,s7a),(15.14,s7b),(16.33,s8),(18.15,s9),(20.07,s10),(21.70,s11),(23.55,s12),(25.56,s13),(27.42,s14),(29.10,s15),(31.60,s16),(33.58,s17),(35.40,s18),(36.90,s19a),(37.52,s19b),(39.12,s20),(40.94,s21),(42.72,s22),(44.25,s23),(45.75,s24),(52.84,s25)]
NOTE='POV: du vasker dit gamle liv af'
def note(G,t):
    a=lin(t,.18,.42)*(1-lin(t,3.72,4.02))
    if a<=0: return
    G.brugt=True;c=G.c;st=50;w=bred(NOTE,'sofia',st)+72;h=92;y=1452;k=.90+.10*back(lin(t,.18,.48),1.6);c.save();c.translate(W/2,y);c.scale(k,k);rr(c,-w/2,-h/2,w,h,24,maling((.03,.03,.035),.90*a));skriv(c,NOTE,0,versal('sofia')*st/2,'sofia',st,maling((1,1,1),a));c.restore()
def maerke(G):
    G.brugt=True;c=G.c;skriv(c,'RAPFRADK',W/2,H/2+14,'anton',38,maling((0,0,0),.22,blur=5),sp=11);skriv(c,'RAPFRADK',W/2,H/2+13,'anton',38,maling((1,1,1),.27),sp=11)
def billede(i):
    t=(i+.5)/FPS;f=[f for q,f in SCENER if t>=q][-1];l,G,ev=f(t);d=faerdig(l,ev);G=G or Lag();note(G,t);maerke(G);G.ovenpaa(d);return kornpaa(d,i)
def u8(d): return (np.clip(d,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='ark':
        t0,t1,tr=map(float,sys.argv[3:6]);a=[]
        for t in np.arange(t0,t1,tr): d=cv2.resize(u8(billede(int(t*FPS))),(270,480),interpolation=cv2.INTER_AREA).copy();cv2.putText(d,'%.2f'%(int(t*FPS)/FPS),(5,14),0,.42,(255,255,0),1);a.append(d)
        K_=8
        while len(a)%K_: a.append(np.zeros_like(a[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(a[i:i+K_]) for i in range(0,len(a),K_)])[:,:,::-1])
    elif m=='bil': cv2.imwrite(sys.argv[3],u8(billede(int(sys.argv[2])))[:,:,::-1])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv444p',sys.argv[4]],stdin=subprocess.PIPE);T=time.time()
        for i in range(a,b):
            p.stdin.write(u8(billede(i)).tobytes())
            if (i-a)%20==19: print(i,'%.2fs/bil'%((time.time()-T)/(i-a+1)),flush=True)
        p.stdin.close();p.wait();print('faerdig',flush=True)
