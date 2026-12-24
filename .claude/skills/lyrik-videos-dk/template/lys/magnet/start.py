"""START: en hel lille film på 8 sekunder med jernspåner (tre billeder, en ting, magneten, tekst og loop). Kopiér den, og byg videre.
  python3 ../hent.py mappe/hent acg:Rubber004                                  måtten (CC0)
  LYS_ROD=mappe python3 start.py prove.jpg                 kontaktark. Egne tider: start.py prove.jpg .5 1.2 3
  LYS_ROD=mappe python3 start.py film.mp4                  hele filmen (SPAAN=60000 er en hurtig prøve)
Uden lyd/ordtider.json er tempoet 120 slag i minuttet og længden 8 sekunder (LYS_LAENGDE=…)."""
from smed import *
# 1. ORDENE: ren Anton i creme øverst. (ord, hvornår det synges), bundlinje, størrelse, hvornår linjen går
LINJER=[Linje([('ALT',.95),('KOMMER',1.15)],300,150,2.7),Linje([('MIN VEJ',1.5)],510,230,2.7,ind='slag'),Linje([('STOP',3.5)],470,330,4.7,ind='slag'),Linje([('HEN TIL',5.4)],300,150,7.3),Linje([('MIG',5.9)],600,320,7.3,ind='slag')]
# 2. BILLEDERNE: hvert er lys fra 0 til 1, og spånerne lægger sig, hvor der er lyst
@billede('hest')
def _():
    g=cv2.imread(MFOTO+'hest_03.webp',0)[14:206,8:332].astype(f32)/255;m=np.clip((.40-cv2.GaussianBlur(cv2.resize(g,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),(0,0),1.6))/.10,0,1)      # hesten er mørk på fotoet, så lyset vendes
    n,l,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8));m=m*(l==1+int(np.argmax(st[1:,4])));return B_(plac(m,540,1180,1050)*.9,bund=.004,antal=.5)
@billede('ring')
def _():
    d=np.hypot(gitter()[0]-540,gitter()[1]-1180);return B_((np.exp(-((d-470)/95)**2)*.9).astype(f32),bund=.004,antal=.7)      # plads i midten til skiltet
@billede('felt')
def _():
    x,y=gitter();L=np.exp(-((x-540)**2/520**2+(y-1180)**2/520**2)**1.6).astype(f32)*.62;return B_(L,s1=30,s2=30,bund=.003,rille=1.1,base=flad([(445,1240,1.),(635,1240,-1.)]))      # ægte feltlinjer fra pol til pol
# 3. SKIFTENE: billedet står færdigt på tiden, og flyveturen tager så længe. Aldrig den samme slags to gange i træk
skift('hest',.90,.95,'fej',fra=(-260,1500),til=(1300,1000),bue=.1)
skift('ring',3.50,.45,'spraeng',c=(540,1180),k=1.3)
skift('felt',5.40,.50,'hvirvel',c=(540,1180))
# 4. LIV: hesten vugger, mens den står
@liv('hest')
def _(X,t): X.y=X.y+(9*np.sin((X.x-200)/190+t*7.)).astype(f32)
# 5. MAGNETEN (x, y, vinkel, størrelse, højde) og hvor hårdt den trækker
magnet(-.06,1.0,lambda t:(-260+1560*(t+.06)/.96,1500-500*(t+.06)/.96,60,200,.4),kraft=.35)
magnet(5.1,7.95,lambda t:(540,1060-1500*(1-ud(d_(t,5.1,5.45)))-1700*ind(d_(t,7.45,7.95)),3*math.sin(t*3),300,.3),R=170,kraft=.3)
# 6. EN RIGTIG TING oven på spånerne
@functools.lru_cache(1)
def skilt(): return Ting(MFOTO+'stop.webp')
@over(3.34,5.45)
def _(L,t):
    e=ind(d_(t,3.34,3.50));w=ind(d_(t,5.0,5.45));laeg_ting(L,skilt(),540+1300*w,1180,620*(1.9-.9*e)+18*slag(t,[3.5],9.),v=-6+30*w,z=.12+.8*(1-e))
stoed(3.50,20);stoed(5.40,8)
import film as F_
F_.TXT.append(lambda I,t:[skrift(I,[q],t) for q in LINJER if q.ord[0][1]-.1<=t<=q.til+.2]);F_.POV='POV: din egen lille note'
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else 'prove.jpg'
    if a.endswith('.mp4'):
        import subprocess;p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',a],stdin=subprocess.PIPE)
        for i in range(int(round(UD_*30))): p.stdin.write((np.clip(film_(i/30),0,1)*255+.5).astype(np.uint8).tobytes())
        p.stdin.close();p.wait();print(a)
    else: ark(a,[float(q) for q in sys.argv[2:]] or [.3,.6,1.3,1.8,3.3,3.45,3.55,4.4,5.2,5.6,6.4,7.8],6,300)
