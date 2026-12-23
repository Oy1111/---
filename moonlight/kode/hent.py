"""henter alt til moonlight/: 36 smaa stykker af gamle film (Internet Archive), NASA's maanekort og to billeder fra rumstationen, og coveret.
python3 kode/hent.py [navn ...] ; uden navne hentes alt. Kun de sekunder, der bruges, bliver hentet. Resultat: bil/<navn>/00000.jpg ..., bil/info.json, hent/"""
import subprocess,os,sys,json,urllib.request,cv2
from concurrent.futures import ThreadPoolExecutor as P
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');BIL=R+'/bil/';HE=R+'/hent/'
A=lambda i:'%s/%s.mp4'%(i,i)
FILM=dict(dfd='design-for-dreaming-1956/design-for-dreaming-1956-10mbps.mp4',ouh='once-upon-a-honeymoon-1956/once-upon-a-honeymoon-1956-10mbps.mp4',hill='house_on_haunted_hill_1959-fhd/house_on_haunted_hill_1959.mp4',bowl=A('GoldenYe1960'),stereo=A('LivingSt1958'),snow=A('Wathenco1944'),
 cirkus='0013_Circus_Day_in_Our_Town_13_16_36_00/0013_Circus_Day_in_Our_Town_13_16_36_00_3mb.mp4',vista='201572_Vista_Spring_Blossoms_Autumn_Leaves/201572_Vista_Spring_Blossoms_Autumn_Leaves_master.intros.mp4',**{n:A(n) for n in('HealthYo1953','Conquerb1943','EyesandT1941','HeresLoo1939','TouchofM1961','SpotNews1937')})
O,O2,HI=440.,640.,4205.
# navn: (film, fra, til) i sekunder
S={'slør':('dfd',347.7,351.0),'vid':('dfd',339.0,347.6),'drej':('ouh',O2+43.4,O2+46.0),'svar':('ouh',O+25.3417,O+31.0),'smil':('dfd',331.7,336.5),'holdning':('HealthYo1953',315.0,321.0),'spring':('dfd',66.95,71.6),'ur':('Conquerb1943',516.1,519.2),'seng':('dfd',44.6,50.0),
 'oeje':('EyesandT1941',239.5,251.0),'oejne':('HeresLoo1939',213.5,218.0),'folk':('dfd',479.4,481.4),'taage':('TouchofM1961',580.5,592.0),'pels':('dfd',474.0,478.0),'kage':('dfd',307.5,311.0),'natbil':('TouchofM1961',352.0,366.0),'bil':('dfd',481.4,489.0),'hjul':('dfd',488.7,492.0),
 'skive2':('TouchofM1961',89.0,100.0),'undrer':('dfd',505.6,508.3),'plade':('stereo',103.0,119.0),'line':('cirkus',614.5,626.0),'kegle':('bowl',461.0,464.6),'spejl':('dfd',55.0,62.6),'skelet':('hill',HI+27.3834,HI+30.2834),'skrig2':('hill',HI+64.5251,HI+67.1251),'par':('dfd',547.6,556.9),
 'kaek':('ouh',O+.8417,O+8.0),'vej2':('dfd',501.4,505.7),'siger':('dfd',538.2,542.0),'city2':('dfd',532.8,539.0),'presse':('SpotNews1937',492.0,512.0),'efteraar':('vista',1055.0,1066.0),'sommer':('snow',252.0,292.0),'vinter':('snow',700.0,790.0),'foraar2':('vista',846.0,856.0)}
CA=['-ca_file',os.environ['SSL_CERT_FILE']] if os.environ.get('SSL_CERT_FILE') else []
def en(n):
    f,a,b=S[n];d=BIL+n;os.makedirs(d,exist_ok=True)
    for q in os.listdir(d):
        if q[0]!='m': os.remove(d+'/'+q)
    r=subprocess.run(['ffmpeg','-v','error','-y','-tls_verify','1',*CA,'-ss','%.3f'%a,'-i','https://archive.org/download/'+FILM[f],'-t','%.3f'%(b-a),'-an','-q:v','2','-start_number','0','-threads','1',d+'/%05d.jpg'],capture_output=True,text=True)
    L=[q for q in os.listdir(d) if q[0]!='m'];h,w=cv2.imread(d+'/00000.jpg').shape[:2] if L else (0,0);fps=24000/1001 if f=='hill' else 24. if f in('dfd','ouh','vista') else 30000/1001
    return n,dict(w=w,h=h,fps=fps,n=len(L)),r.stderr[:160]
def fil(u,til):
    if not os.path.exists(til): urllib.request.urlretrieve(u,til+'.del');os.rename(til+'.del',til)
def resten():
    os.makedirs(HE+'nasa',exist_ok=True);fil('https://svs.gsfc.nasa.gov/vis/a000000/a004700/a004720/lroc_color_16bit_srgb_4k.tif',HE+'nasa/lroc_color_16bit_srgb_4k.tif')
    fil('https://i.ytimg.com/vi/inCG3QDk9dU/maxresdefault.jpg',HE+'yt_maxresdefault.jpg')
    for n in('iss073e1068530','iss072e838362'):
        if os.path.exists(HE+'nasa/%s.s.jpg'%n): continue
        fil('https://images-assets.nasa.gov/image/%s/%s~orig.jpg'%(n,n),HE+'nasa/%s.o.jpg'%n);I=cv2.imread(HE+'nasa/%s.o.jpg'%n);h=2300;cv2.imwrite(HE+'nasa/%s.s.jpg'%n,cv2.resize(I,(int(I.shape[1]*h/I.shape[0]),h),interpolation=cv2.INTER_AREA),[1,94])
    v=cv2.VideoCapture(R+'/assets/sloer_maske.mp4');os.makedirs(BIL+'slør',exist_ok=True);i=0                # kvinden i sloeret, klippet fri (ISNet), 79 billeder
    while True:
        ok,f=v.read()
        if not ok: break
        cv2.imwrite(BIL+'slør/m%05d.png'%i,cv2.resize(f[...,0],(1440,1080),interpolation=cv2.INTER_LINEAR));i+=1
    print('maanen, rumstationen, coveret og',i,'masker er klar')
if __name__=='__main__':
    L=sys.argv[1:];os.makedirs(BIL,exist_ok=True);J=BIL+'info.json';I=json.load(open(J)) if os.path.exists(J) else {}
    if not L: resten()
    with P(4) as p:
        for n,i,e in p.map(en,L or list(S)): I[n]=i;print(n,i,e,flush=True)
    json.dump(I,open(J,'w'),indent=0);print('mangler:',[n for n in S if not I.get(n,{}).get('n')])
