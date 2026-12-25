"""python3 pak.py UDMAPPE [navne ...] : pakker studiets npz-filer som webp til skillets template/ting/oppefra. <navn>.webp = seks lys oven paa hinanden (8 bit), <navn>-a.webp = B 0, G hoejde, R alfa.
Rolige ting gemmes med kvadratrod. Ting med skarpe glimt (metal, glas) gemmes med logaritme, saa glimtet ikke bliver skaaret af. maal.json = pixel pr. cm, lysmax, hoejde og maal i cm"""
import sys,os,json,glob,numpy as np,cv2
HER=os.path.dirname(os.path.abspath(__file__)); SRC=os.environ.get('STUD',os.path.join(HER,'ud')); UD=sys.argv[1]; NA=sys.argv[2:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob(os.path.join(SRC,'*.npz')))]; mf=os.path.join(UD,'maal.json'); M=json.load(open(mf)) if os.path.exists(mf) else {}
for n in NA:
    d=np.load(os.path.join(SRC,n+'.npz')); K=np.clip(d['K'].astype(np.float32),0,None); A=np.clip(d['A'].astype(np.float32),0,1); Z=np.clip(d['Z'].astype(np.float32),0,None); m=float(np.clip(np.percentile(K.max(-1),99.998),.6,60.)); zm=float(max(Z.max(),.05)); h,w=A.shape; lg=m>3
    I=(np.log1p(20*np.minimum(K,m))/np.log1p(20*m) if lg else np.sqrt(np.clip(K/m,0,1))).reshape(6*h,w,3)[...,::-1]; cv2.imwrite(os.path.join(UD,n+'.webp'),(I*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90 if lg else 88]); cv2.imwrite(os.path.join(UD,n+'-a.webp'),(np.dstack([np.zeros((h,w)),Z/zm,A])*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,101])
    M[n]=dict(ppc=float(d['ppc']),lys=round(m,4),kode='log' if lg else 'rod',hoej=round(zm,3),b=round(w/float(d['ppc']),2),h=round(h/float(d['ppc']),2))
json.dump(M,open(mf,'w'),indent=1,sort_keys=True); print(len(M),'ting,',sum(q['kode']=='log' for q in M.values()),'med log')
