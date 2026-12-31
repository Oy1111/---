"""udklip af de store billeder, bolden og bundtet. python3 pynt2.py klip|bold|bundt|troeje"""
import sys,os,cv2,numpy as np,math
S=os.environ.get('LYS_ROD',os.getcwd())+'/'; W=S+'w/'; SK=os.path.normpath(os.path.join(os.path.dirname(os.path.realpath(__file__)),'..','..','..','..'))+'/'; sys.path[:0]=[SK+'stile',SK+'template/ting']; f32=np.float32
def klip():
    from rapper import fri
    for n,f in dict(don='op/ud/don.png',flaske='ai/flaske.png',sabel='ai/sabel.png',troeje0='ai/troeje.png',hat='ai/hat.png',label='ai/label.png',sjakal='ai/sjakal.png').items():
        if os.path.exists(S+f): cv2.imwrite(W+n+'.png',fri(cv2.imread(S+f))); print(n)
    I=cv2.imread(S+'op/ud/skorpion.png'); g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(f32); a=np.clip((150-g)/60,0,1); a=cv2.GaussianBlur(a,(0,0),1.2); n,l,st,_=cv2.connectedComponentsWithStats((a>.4).astype(np.uint8)); ok=np.isin(l,[i for i in range(1,n) if st[i,4]>250]); a*=cv2.dilate(ok.astype(np.uint8),np.ones((9,9),np.uint8)); cv2.imwrite(W+'skorpion.png',np.dstack([I,(a*255).astype(np.uint8)]))
def bold(n=640,fr=48):
    """fodbold: 12 sorte femkanter og 20 hvide sekskanter, rullet hele vejen rundt på fr billeder. Rigtig form, syninger og læder"""
    p=(1+5**.5)/2; V=np.array([(0,a,b*p) for a in(1,-1) for b in(1,-1)]+[(a,b*p,0) for a in(1,-1) for b in(1,-1)]+[(b*p,0,a) for a in(1,-1) for b in(1,-1)],float); V/=np.linalg.norm(V[0])
    H=[]; 
    for i in range(12):
        for j in range(i+1,12):
            for k in range(j+1,12):
                if min(V[i]@V[j],V[i]@V[k],V[j]@V[k])>.4: q=V[i]+V[j]+V[k]; H.append(q/np.linalg.norm(q))
    H=np.array(H); assert len(H)==20; C=np.vstack([V,H]).astype(f32)
    y,x=np.mgrid[:n,:n].astype(f32); x=(x-n/2+.5)/(n/2-3); y=(y-n/2+.5)/(n/2-3); r2=x*x+y*y; z=np.sqrt(np.clip(1-r2,0,1)); N=np.dstack([x,y,z]); a=np.clip((1-np.sqrt(r2))*(n/2-3)+.5,0,1)
    rg=np.random.default_rng(3); T=cv2.GaussianBlur(rg.standard_normal((1024,1024)).astype(f32),(0,0),1.6); T/=T.std(); T2=cv2.GaussianBlur(rg.standard_normal((512,512)).astype(f32),(0,0),14); T2/=T2.std()
    ak=np.array((.94,.34,0)); ak/=np.linalg.norm(ak); O=[]
    for i in range(fr):
        th=2*math.pi*i/fr; c,s=math.cos(th),math.sin(th); K=np.array([[0,-ak[2],ak[1]],[ak[2],0,-ak[0]],[-ak[1],ak[0],0]]); R=np.eye(3)+s*K+(1-c)*K@K; Q=N@R.astype(f32)       # punktet i boldens eget rum
        D=Q@C.T; D[...,:12]*=.9395/.9342*1.0; d5=D[...,:12].max(-1); d6=np.partition(D[...,12:],18,-1); h1,h2=d6[...,19],d6[...,18]; k5=.0135+0*d5
        fem=np.clip((d5-h1+.012)/.010,0,1); sy=np.minimum(np.abs(d5-h1+.007),np.where(d5>h1,9,h1-h2)); som=np.exp(-(sy/.0065)**2); kant=np.exp(-(sy/.03)**2)
        u=((np.arctan2(Q[...,0],Q[...,2])/np.pi*.5+.5)*1023).astype(np.float32); v=((Q[...,1]*.5+.5)*1023).astype(np.float32); te=cv2.remap(T,u,v,cv2.INTER_LINEAR); t2=cv2.remap(T2,u*.5,v*.5,cv2.INTER_LINEAR)
        L=np.array((-.50,-.62,.60)); L/=np.linalg.norm(L); nl=np.clip(N@L.astype(f32)+te*.012-kant*.05,0,1); hv=L+(0,0,1); hv/=np.linalg.norm(hv); sp=np.clip(N@hv.astype(f32),0,1)**38
        al=(.80*(1-fem)+.018*fem)*(1+.03*te+.05*t2)*(1-.72*som); I=al*(.10+1.05*nl**.9)+sp*.16*(1+.4*te)+.05*al*np.clip(N[...,1],0,1); I*=(.55+.45*np.clip(z*1.6,0,1)); O.append((np.clip(I,0,1.2)/1.2*65535).astype(np.uint16))
    np.savez(W+'bold.npz',I=np.array(O),a=(a*255).astype(np.uint8)); print('bold',O[0].shape)
    s=[cv2.resize((np.power(np.clip(O[j]/65535.*1.2,0,1),1/2.2)*255).astype(np.uint8),(300,300),interpolation=3) for j in (0,6,12,20)]; cv2.imwrite(W+'bold.jpg',np.hstack(s))
def bundt():
    """100 tusindlapper med banderole, set skråt oppefra: toppen er sedlen i perspektiv, siden er papirkanter"""
    I=cv2.imread(SK+'assets/penge/udklip/seddel-1000.png'); I=I[...,:3]; w,h=620,264; sh,top=118,96; O=np.zeros((top+sh,w,4),f32); hh,ww=I.shape[:2]; ind=46
    M=cv2.getPerspectiveTransform(f32([(0,0),(ww,0),(ww,hh),(0,hh)]),f32([(ind,0),(w-ind,0),(w,top),(0,top)])); T=cv2.warpPerspective(cv2.resize(I,(ww,hh)),M,(w,top+sh),flags=cv2.INTER_AREA).astype(f32); ma=cv2.warpPerspective(np.full((hh,ww),255,np.uint8),M,(w,top+sh),flags=cv2.INTER_LINEAR).astype(f32)
    rg=np.random.default_rng(1); s=np.zeros((sh,w,3),f32); nl=34
    for i in range(nl):
        y0,y1=int(i*sh/nl),int((i+1)*sh/nl); c=rg.uniform(.78,1.0)*f32((206,208,222)) if rg.random()>.3 else rg.uniform(.7,.9)*f32((150,150,214)); s[y0:y1]=c; s[y0:y0+1]*=.62
        d=rg.integers(0,5); s[y0:y1,:d]=-1; s[y0:y1,w-d:]=-1 if d else s[y0:y1,w-d:]
    n=cv2.GaussianBlur(rg.standard_normal((sh,w)).astype(f32),(0,0),6,sigmaY=.6); s=np.where(s<0,s,s*(1+.10*n[...,None]/n.std())*np.linspace(1.0,.72,sh)[:,None,None]); al=(s[...,0]>=0).astype(f32)*255; s=np.maximum(s,0)
    O[...,:3]=T; O[...,3]=ma; O[top:,:,:3]=s; O[top:,:,3]=al
    b0,b1=int(w*.42),int(w*.58); t0,t1=int(ind+(w-2*ind)*.42),int(ind+(w-2*ind)*.58); B=np.zeros((top+sh,w),np.uint8); cv2.fillPoly(B,[np.int32([(t0,0),(t1,0),(b1,top),(b0,top)])],255,cv2.LINE_AA); C=np.zeros_like(B); C[top:,b0:b1]=255
    for m,c in ((B,(236,238,240)),(C,(205,208,212))): k=m[...,None]/255.; O[...,:3]=O[...,:3]*(1-k)+f32(c)*k
    O=np.ascontiguousarray(np.clip(O,0,255).astype(np.uint8)); cv2.putText(O,'100.000',(b0+5,top+68),cv2.FONT_HERSHEY_DUPLEX,.62,(40,40,60,255),1,cv2.LINE_AA); cv2.imwrite(W+'bundt.png',O); print('bundt',O.shape)
def troeje():
    import skia
    I=cv2.imread(W+'troeje0.png',-1); h,w=I.shape[:2]; S_=skia.Surface(w,h); c=S_.getCanvas(); c.clear(0); tf=skia.Typeface.MakeFromFile(SK+'template/ting/ttf/anton.ttf'); P=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF); K=skia.Paint(AntiAlias=True,Color=0xFF0B0B0B,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join)
    HV=skia.Paint(AntiAlias=True,Color=0xFFF2F0EA,Style=skia.Paint.kStroke_Style,StrokeWidth=15,StrokeJoin=skia.Paint.kRound_Join); RO=skia.Paint(AntiAlias=True,Color=0xFFC8202A); K.setStrokeWidth(30)
    for o,y,st in (('MESSI',352,104),('10',772,400)):
        f=skia.Font(tf,st); b=f.measureText(o); [c.drawString(o,w*.505-b/2,y,f,q) for q in (K,HV,RO)]
    T=S_.toarray(colorType=skia.kBGRA_8888_ColorType).astype(f32); g=cv2.cvtColor(I[...,:3],cv2.COLOR_BGR2GRAY).astype(f32); fold=cv2.GaussianBlur(g,(0,0),3)-cv2.GaussianBlur(g,(0,0),26); fold=np.clip(fold,-16,16); mx,my=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); T=cv2.remap(T,mx+fold*.35,my+fold*.2,cv2.INTER_LINEAR); a=T[...,3:]/255; J=I.copy().astype(f32); J[...,:3]=J[...,:3]*(1-a)+T[...,:3]*np.clip(.86+fold[...,None]*.014,.4,1.05)*a; cv2.imwrite(W+'troeje.png',np.clip(J,0,255).astype(np.uint8)); print('troeje')
if __name__=='__main__':
    for m in sys.argv[1:]: globals()[m]()
