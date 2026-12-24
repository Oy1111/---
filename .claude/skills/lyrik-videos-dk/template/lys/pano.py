import cv2,numpy as np,sys
def udsnit(f,az,el,fov,w=540,h=960):
    I=cv2.imread(f);H,W=I.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);F=.5*h/np.tan(np.radians(fov)/2);d=np.stack([(x-w/2)/F,-(y-h/2)/F,np.ones_like(x)],2);e=np.radians(el);dy=d[...,1]*np.cos(e)+np.sin(e);dz=np.cos(e)-d[...,1]*np.sin(e);a=np.arctan2(d[...,0],dz)+np.radians(az);v=np.arctan2(dy,np.hypot(d[...,0],dz))
    return cv2.remap(I,((a/(2*np.pi)+.5)%1*W).astype(np.float32),((.5-v/np.pi)*H).astype(np.float32),cv2.INTER_AREA,borderMode=cv2.BORDER_WRAP)
if __name__=='__main__':
    R=[]
    for n,A in (('hansaplatz',(0,40,-40)),('cobblestone_street_night',(-90,-40,20,60)),('golden_bay',(0,))): 
        for a in A: q=udsnit(f'hent/h/{n}.jpg',a,20,75,360,640);cv2.putText(q,f'{n[:12]} {a}',(5,20),0,.6,(255,255,255),2);R.append(q)
    cv2.imwrite('pano.jpg',np.hstack(R),[1,85])
