import numpy as np
from PIL import Image
def aniso(n,ry,rx,seed):
    r=np.random.default_rng(seed); g=r.random((ry,rx))
    return np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((n,n),Image.BICUBIC)).astype(float)/255
def save(a,name):
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('public/tex/'+name,optimize=True)
def wood(N,planks,base,seed,vertical=False,contrast=1.0,jointdark=.5):
    yy,xx=np.mgrid[0:N,0:N]/N
    out=np.zeros((N,N,3))
    streak=aniso(N,160,6,seed)*0.45+aniso(N,400,12,seed+1)*0.35+aniso(N,60,3,seed+2)*0.2
    warp=aniso(N,8,4,seed+3)
    for p in range(planks):
        r=np.random.default_rng(seed*10+p)
        m=(yy>=p/planks)&(yy<(p+1)/planks)
        fr=r.uniform(18,34); ph=r.uniform(0,6)
        rings=np.sin((yy*fr+warp*r.uniform(1.5,3.5)+ph)*2*np.pi)*0.5+0.5
        rings=rings**3
        tone=r.uniform(0.85,1.12)
        v=(0.68+0.18*streak+0.16*rings*contrast)*tone
        # knot
        if r.random()<0.6:
            kx,ky=r.uniform(.1,.9),(p+r.uniform(.3,.7))/planks
            d=np.sqrt(((xx-kx)*3)**2+((yy-ky)*planks*0.9)**2)
            v=v*(1-0.35*np.exp(-d*d*30))+0.06*np.sin(d*60)*np.exp(-d*4)
        for k in range(3): out[...,k]=np.where(m,base[k]*v,out[...,k])
    joint=(np.abs(((yy*planks+0.5)%1)-0.5)<0.006)
    out*= (1-jointdark*joint)[...,None]
    if vertical: out=np.transpose(out,(1,0,2))
    return out
save(wood(512,4,(158,100,56),1),'bench.png')
save(wood(512,3,(86,52,30),2,jointdark=.6),'floor.png')
save(wood(512,4,(70,40,22),3,vertical=True,jointdark=.6),'panel.png')
print('ok')
