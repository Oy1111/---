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
def bl_(q): q=np.clip(q,0,1);return q*q*(3-2*q)
_arb={}
def papirark(k):
    """et stort kalenderblad, der bliver revet af og flyver hen over linsen"""
    b,h=1500,2300;F,a=_arb.get('p') or _arb.setdefault('p',(cv2.resize(aarside(2020,True)[0],(b,h),interpolation=cv2.INTER_CUBIC),np.ones((h,b),f32)));q=blod(k)*.4+.6*k;cx,cy=mix(-1100,2250,q),mix(2500,-560,q);v=math.radians(mix(34,-10,q));c0,s0_=math.cos(v),math.sin(v);boej=.72+.28*math.cos(3.*k);P_=np.array([[-b/2*boej,-h/2],[b/2*boej,-h/2],[b/2,h/2],[-b/2,h/2]]);Q=np.stack([P_[:,0]*c0-P_[:,1]*s0_+cx,P_[:,0]*s0_+P_[:,1]*c0+cy],1).astype(f32);M=cv2.getPerspectiveTransform(f32([[0,0],[b,0],[b,h],[0,h]]),Q);n=9;G=cv2.warpPerspective(F,M,(W,H),flags=cv2.INTER_AREA);al=cv2.warpPerspective(a,M,(W,H));x,y=gitter();u=((x-cx)*c0+(y-cy)*s0_)/b;sh=(.80+.30*np.sin(5*u+4*k))[...,None];return G*sh,al,(x-cx)*c0+(y-cy)*s0_
def gaa(navn,A,B,k,t):
    x,y=gitter();e=blod(k)
    if navn=='persienne':
        q=np.radians(-24);u=((y-960)*np.cos(q)-(x-540)*np.sin(q))/177.+50.;f=np.abs(u-np.floor(u)-.5)*2;m=bl_((e*1.16-f)/.14);d=1-.5*np.exp(-((f-e*1.1)/.12)**2);return (A*(1-m)[...,None]*(1-.55*e)+B*m[...,None])*d[...,None]
    if navn=='vand':
        yb=mix(1330,-260,e)+46*np.sin(x/118.+9*k)+20*np.sin(x/47.-14*k);m=bl_((y-yb)/34+.5);r=np.exp(-((y-yb-8)/15)**2)+.35*np.exp(-((y-yb-74)/28)**2);return A*(1-m)[...,None]+B*(m*(1+.55*r))[...,None]
    if navn in('haand','haand2'):
        sd=-1;foerste=navn=='haand';xc=mix(540+sd*1330,540-sd*1330,mix(k,e,.35));Vh=skygge([(hun if foerste else han)(ved(SLAP,led=(0,8*sd)),xc,1800,2050,0,0,-13*sd,not foerste)],s0=15.,s1=40.,sk=.25);m=bl_((x-xc-(y-1800)*.231*sd)*sd/70+.5);return (A*(1-m)[...,None]+B*m[...,None])*(.13+.87*Vh)[...,None]
    if navn in('sky','sky2'):
        u=(x*.75+y*.5) if navn=='sky' else (1080-x)*.6+y*.62;u=u/u.max();m=bl_((e*1.7-u)/.62);d=1-.62*np.exp(-((m-.5)/.30)**2);return (A*(1-m)[...,None]+B*m[...,None])*d[...,None]
    if navn=='nedefra':
        m=bl_((y-mix(2500,-560,e))/620+.5);return A*(1-m)[...,None]*(1-.75*e)+B*(m*(1+.5*math.exp(-((k-.6)/.2)**2)))[...,None]
    if navn=='taend':
        sl=1-bl_(k/.5);on=0. if k<.56 else .45 if k<.66 else .18 if k<.74 else bl_(np.float32(.55+(k-.74)*2.2));return A*float(sl)+B*float(on)
    if navn=='iris':
        m=bl_((mix(-60,1250,e)-np.hypot(x-540,y-960))/80+.5);return A*(1-m)[...,None]*(1-.5*e)+B*m[...,None]
    if navn=='moerkt':
        m=bl_((mix(-700,2500,e)-y)/640+.5);d=1-.5*np.exp(-((m-.5)/.3)**2);return (A*(1-m)[...,None]+B*m[...,None])*d[...,None]
    if navn=='doer':
        w=mix(0,700,e);d=np.abs(x-540-(y-960)*-.10);m=bl_((w-d)/26+.5);r=np.exp(-((d-w)/34)**2)*(k>.02);return (A*(1-m)[...,None]*(1-.35*e)+B*m[...,None])*(1-.55*r)[...,None]
    if navn=='blade':
        n=.75*stoej(W,H,420,31,2)+.25*x/W;m=bl_((e*1.62-n)/.62);d=1-.16*np.exp(-((m-.5)/.28)**2);return (A*(1-m)[...,None]+B*m[...,None])*d[...,None]
    if navn=='papir':
        G,al,u=papirark(k);m=bl_(-u/40+.5);L=A*(1-m)[...,None]+B*m[...,None];sk=cv2.GaussianBlur(cv2.warpAffine(al,f32([[1,0,60],[0,1,54]]),(W,H)),(0,0),26);L=L*(1-.62*sk)[...,None];ls=DAG;return L*(1-al[...,None])+G*(f32(ls[1])*1.25+f32(ls[0])*.80)*al[...,None]
    if navn=='buer':
        w=mix(-40,900,e)*(1-.42*((y-1240)/1240.)**2*(1-e));d=np.abs(x-540);m=bl_((w-d)/40+.5);r=np.exp(-((d-w-26)/22)**2);return (A*(1-m)[...,None]+B*m[...,None])*(1-.45*r*(1-e))[...,None]
    if navn=='voks':
        d=np.hypot(x-560,(y-1330)*.9);a=bl_((mix(120,2300,ud(k*1.45))-d)/300+.5);b=bl_((mix(-420,2300,ind(max(0,(k-.36)/.64))**.62)-d)/360+.5);return A*(1-a)[...,None]+(A*.24)*(a*(1-b))[...,None]+B*b[...,None]
    if navn=='blink':
        m=float(blod(d_(k,.42,.72)));bl__=1+1.5*math.exp(-((k-.57)/.20)**2);return (A*(1-m)+B*m)*bl__
    if navn=='ramme':
        x0,x1,y0,y1=mix(-60,150,e),mix(1140,930,e),mix(-60,1075,e),mix(1980,1592,e);d=np.maximum(np.maximum(x0-x,x-x1),np.maximum(y0-y,y-y1));m=bl_(.5+d/46);m=np.maximum(m,bl_(d_(k,.62,1.)));return A*(1-m)[...,None]+B*m[...,None]
    if navn=='fej':
        m=bl_((x-mix(1500,-420,e)-(y-960)*.12)/330+.5);return A*(1-m)[...,None]+B*m[...,None]
    if navn=='palme':
        xc=mix(-760,1840,mix(k,e,.35));g=lambda c:(palmeblad(c,xc-420,2150,2700,-78,-10,61,1.5,t),palmeblad(c,xc-620,1500,1900,-62,18,62,1.6,t),palmeblad(c,xc-250,2200,2300,-92,14,63,1.5,t));Vp=np.clip(gobo(g,20.,4,1.),0,1);m=bl_((xc-60-(y-960)*.10-x)/150+.5);return (A*(1-m)[...,None]+B*m[...,None])*(.24+.76*Vp)[...,None]
    return A*(1-e)+B*e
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
