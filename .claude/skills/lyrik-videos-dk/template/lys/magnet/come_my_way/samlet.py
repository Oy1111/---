"""COME MY WAY: hele filmen. python3 samlet.py del UD.mp4 A B (billednumre) | stills MAPPE t1 t2 ... | tabel"""
import sys,os,time,subprocess
from tekst import *
FPS=30;ANT=int(round(UD_*FPS))
if __name__=='__main__':
    m=sys.argv[1];T0=time.time()
    if m=='tabel': print(ANT,'billeder,',len(SK),'skift')
    if m=='stills':
        os.makedirs(sys.argv[2],exist_ok=True)
        for q in sys.argv[3:]: cv2.imwrite(f'{sys.argv[2]}/{float(q):06.2f}.png',(np.clip(film_(float(q))[...,::-1],0,1)*255+.5).astype(np.uint8))
    if m=='del':
        cv2.setNumThreads(1);a,b=int(sys.argv[3]),int(sys.argv[4]);p_=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv420p','-threads','1',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(a,b): p_.stdin.write((np.clip(film_(i/FPS),0,1)*255+.5).astype(np.uint8).tobytes())
        p_.stdin.close();r=p_.wait();print(sys.argv[2],a,b,'%.2f s pr billede'%((time.time()-T0)/(b-a)),flush=True);sys.exit(r)
