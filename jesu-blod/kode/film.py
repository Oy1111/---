"""python3 film.py stil ud.jpg t1 t2 ... | ark ud.jpg fra til trin kolonner | vid fra til ud.mp4"""
import sys,subprocess,time
from overgang import *
SK=[('rum',-9,1.0,s_rum,'blaa'),('laptop',1.0,2.46,s_laptop,'hvid'),('font',2.46,4.22,s_font,'hvid'),('kop',4.22,6.24,s_kop,'hvid'),('lige',6.24,8.46,s_lige,'hvid'),('svaer',8.46,9.98,s_svaer,'blaa'),('pille',9.98,11.98,s_pille,'hvid'),('ned',11.98,13.68,s_ned,'hvid'),('taar',13.68,17.2,s_taar,'hvid'),('ord',17.2,20.92,s_ord,'hvid'),('prop',20.92,22.2,s_prop,'hvid'),('raekke',22.2,23.24,s_raekke,'hvid'),('titel',23.24,24.95,s_titel,'blaa'),('gud',24.95,26.24,s_gud,'blaa'),('vrang',26.24,28.95,s_vrang,'hvid'),('scene',28.95,30.88,s_scene,'hvid'),('syng',30.88,33.2,s_syng,'hvid'),('rose',33.2,34.86,s_rose,'hvid'),('fod',34.86,36.44,s_fod,'hvid'),('kiste',36.44,38.92,s_kiste,'hvid'),('dage',38.92,43.2,s_dage,'hvid'),('plante',43.2,47.18,s_plante,'blaa'),('tavle',47.18,51.96,s_tavle,'blaa'),('skrue',51.96,53.94,s_skrue,'hvid'),('rum2',53.94,99,s_rum,lambda t:'blaa' if t<54.93 else 'hvid')]
A_={n:(i,a,f) for i,(n,a,b,f,_) in enumerate(SK)}
AUTO=('font','ned','prop','raekke','vrang','scene','pille','kop','lige','svaer','plante','rose')
def koden(t):
    """billedet i farvekode: scenen eller overgangen mellem to scener, og teksten ovenpaa"""
    i=[k for k,q in enumerate(SK) if q[1]<=t<q[2]][0];s=ny();c=s.getCanvas();fa=SK[i][4]
    for n,(d1,d2,f) in OV.items():
        j,a,fb=A_[n]
        if a-d1<=t<a+d2: f(c,lag(SK[j-1][3],t),lag(fb,t),lin(t,a-d1,a+d2),t);break
    else: SK[i][3](c,t)
    if SK[i][0] in AUTO: q=arr(s)[190:640:12,120:960:12,0];fa='blaa' if q.mean()>127 else 'hvid'                  # skriften skifter selv farve efter grunden
    tekst(c,t,fa(t) if callable(fa) else fa);return arr(s)
def billede(t): t=t%TOT;return note_maerke(blaek(koden(t),t),t)
def u8(o): return np.clip(o+.5,0,255).astype(np.uint8)
def ark(ts,ud_,kol,b):
    U=[]
    for t in ts: im=cv2.resize(u8(billede(t)),(b,b*16//9),interpolation=cv2.INTER_AREA);cv2.putText(im,'%.2f'%t,(5,b*16//9-8),0,.5,(60,210,255),1,cv2.LINE_AA);U.append(im)
    while len(U)%kol: U.append(U[0]*0)
    cv2.imwrite(ud_,np.vstack([np.hstack(U[i:i+kol]) for i in range(0,len(U),kol)]),[1,90])
if __name__=='__main__':
    m=sys.argv[1];a=time.time();cv2.setNumThreads(1)
    if m=='stil': ts=[float(q) for q in sys.argv[3:]];ark(ts,sys.argv[2],int(os.environ.get('K_',min(len(ts),5))),int(os.environ.get('BR',432)))
    elif m=='ark': x,y,d=map(float,sys.argv[3:6]);ark(list(np.arange(x,y,d)),sys.argv[2],int(sys.argv[6]),int(os.environ.get('BR',216)))
    elif m=='vid':
        i,j=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','8','-threads','1','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(i,j): p.stdin.write(u8(billede(n/FPS)).tobytes())
        p.stdin.close();p.wait()
    print(m,round(time.time()-a,1),'s')
