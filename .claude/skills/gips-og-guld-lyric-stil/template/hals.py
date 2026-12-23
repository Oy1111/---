"""hals.py SCENE a b [skridt] | hals.py test SCENE f f f – lukker hullet mellem krave og hals på kæmpen i færdige frames.
   Foret fra film.Giant.hals tegnes i 3D, testes mod framens egen dybde og får trøjens farve. Originalen gemmes i fr/SCENE/org/."""
import sys; A=sys.argv[1:]; sys.argv=['w','x']; from warp import *
import math,shutil
R=math.radians; GS=26.; GP=np.array([0,10.,-27.6]); n=96
TA=[-90,-60,-45,-30,-15,0,15,30,45,60,90]; TR=[.070,.072,.0755,.083,.0885,.093,.0955,.0945,.095,.095,.095]; TZ=[1.600,1.598,1.593,1.588,1.578,1.565,1.550,1.534,1.525,1.518,1.512]
def ss(x): x=min(max(x,0.),1.); return x*x*(3-2*x)
def mix(a,b,w): return a+(b-a)*w
V_=[]
for j in range(7):
    for i in range(n):
        a=360*i/n-90; b_=a if a<=90 else 180-a; rc=float(np.interp(b_,TA,TR)); zc=float(np.interp(b_,TA,TZ)); w=ss((b_+70)/80)
        r_,z_=[(mix(.074,.106,w),1.455),(mix(.073,.103,w),mix(1.53,1.50,w)),(rc,zc-.006),(rc*.93,zc+.004),(rc*.84,zc-.004),(.058,zc-.020),(.053,1.612)][j]
        V_.append((r_*math.cos(R(a)),.02+r_*math.sin(R(a)),z_))
V_=np.array(V_)*GS+GP; SH=[.80,.70,.62,.66,.74,.80]          # lysere nede ved trøjen, mørkere oppe under kraven
Q=[(j,j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(6) for i in range(n)]
CH=np.array([(x,-.165,z) for x in(-.09,-.075,-.06,-.045,-.03,-.015,0,.015,.03,.045,.06,.075,.09) for z in(1.525,1.51,1.50,1.49,1.48,1.47,1.45,1.42)])*GS+GP
def proj(c,p): return to_px(c[2],tf(c[1],[p[:,0],p[:,1],p[:,2]]))
def patch(d,f,I,Z):
    c=cam(d); x,y,z=proj(c[f],V_)
    if z.min()<1 or x.max()<4 or x.min()>W-4 or y.max()<4 or y.min()>H-4: return None
    I4=[2*n+n//4,2*n+3*n//4,2*n]; u0,w0,_=proj(c.get(f-1,c[f]),V_[I4]); u1,w1,_=proj(c.get(f+1,c[f]),V_[I4]); mo=float(np.hypot(u1-u0,w1-w0).max())*.25; k=1-min(max((mo-1.6)/1.6,0),1); patch.mo=mo   # i hurtig kamerafart er hullet sløret væk
    if k<=0: return None
    cx,cy,cz=proj(c[f],CH); L=[]
    for a,b,q in zip(cx,cy,cz):
        a,b=int(a),int(b)
        if 2<a<W-3 and 2<b<H-3 and abs(Z[b,a]-q)<2.2:
            e=I[b-1:b+2,a-1:a+2].reshape(-1,3).mean(0)
            if e.max()-e.min()<.10*e.max()+3: L.append(e)     # kun trøje, ikke guld
    if len(L)<3: return None
    col=np.median(L,0); x0,x1,y0,y1=max(0,int(x.min())-3),min(W,int(x.max())+4),max(0,int(y.min())-3),min(H,int(y.max())+4); s=4; h,w=(y1-y0),(x1-x0); D4=np.zeros((h*s,w*s),f32); S4=np.zeros((h*s,w*s),f32)
    for j,*q in sorted(Q,key=lambda q:-z[list(q[1:])].mean()):
        q=list(q); P=np.stack([(x[q]-x0+.5)*s-.5,(y[q]-y0+.5)*s-.5],1); P=np.round(P*16).astype(np.int32); cv2.fillConvexPoly(D4,P,float(z[q].mean()),8,4); cv2.fillConvexPoly(S4,P,SH[j],8,4)
    Zc=Z[y0:y1,x0:x1]; Z4=cv2.resize(Zc,(w*s,h*s),interpolation=cv2.INTER_NEAREST); m4=((D4>0)&(Z4>D4+1.0)).astype(f32); a=cv2.resize(m4,(w,h),interpolation=cv2.INTER_AREA)
    if a.sum()<3: return None
    dr=cv2.resize((D4>0).astype(f32),(w,h),interpolation=cv2.INTER_AREA); S=cv2.resize(cv2.GaussianBlur(S4,(0,0),6)/np.maximum(cv2.GaussianBlur((D4>0).astype(f32),(0,0),6),1e-3),(w,h),interpolation=cv2.INTER_AREA)
    O=I.copy(); C_=O[y0:y1,x0:x1]; F=col[None,None]*S[...,None]; G=C_*(1-a[...,None])+F*a[...,None]
    rim=(cv2.dilate((a>.2).astype(np.uint8),np.ones((3,3),np.uint8))>0)&(a<.95)&(dr>.5); lo=cv2.erode(G,np.ones((3,3),np.uint8)); lo=np.maximum(lo,np.minimum(G,F*.85)); G=np.where(rim[...,None],np.minimum(G,lo*.5+np.minimum(G,F*1.05)*.5),G)
    O[y0:y1,x0:x1]=C_*(1-k)+G*k; Zn=Z.copy(); D1=cv2.resize(D4,(w,h),interpolation=cv2.INTER_NEAREST); q=a>.5; t=Zn[y0:y1,x0:x1]; t[q]=np.where(D1[q]>0,D1[q],t[q]); return O,Zn,float(a.sum())
def raw(p): q=OpenEXR.File(p); ch=q.channels(); k='V' if 'V' in ch else list(ch)[0]; return q.header(),k,np.array(ch[k].pixels)
if __name__=='__main__':
    if A[0]=='test':
        for f in map(int,A[2:]):
            I=cv2.imread(f'fr/{A[1]}/{f:05d}.jpg').astype(f32); r=patch(A[1],f,I,raw(f'fr/{A[1]}/{f:05d}_z.exr')[2].astype(f32)); print(f,None if r is None else round(r[2])); cv2.imwrite(f'test/h{f:05d}.jpg',np.clip(I if r is None else r[0],0,255).astype(np.uint8),[1,97])
    else:
        d,a,b=A[0],int(A[1]),int(A[2]); st=int(A[3]) if len(A)>3 else 1; os.makedirs(f'fr/{d}/org',exist_ok=True); N=[]
        for f in range(a,b,st):
            p=f'fr/{d}/{f:05d}.jpg'; q=f'fr/{d}/{f:05d}_z.exr'
            if not(os.path.exists(p) and os.path.exists(q)) or os.path.exists(f'fr/{d}/org/{f:05d}.jpg'): continue
            hd,k,z=raw(q); r=patch(d,f,cv2.imread(p).astype(f32),np.minimum(z.astype(f32),1e10))
            if r is None: continue
            shutil.copy2(p,f'fr/{d}/org/{f:05d}.jpg'); shutil.copy2(q,f'fr/{d}/org/{f:05d}_z.exr'); cv2.imwrite(p,np.clip(r[0],0,255).astype(np.uint8),[1,97]); OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{k:r[1].astype(np.float32)}).write(q); N.append(f)
        print('RETTET',d,len(N),N[:3],N[-3:])
