"""python3 film.py ark ud.jpg t0 t1 trin [kol] | bil t ud.png | vid a b ud.mp4"""
import sys,subprocess,time
from scA import *
from txt import tekster,TX
try: from scB import *
except ImportError as e: print('uden scB:',e)
try: from scC import *
except ImportError as e: print('uden scC:',e)
G=globals()
def ov_sne(A,B,p): return sneskyl(A if p<.5 else B,p/.5 if p<.5 else (1-p)/.5,0. if p<.5 else 180.,2,p*.3)
def ov_frost(A,B,p): return frost(A if p<.5 else B,(p/.5)*1.15 if p<.5 else (1-(p-.5)/.5)*1.15,5,.86)
OV=[('v0',None,-9,-9),('v3',ov_rotor,5.98,6.24),('v4',ov_hul,8.48,8.74),('v5',ov_gitter,10.14,10.46),('v6',ov_zoom,12.66,12.94),('v7',ov_flip,14.54,14.76),('v8',ov_sne,16.58,16.86),('v9',lambda A,B,p:pisk(A,None,B,None,p,1),19.22,19.44),('v10',lambda A,B,p:splint(A,B,p,3,.5,.62,.9),20.97,21.40),('v11',ov_ring,24.98,25.34),('v12',ov_bland,29.52,29.84),('v13',ov_regn,32.96,33.36),('v14',ov_blaa,35.62,36.0),('v15',ov_riv,37.72,38.10),('v16',ov_frost,40.24,40.60),('v17',ov_strim,42.20,42.56),('v18',ov_op,43.84,44.06),('v19',ov_sedler,45.24,45.62),('v20',ov_skub,46.76,46.98),('v21',None,48.95,48.95),('v22',ov_blad,50.50,50.74),('v23',ov_fold,51.96,52.28),('v24',None,54.76,54.76)]
EXT=dict(v6='t6')
def verden(t):
    i=max(j for j,q in enumerate(OV) if t>=q[2]);n,f,a,b=OV[i]
    if f is None or t>=b: return G[n](t)
    return f(G[OV[i-1][0]](t),G[n](t),(t-a)/(b-a))
def aktiv(t): i=max(j for j,q in enumerate(OV) if t>=q[2]);return OV[i][0],(OV[i-1][0] if t<OV[i][3] and i else None)
NOTE='POV: du åbner en pakke Kold Sport'
def lag_(I,t):
    """note og vandmaerke"""
    s=Sk();c=s.c;t=t if t<54 else t-TOT;a=lin(t,.10,.34)*(1-lin(t,3.72,4.02))
    if a>0:
        st=50;w=bred(NOTE,'sofia',st)+76;h=94;k=.90+.10*back(lin(t,.10,.40),1.6);c.save();c.translate(W/2,648);c.scale(k,k);rekt(c,-w/2,-h/2,w,h,(.03,.03,.035),.92*a,24);tk(c,NOTE,0,cap('sofia')*st/2,'sofia',st,(1,1,1),a);c.restore()
    m=P_((0,0,0),.30);m.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5));skriv(c,'RAPFRADK',W/2,H/2+15,'archivo',30,m,.30);skriv(c,'RAPFRADK',W/2,H/2+14,'archivo',30,P_((1,1,1),.36),.30)
    return s
def billede(i):
    t=(i+.5)/FPS;I=verden(t);n,g=aktiv(t)
    for q in{n,g}-{None}:
        if q in EXT: G[EXT[q]](I,t)
    r=ryst(t,[(q[1],.9) for b in TX if b[0]-.1<t<b[1]+.2 for r in b[2] for q in r[0] if r[2]>150]);tekster(I,t,r[0]*600,r[1]*600);o=slut(I,i);s=lag_(I,t);a=s.S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType);al=a[...,3:].astype(np.float32)/255;ys=np.where(al[...,0].max(1)>0)[0]
    if len(ys): y0,y1=ys.min(),ys.max()+1;o[y0:y1]=(o[y0:y1]*(1-al[y0:y1])+a[y0:y1,:,:3]*al[y0:y1]+.5).astype(np.uint8)
    return o
if __name__=='__main__':
    m=sys.argv[1]
    if m=='ark':
        t0,t1,tr=map(float,sys.argv[3:6]);K_=int(sys.argv[6]) if len(sys.argv)>6 else 8;a=[];T=time.time()
        for t in np.arange(t0,t1,tr): d=cv2.resize(billede(int(round(t*FPS))),(270,480),interpolation=cv2.INTER_AREA).copy();cv2.putText(d,'%.2f'%(int(round(t*FPS))/FPS),(5,14),0,.42,(255,255,0),1);a.append(d)
        print('%.2f s/bil'%((time.time()-T)/len(a)))
        while len(a)%K_: a.append(np.zeros_like(a[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(a[i:i+K_]) for i in range(0,len(a),K_)])[:,:,::-1],[1,90])
    elif m=='bil': cv2.imwrite(sys.argv[3],billede(int(round(float(sys.argv[2])*FPS)))[:,:,::-1])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv444p',sys.argv[4]],stdin=subprocess.PIPE);T=time.time()
        for i in range(a,b):
            p.stdin.write(billede(i).tobytes())
            if (i-a)%20==19: print(i,'%.2fs/bil'%((time.time()-T)/(i-a+1)),flush=True)
        p.stdin.close();p.wait();print('faerdig',flush=True)
