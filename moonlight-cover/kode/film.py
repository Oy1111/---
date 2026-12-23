"""film: stil ud.jpg t1 t2 … | ark ud.jpg fra til trin kolonner | vid fra til ud.mp4"""
import sys,time,subprocess
from blyant import *
import tekst as T,importlib
SC=[]
for m in os.environ.get('SCENER','sA,sB,sC,sD').split(','):
    if os.path.exists(HER+'/'+m+'.py'): SC+=importlib.import_module(m).SC
OV=None
try: import overgang as OV
except ImportError: pass
def scene(t):
    s=next((s for s in SC if s['a']<=t<s['b']),SC[-1]);C=Ark();s['f'](C,t)
    return C,s
def billede(n):
    t=n/FPS
    if OV: C,neg=OV.billedet(t)
    else: C,s=scene(t);neg=int(bool(s.get('lys')))
    T.tekst(C,t,neg);O=C.faerdig(n)
    return OV.note_maerke(O,t) if OV else O
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0] in('stil','ark'):
        t_=[float(x) for x in a[2:]] if a[0]=='stil' else list(np.arange(float(a[2]),float(a[3]),float(a[4])));k=int(a[5]) if a[0]=='ark' else min(4,len(t_));b=int(os.environ.get('B',460 if a[0]=='stil' else 230));O=[]
        for t in t_: f=cv2.resize(billede(int(round(t*FPS))),(b,b*16//9),interpolation=cv2.INTER_AREA);cv2.putText(f,'%.2f'%t,(6,b*16//9-8),0,.42,(90,220,255),1,cv2.LINE_AA);O.append(f)
        while len(O)%k: O.append(np.zeros_like(O[0]))
        cv2.imwrite(a[1],np.vstack([np.hstack(O[i:i+k]) for i in range(0,len(O),k)]),[1,90])
    else:
        f,g=int(a[1]),int(a[2]);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','30','-i','-','-c:v','libx264','-preset','ultrafast','-crf','8','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',a[3]],stdin=subprocess.PIPE);t0=time.time()
        for n in range(f,g): p.stdin.write(billede(n).tobytes())
        p.stdin.close();p.wait();print('faerdig %d-%d paa %.0f s'%(f,g,time.time()-t0))
