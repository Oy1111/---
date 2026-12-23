import OpenEXR,os,cv2,numpy as np,sys,glob
def laes(f): return OpenEXR.File(f).channels()['RGBA'].pixels[...,[2,1,0,3]].astype(np.float32)
if __name__=='__main__':
    fs=sorted(glob.glob(sys.argv[1]));a=[]
    for f in fs:
        i=laes(f);al=i[...,3:];c=i[...,:3]
        if len(a)<3: print(os.path.basename(f),i.shape,'max',c.max().round(2),'p50 i anden',np.median(c[al[...,0]>.9],0).round(3) if (al>.9).any() else None)
        v=c+(1-al)*.05;v=np.ascontiguousarray(np.clip(v,0,1)**(1/2.2)*255).astype(np.uint8);cv2.putText(v,os.path.basename(f)[:-4],(6,18),0,.5,(255,255,255),1);a.append(v)
    k=int(sys.argv[3]) if len(sys.argv)>3 else 6
    while len(a)%k: a.append(np.zeros_like(a[0]))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(a[i:i+k]) for i in range(0,len(a),k)]),[1,88])
