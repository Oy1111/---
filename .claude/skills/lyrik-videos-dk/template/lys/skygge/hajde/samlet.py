"""HAJDE: hele filmen. python3 samlet.py ark NAVN t1 t2 ... | stills MAPPE t1 ... | del UD.mp4 A B (billednumre)"""
import sys,os,time,subprocess
from sc6 import *
import tekster
N=int(round(UD_*FPS));POV='POV: han siger hajde, og I er væk'
SC=[s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20,s21]
# overgangene sker i selve lyset: (fra, til, hvordan)
OV=[(2.42,2.66,'persienne'),(4.82,5.07,'vand'),(7.13,7.42,'haand'),(10.66,10.96,'sky'),(13.04,13.36,'nedefra'),(15.44,15.72,'taend'),(17.74,18.00,'iris'),(20.84,21.18,'moerkt'),(22.60,22.88,'doer'),(24.66,24.94,'blade'),(27.13,27.40,'haand2'),(29.98,30.32,'papir'),(31.86,32.14,'buer'),(34.74,35.04,'voks'),(36.71,36.87,'blink'),(38.46,38.69,'ramme'),(40.61,40.86,'fej'),(43.12,43.40,'sky2'),(45.78,46.08,'palme'),(48.02,48.34,'toning')]
def fuld(i,t):
    """én scene med sin tekst"""
    L=SC[i](t);n=i+1;rk=tekster.ROW[i] if i<len(tekster.ROW) else None;ls=tekster.linjer(rk) if rk else [];g=globals().get('tekst%02d'%n)
    if g: g(L,ls,t)
    elif rk: tekst(L,ls,t)
    return L
def vm(I,s='RAPFRADK',y=978):
    """vandmaerket: lille, gennemsigtigt og samme sted. Moerkt paa muren, hvidt om natten"""
    a=_vmlag(s);h,w=a.shape;x0,y0=(W-w)//2,y-45;U=I[y0:y0+h,x0:x0+w];m=np.clip((cv2.GaussianBlur(U.mean(2),(0,0),18)-.33)/.09,0,1);k=(a*(.25+.05*m))[...,None];U[:]=U*(1-k)+k*(1-.94*m)[...,None];return I
@R_(1)
def _vmlag(s):
    f=skia.Font(skia.Typeface.MakeFromFile(TING+'/ttf/anton.ttf'),40);b=sum(f.measureText(c)+12 for c in s)-12;S_=skia.Surface(int(b)+20,70);c=S_.getCanvas();c.clear(0);x=10
    for ch in s: c.drawString(ch,x,52,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));x+=f.measureText(ch)+12
    return S_.toarray()[...,3].astype(f32)/255
def raa(t):
    for i,(a,b,n) in enumerate(OV):
        if t<a: return fuld(i,t)
        if t<b: return gaa(n,fuld(i,t),fuld(i+1,t),(t-a)/(b-a),t)
    return fuld(len(SC)-1,t)
def billede(t):
    t=t%UD_;I=fremkald(raa(t),t,vig=.45,korn=.034,gloed=.055);maerkat(I,POV,t,til=4.,fra=.10);return vm(I)
if __name__=='__main__':
    m=sys.argv[1];T0=time.time()
    if m=='ark':
        B=[]
        for q in sys.argv[3:]: I=billede(float(q));B.append(cv2.putText((cv2.resize(I,(432,768),interpolation=cv2.INTER_AREA)[...,::-1]*255).astype(np.uint8).copy(),q,(8,758),0,.6,(0,0,255),2))
        n=int(os.environ.get('N',6))
        while len(B)%n: B.append(np.zeros_like(B[0]))
        os.makedirs(HA+'/st',exist_ok=True);cv2.imwrite(HA+f'/st/{sys.argv[2]}.jpg',np.vstack([np.hstack(B[i:i+n]) for i in range(0,len(B),n)]),[1,90]);print('%.2f s pr billede'%((time.time()-T0)/len(sys.argv[3:])))
    if m=='stills':
        os.makedirs(sys.argv[2],exist_ok=True)
        for q in sys.argv[3:]: gem(billede(float(q)),f'{sys.argv[2]}/{float(q):06.2f}.png')
    if m=='del':
        cv2.setNumThreads(1)
        a,b=int(sys.argv[3]),int(sys.argv[4]);p_=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv420p','-threads','1',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(a,b): p_.stdin.write((billede(i/FPS)*255+.5).astype(np.uint8).tobytes())
        p_.stdin.close();p_.wait();print(sys.argv[2],a,b,'%.2f s pr billede'%((time.time()-T0)/(b-a)),flush=True)
