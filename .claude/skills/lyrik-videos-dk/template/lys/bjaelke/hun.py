"""Hende: et opdigtet AI-ansigt klippet i papir. Hud, haar, troeje, laeber, iris og oereringe er hver deres papir. python3 hun.py navn"""
from forb import *
HAAR=[(124,98,68),(174,142,100),(214,186,142),(241,224,194)]; HUDF=[(122,90,86),(176,134,119),(210,174,152),(233,204,182),(246,228,211)]
def byg(navn,fil,oje,ansigt,laebe,iris,ring=None,hud2=(),hg=(52,100,150,205),fg=(38,98,148,192,230),sl=5.0,fl=1.,troeje=((24,(25,43,58)),(46,(44,66,84))),hy=None,HF=HAAR):
    I=cv2.imread(fil); z=2.0/fl; I=cv2.resize(I,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); q=rapper.fri(I); A=q[...,3]; h,w=A.shape; x,y,d=[v*z for v in oje]
    g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY); g=cv2.bilateralFilter(g,11,26,9).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),sl*.5); F=np.zeros((h,w),np.uint8); cv2.fillPoly(F,[(np.float32(ansigt)*z).astype(int)],255)
    for p in hud2: cv2.fillPoly(F,[(np.float32(p)*z).astype(int)],255)
    M=A>127; U=[]; K=lambda m,e=1.9,mi=260: konturer(m.astype(np.uint8)*255,e,mi); md=lambda m,k=11: cv2.medianBlur(m.astype(np.uint8)*255,k)>127
    C=cv2.cvtColor(I,cv2.COLOR_BGR2LAB).astype(np.float32); haar=(C[...,2]-128>9)|(g>105); H_=M&(F==0)
    if hy: haar=np.zeros((h,w),bool); haar[:int(hy*z)]=True
    U.append((K(md(M,15),2.6,2500),(13,24,35),0))
    T_=H_&~haar
    for i,(tr,f) in enumerate(troeje): U.append((K(md(T_&(g>tr)),2.2,400),f,.6+.6*i))
    for i,(tr,f) in enumerate(zip(hg,HF)): U.append((K(md(H_&haar&(cv2.GaussianBlur(g,(0,0),3.5)>tr),13),2.4,500),f,1+.9*i))
    for i,(tr,f) in enumerate(zip(fg[:4],HUDF)): U.append((K(md(M&(F>0)&(g>tr),11),1.9,300),f,2.0+.8*i))
    if laebe:
        x0,y0,x1,y1=[int(v*z) for v in laebe]; m=np.zeros((h,w),bool); a_=C[...,1]-128; u=cv2.GaussianBlur(a_,(0,0),3)[y0:y1,x0:x1]; yy,xx=np.mgrid[0:y1-y0,0:x1-x0]; el=((xx/(x1-x0)-.5)/.5)**2+((yy/(y1-y0)-.5)/.5)**2<.93; m[y0:y1,x0:x1]=(u>np.percentile(u,44))&el; L=cv2.morphologyEx(md(m,15).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))>0; U.append((K(L&(g>60),1.8,300),(176,38,44),6.2)); U.append((K(md(L&(g>np.percentile(g[L],72))),1.8,120),(206,72,72),6.9))
    for (cx,cy,r) in iris:
        m=np.zeros((h,w),np.uint8); c=(int(cx*z),int(cy*z)); cv2.circle(m,c,int(r*z),255,-1); syn=cv2.dilate((g>60).astype(np.uint8),np.ones((3,3)))>0; oj=np.zeros((h,w),np.uint8); cv2.ellipse(oj,c,(int(r*2.3*z),int(r*1.0*z)),0,0,360,255,-1); U.append((K((m>0)&(oj>0),1.,20),(58,106,142),5.4)); m2=np.zeros_like(m); cv2.circle(m2,c,int(r*.47*z),255,-1); U.append((K(m2>0,1.,10),(13,20,28),5.6)); m3=np.zeros_like(m); cv2.circle(m3,(c[0]-int(r*.3*z),c[1]-int(r*.35*z)),max(3,int(r*.22*z)),255,-1); U.append((K(m3>0,1.,4),(250,248,240),5.9))
    for b in ring or ():
        x0,y0,x1,y1=[int(v*z) for v in b]; m=np.zeros((h,w),bool); m[y0:y1,x0:x1]=((C[...,2]-128>24)&(C[...,0]>70))[y0:y1,x0:x1]; U.append((K(md(m,5),1.2,40),(216,168,80),7))
    json.dump(dict(lag=[(a,f,float(h_)) for a,f,h_ in U],s=1/d,dx=-float(x),dy=-float(y)),open(f'port/{navn}.json','w')); print(navn,[len(u[0]) for u in U])
if __name__=='__main__':
    n=sys.argv[1]
    if n=='hun':
        byg('hun','../ai/hun_front.png',(385,335,166),[(385,136),(318,142),(262,176),(228,226),(214,290),(192,284),(190,330),(206,420),(224,440),(246,520),(276,556),(276,590),(330,610),(385,614),(450,606),(500,580),(500,552),(524,520),(544,440),(566,420),(588,330),(586,284),(556,290),(540,226),(506,176),(450,142)],(310,484,462,548),[(302,335,16),(469,335,16)],[(210,415,242,468),(536,415,570,468)])
    if n=='kryds':
        byg('kryds','../ai/hun_kryds.png',(426,215,97),[(428,109),(385,118),(345,160),(326,200),(330,250),(345,307),(390,358),(425,371),(467,356),(509,301),(524,250),(537,205),(525,160),(480,120)],(380,300,478,334),[(377.5,215,9.5),(474.5,215,9.5)],[(305,255,328,290),(510,255,532,290)],hud2=([(352,340),(350,470),(422,563),(499,480),(505,340)],[(154,582),(196,580),(301,742),(230,732),(160,640)],[(659,578),(706,595),(627,742),(570,761),(561,697)]),fl=1.,troeje=((17,(24,42,57)),(34,(40,62,80)),(60,(70,94,112))))
    if n=='hun2':
        byg('hun2','../ai/hun_blink.png',(385,335,166),[(385,136),(318,142),(262,176),(228,226),(214,290),(192,284),(190,330),(206,420),(224,440),(246,520),(276,556),(276,590),(330,620),(385,628),(450,616),(500,580),(500,552),(524,520),(544,440),(566,420),(588,330),(586,284),(556,290),(540,226),(506,176),(450,142)],None,[(302,335,16),(469,335,16)],[(210,415,242,468),(536,415,570,468)])
    if n=='eks':
        byg('eks','../ai/eks.png',(385.5,370,165),[(390,182),(300,196),(232,232),(212,270),(208,345),(165,328),(156,360),(178,440),(208,482),(226,492),(246,560),(300,632),(380,670),(400,670),(470,627),(522,560),(540,478),(572,472),(602,400),(607,340),(585,324),(555,350),(552,270),(530,206),(470,186)],(330,532,445,588),[(303,372,13),(468,368,13)],hud2=([(256,565),(252,690),(400,856),(520,730),(532,640),(524,560),(385,668)],),hg=(40,74,112),fg=(44,92,142,186),troeje=((34,(40,62,80)),(66,(80,106,122)),(130,(214,206,192))),hy=500,HF=[(74,50,36),(112,76,52),(150,108,74)])
