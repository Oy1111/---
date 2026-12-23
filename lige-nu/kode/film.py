"""python3 film.py stil ud.jpg t1 t2 ... | ark ud.jpg fra til trin kol | bil fra til mappe | vid a b ud.mp4"""
import sys,time,subprocess
from scene import *
import importlib
SCL=[]
for m in ('scA','scB','scC'):
    if os.path.exists(os.path.join(HER,m+'.py')): SCL+=importlib.import_module(m).SC
_C={}
def scene(k):
    if k not in _C:
        for q in [q for q in _C if (SCL.index(q)-SCL.index(k))%len(SCL) not in (0,1,len(SCL)-1)]: del _C[q]
        a=time.time();_C[k]=k();print('bygget',k.__name__,round(time.time()-a,1),file=sys.stderr)
    return _C[k]
try: from overgang import overgang,note_maerke
except ImportError:
    overgang=None;note_maerke=lambda im,t:im
def billede(n):
    t=(n%N)/30
    if overgang is not None: o=overgang(t,scene,SCL)
    else: k=[q for q in SCL if q.a<=t][-1];o=scene(k).tegn(t)
    return note_maerke(faerdig(o,n),t)
def ark(ts,ud,kol,b=270):
    U=[]
    for t in ts: im=billede(int(round(t*30)));im=cv2.resize(im,(b,b*16//9),interpolation=cv2.INTER_AREA);cv2.putText(im,'%.2f'%t,(4,14),0,.45,(255,255,0),1);U.append(im[...,::-1])
    while len(U)%kol: U.append(np.zeros_like(U[0]))
    cv2.imwrite(ud,np.vstack([np.hstack(U[i:i+kol]) for i in range(0,len(U),kol)]),[1,90])
if __name__=='__main__':
    m=sys.argv[1];a=time.time()
    if m=='stil': ts=[float(q) for q in sys.argv[3:]];ark(ts,sys.argv[2],min(len(ts),6),int(os.environ.get('B',330)))
    elif m=='ark': x,y,d=map(float,sys.argv[3:6]);ark(list(np.arange(x,y,d)),sys.argv[2],int(sys.argv[6]),int(os.environ.get('B',216)))
    elif m=='bil':
        __import__('os').makedirs(sys.argv[2],exist_ok=True)
        for t in sys.argv[3:]: cv2.imwrite('%s/%05.2f.png'%(sys.argv[2],float(t)),billede(int(round(float(t)*30)))[...,::-1])
    elif m=='vid':
        i,j=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-threads','2','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(i,j): p.stdin.write(billede(n).tobytes())
        p.stdin.close();p.wait()
    print(m,round(time.time()-a,1),'s')
