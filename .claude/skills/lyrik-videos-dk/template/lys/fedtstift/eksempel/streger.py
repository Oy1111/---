import sys,os; MOTOR=os.path.dirname(os.path.dirname(os.path.realpath(__file__))); TING=os.path.join(MOTOR,'../../ting'); sys.path[:0]=[MOTOR,TING]
import cv2,numpy as np,traek as T,seddel,skia,os
def ydre(m,k=1.,mindst=400):
    """omridset af masken som lange strøg"""
    c,_=cv2.findContours((cv2.GaussianBlur(m,(0,0),2)>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); return [T.glat(np.vstack([q[:,0],q[:20,0]]).astype(np.float32),6.)*k for q in sorted(c,key=len,reverse=True) if len(q)>mindst][:1]
def beskaer(I,m,luft=.06):
    y,x=np.where(m>.5); a,b,c,d=x.min(),x.max(),y.min(),y.max(); l=int(luft*(b-a)); a,b,c,d=max(0,a-l),min(I.shape[1],b+l),max(0,c-l),min(I.shape[0],d+l); return I[c:d,a:b],m[c:d,a:b],(a,c)
def lav(n,I,m=None,graense=.3,minl=16,maks=70,omr=True,s=2.2):
    of=(0,0)
    if m is not None: I,m,of=beskaer(I,m)
    S,o=T.fra_foto(I,m,graense,1024,minl,maks,s=s)
    if m is not None and omr: S=ydre(m)+S
    S=[(p+of).astype(np.float32) for p in S]; T.gem(f'st/{n}.npz',S); print(n,len(S),int(sum(map(len,S)))); T.vis([p-of for p in S],*I.shape[:2],f'st/{n}.png')
F='../fo/'; g=lambda f:cv2.imread(f,0).astype(np.float32)/255; v=sys.argv[1:]
FO=TING+'/maerker/foto/'
def fo(n): a=cv2.imread(FO+n+'.webp',-1); m=a[...,3].astype(np.float32)/255; return (a[...,:3]*m[...,None]+235*(1-m[...,None])).astype(np.uint8),m
if 'jet' in v: lav('jet',cv2.imread(F+'jet.jpg'),g(F+'jet_m.png'),maks=60)
if 'yacht' in v:
    m=np.zeros((3911,2200),np.float32); m[2150:3050,60:2140]=g(F+'yk_m.png'); lav('yacht',cv2.imread(F+'yacht.jpg'),m,.30,34,24)
if 'sed' in v: a=seddel.billede(1000).toarray(colorType=skia.kBGRA_8888_ColorType); m=a[...,3:]/255.; lav('sed',(a[...,:3]*m+128*(1-m)).astype(np.uint8),None,.35,20,90,s=1.4)
if 'merc' in v: lav('merc',*fo('mercedes'),.2,14,60)
if 'rolex' in v: lav('rolex',*fo('rolex'),.3,18,70)
if 'bil' in v: I=cv2.imread('../rap/yt/tjep_0.jpg')[150:560,380:920]; I=cv2.resize(I,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); lav('bil',I,None,.25,18,60)
if 'wood' in v:
    I=cv2.imread('../rap/yt/woodstock_0.jpg'); x,y=int(.42*1280-371),int(.52*720-272); I=cv2.resize(I[y:y+545,x:x+742],(844*3,620*3),interpolation=cv2.INTER_CUBIC); S,o=T.fra_foto(I,None,.32,1280,26,75); S=[(p/3).astype(np.float32) for p in S]; T.gem('st/wood.npz',S); T.vis(S,620,844,'st/wood.png'); print('wood',len(S))
