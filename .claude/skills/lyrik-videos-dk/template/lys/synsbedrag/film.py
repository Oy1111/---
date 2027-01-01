"""python3 film.py stil MAPPE/ n1 n2 ... (kvart stoerrelse) | stort n ud.png | del a b ud.mp4"""
import sys,subprocess,importlib
from syn import *
import syn
SC=[]
def reg(a,fn,**k):SC.append((a,fn,k))
for m in ('s1','s2','s3','s4'):
    try:globals()[m]=importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name!=m:raise
import plan
def billede(n):
    t=n/30;s=S0+t;return plan.film(s,t)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='stil':
        for q in a[2:]:n=int(q);gem(cv2.resize(billede(n%N_),(270,480),interpolation=cv2.INTER_AREA),f'{a[1]}{n:04d}.png')
    elif a[0]=='stort':gem(billede(int(a[1])%N_),a[2])
    elif a[0]=='del':
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',a[3]],stdin=subprocess.PIPE)
        for n in range(int(a[1]),int(a[2])):p.stdin.write((np.clip(billede(n),0,1)*255+.5).astype(np.uint8).tobytes())
        p.stdin.close();p.wait()
