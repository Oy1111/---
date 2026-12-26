import re; import film as fi, numpy as np
P=[]; Z=[]
for i in range(fi.NB+2):
    t=(i/30)%fi.T; k=fi.kamera(t); k2=fi.kamera(((i+1)/30)%fi.T); a=np.array(k.p(k.x,k.y)[:2]); b=np.array(k2.p(k.x,k.y)[:2]); P.append(b-a); Z.append(k2.zoom/k.zoom-1)
P=np.array(P); v=np.hypot(*P.T); a=np.hypot(*np.diff(P,axis=0).T); print('fart px/billede: median %.1f  95%% %.1f  max %.1f ved %.2f s'%(np.median(v),np.percentile(v,95),v.max(),v.argmax()/30)); o=np.argsort(-a)[:14]; print('største ryk:',[(round(i/30,2),round(float(a[i]),1)) for i in sorted(o)]); print('zoom pr billede max %.3f ved %.2f'%(np.max(np.abs(Z)),np.argmax(np.abs(Z))/30)); print('søm:',v[fi.NB-2:fi.NB+2].round(1))
