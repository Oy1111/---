"""python3 film.py ark ud.jpg t0 t1 trin [kol] | stil ud.jpg t1,t2,.. | bil t ud.png | vid a b ud.mp4"""
import sys,subprocess,time
from scA import *
from tekster import TX
try: from scB import *
except ImportError as e: print('uden scB:',e)
try: from scC import *
except ImportError as e: print('uden scC:',e)
G=globals()
def ov_sky(A,B,p,t):
    k=s7.k;P=s7_omr(k,t);c=P.mean(0);return ov_motiv(A,B,p,P,c[0],c[1],6.5,0)
def pi_(r,ak=0): return lambda A,B,p,t:ov_pisk(A,B,p,r,ak)
def om(f,**k): return lambda A,B,p,t:f(A,B,p,**k)
OV=[(0,None,-9,-9),(1,om(ov_zoom,cy=1150),1.02,1.26),(2,om(ov_draabe),3.10,3.42),(3,pi_(1),4.42,4.64),(4,om(ov_and),6.36,6.72),(5,om(ov_stang),7.46,7.74),(6,om(ov_lukker),9.72,9.96),(7,pi_(-1,1),10.82,11.04),(8,ov_sky,12.08,12.42),(9,om(ov_laek),13.46,13.80)]
OV+=G.get('OVB',[])+G.get('OVC',[])
def scene(n,t):
    L=G['s%d'%n](t);G['s%d'%n].k=L.k;tx=tekstlag(TX,t-TOT if n==0 and t>40 else t);I=L.byg(t,int(t*FPS),tx)
    if getattr(L,'sl',0)>2: I=cv2.blur(cv2.blur(I,(L.sl|1,1)),((L.sl//2)|1,1))
    if getattr(L,'post',None): I=L.post(I)
    return I,tx
def verden(t):
    i=max(j for j,q in enumerate(OV) if t>=q[2]);n,f,a,b=OV[i]
    if f is None or t>=b: I,tx=scene(n,t)
    else: A,tx=scene(OV[i-1][0],t);B,tx=scene(n,t);I=f(A,B,(t-a)/(b-a),t)
    I=I.astype(np.float32)
    if n==0 and t>40: I=lagtekst(I,tekstlag(TX,t))          # slutkortets ord vaskes vaek hen over loopet
    return lagtekst(I,tx)
NOTE='POV: du er en and i chatten'
_OV=skia.Surface(W,H)
def lag_(t):
    """note og vandmaerke"""
    c=_OV.getCanvas();c.clear(skia.Color4f(0,0,0,0));t=t if t<54.2 else t-TOT;a=lin(t,.10,.34)*(1-lin(t,3.72,4.02))
    if a>0: st=46;w=bred(NOTE,'let',st)+70;h=88;k=.90+.10*back(lin(t,.10,.40),1.6);c.save();c.translate(W/2,628);c.scale(k,k);c.drawRoundRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),24,24,F_(.03,.03,.035,.92*a));skriv(c,NOTE,0,cap('let')*st/2,'let',st,F_(1,1,1,a));c.restore()
    m=F_(0,0,0,.30);m.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5));skriv(c,'RAPFRADK',W/2,H/2+15,'sans',30,m,.30);skriv(c,'RAPFRADK',W/2,H/2+14,'sans',30,F_(1,1,1,.34),.30)
def billede(i):
    t=(i+.5)/FPS;o=film(verden(t),i);lag_(t);a=_OV.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType);al=a[...,3:].astype(np.float32)/255;ys=np.where(al[...,0].max(1)>0)[0]
    y0,y1=ys.min(),ys.max()+1;q=a[y0:y1,:,:3].astype(np.float32)*al[y0:y1];o[y0:y1]=(o[y0:y1]*(1-al[y0:y1])+q+.5).astype(np.uint8);return o
if __name__=='__main__':
    m=sys.argv[1]
    if m in('ark','stil'):
        TT=np.arange(*map(float,sys.argv[3:6])) if m=='ark' else [float(x) for x in sys.argv[3].split(',')];K_=int(sys.argv[-1]) if (len(sys.argv)>6 if m=='ark' else len(sys.argv)>4) else 8;w_=270 if m=='ark' else 540;a=[];T_=time.time()
        for t in TT: d=cv2.resize(billede(int(round(t*FPS))),(w_,w_*16//9),interpolation=cv2.INTER_AREA).copy();cv2.putText(d,'%.2f'%(int(round(t*FPS))/FPS),(5,14),0,.42,(120,255,255),1);a.append(d)
        print('%.2f s/bil'%((time.time()-T_)/len(a)));K_=min(K_,len(a))
        while len(a)%K_: a.append(np.zeros_like(a[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(a[i:i+K_]) for i in range(0,len(a),K_)])[:,:,::-1],[1,90])
    elif m=='bil': cv2.imwrite(sys.argv[3],billede(int(round(float(sys.argv[2])*FPS)))[:,:,::-1])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv444p',sys.argv[4]],stdin=subprocess.PIPE);T_=time.time()
        for i in range(a,b):
            p.stdin.write(billede(i).tobytes())
            if (i-a)%20==19: print(i,'%.2fs/bil'%((time.time()-T_)/(i-a+1)),flush=True)
        p.stdin.close();p.wait();print('faerdig',flush=True)
