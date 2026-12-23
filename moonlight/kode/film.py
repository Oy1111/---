"""python3 film.py stil ud.jpg t1 t2 ... | ark ud.jpg fra til trin kol | bil mappe t1 ... | vid a b ud.mp4"""
import sys,time,subprocess
from grund import *
from overgang import billedet,note_maerke
import skud
def stoev(I,n):
    r=np.random.default_rng(9000+(n%N)//2)
    for _ in range(int(r.poisson(5))): x,y=int(r.uniform(0,W)),int(r.uniform(0,H));l=int(r.integers(190,255)) if r.random()<.72 else 16;cv2.ellipse(I,(x,y),(int(r.uniform(1,4.4)),int(r.uniform(1,3.2))),r.uniform(0,180),0,360,(l,l,l),-1,cv2.LINE_AA)
    if r.random()<.10:
        x,y=r.uniform(60,W-60),r.uniform(60,H-60);P=[];a=r.uniform(0,6.28)
        for _ in range(14): P.append((x,y));a+=r.uniform(-.55,.55);x+=math.cos(a)*9;y+=math.sin(a)*9
        cv2.polylines(I,[np.int32(P)],False,(214,214,214) if r.random()<.6 else (24,20,18),2,cv2.LINE_AA)
    r=np.random.default_rng(500+(n%N)//22)
    if r.random()<.30: x=int(r.uniform(40,W-40)+3*math.sin(n*.9));k=I[:,x:x+2].astype(np.int16)+22;I[:,x:x+2]=k.clip(0,255)
    return I
def faerdig(I,n):
    I=np.ascontiguousarray(I);I=bloom(I,.24);I=stoev(I,n);I=cv2.multiply(I,VIG,scale=(1+.012*math.sin(n*2.4)*math.sin(n*.9))/255.);r=np.random.default_rng(77+(n%N)//2);I=flyt(I,*(r.uniform(-1.3,1.3,2)),1.004);return korn(I,n,.30)
def billede(n):
    n=n%N;t=n/30;return note_maerke(faerdig(billedet(t),n),t)
def ark(ts,ud_,kol,b=270):
    U=[]
    for t in ts: im=billede(int(round(t*30)));im=cv2.resize(im,(b,b*16//9),interpolation=cv2.INTER_AREA);cv2.putText(im,'%.2f'%t,(4,14),0,.45,(0,255,255),1);U.append(im)
    while len(U)%kol: U.append(np.zeros_like(U[0]))
    cv2.imwrite(ud_,np.vstack([np.hstack(U[i:i+kol]) for i in range(0,len(U),kol)]),[1,90])
if __name__=='__main__':
    m=sys.argv[1];a=time.time()
    if m=='stil': ts=[float(q) for q in sys.argv[3:]];ark(ts,sys.argv[2],min(len(ts),int(os.environ.get('KOL',6))),int(os.environ.get('B',330)))
    elif m=='ark': x,y,d=map(float,sys.argv[3:6]);ark(list(np.arange(x,y,d)),sys.argv[2],int(sys.argv[6]),int(os.environ.get('B',216)))
    elif m=='bil':
        os.makedirs(sys.argv[2],exist_ok=True)
        for t in sys.argv[3:]: cv2.imwrite('%s/%05.2f.png'%(sys.argv[2],float(t)),billede(int(round(float(t)*30))))
    elif m=='vid':
        i,j=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','9','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(i,j): p.stdin.write(billede(n).tobytes())
        p.stdin.close();p.wait()
    print(m,round(time.time()-a,1),'s')
