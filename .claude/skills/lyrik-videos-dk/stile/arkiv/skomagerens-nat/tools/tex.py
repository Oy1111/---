# Genererer teksturer til værkstedet (tileable via wrap-noise)
import numpy as np
from PIL import Image, ImageFilter
rng=np.random.default_rng(7)
def noise(n,scale,seed):
    r=np.random.default_rng(seed)
    g=r.random((scale,scale))
    im=Image.fromarray((g*255).astype(np.uint8)).resize((n,n),Image.BICUBIC)
    # wrap: tile 3x3 and crop to make tileable smoothing
    return np.asarray(im).astype(float)/255
def fbm(n,seed,octs=((4,.5),(8,.25),(16,.15),(32,.1))):
    a=np.zeros((n,n))
    for i,(s,w) in enumerate(octs): a+=noise(n,s,seed+i)*w
    return a/sum(w for _,w in octs)
def save(a,name,mode='RGB'):
    Image.fromarray(np.clip(a,0,255).astype(np.uint8),mode).save('public/tex/'+name,optimize=True)
N=512
yy,xx=np.mgrid[0:N,0:N]/N
# 1 bænkplade: lyst/varmt egetræ, planker på langs (vandret)
f=fbm(N,1); g=fbm(N,11,((2,.6),(6,.4)))
grain=np.sin((yy*38+f*3.2+g*1.5)*2*np.pi)*0.5+0.5
fine=noise(N,256,5)*0.5+np.sin((yy*220+f*9)*2*np.pi)*0.25
plank=((yy*4)%1<0.012)*1.0
base=np.stack([150,96,52]).reshape(3,1,1)
c=base*(0.72+0.22*grain+0.12*fine-0.25*plank)
c[0]+=18*f; c[1]+=8*f
save(np.transpose(c,(1,2,0)),'bench.png')
# 2 gulv: mørke brede gulvbrædder
f=fbm(N,21)
grain=np.sin((yy*26+f*2.5)*2*np.pi)*0.5+0.5
plank=((yy*3)%1<0.01)*1.0; joint=(((xx+np.floor(yy*3)*0.37)%1)<0.006)*1.0
base=np.stack([78,48,28]).reshape(3,1,1)
c=base*(0.7+0.3*grain+0.2*noise(N,128,3)-0.45*plank-0.45*joint)
save(np.transpose(c,(1,2,0)),'floor.png')
# 3 vægpaneler (mørk valnød lodret)
f=fbm(N,31)
grain=np.sin((xx*30+f*2.8)*2*np.pi)*0.5+0.5
panel=(((xx*4)%1)<0.015)*1.0
base=np.stack([62,36,20]).reshape(3,1,1)
c=base*(0.75+0.25*grain+0.15*noise(N,200,8)-0.5*panel)
save(np.transpose(c,(1,2,0)),'panel.png')
# 4 puds (varm kalk, plettet)
f=fbm(N,41,((3,.4),(9,.3),(27,.2),(81,.1)))
c=np.stack([196,170,134]).reshape(3,1,1)*(0.78+0.3*f)
save(np.transpose(c,(1,2,0)),'plaster.png')
# 5 ruskind/nubuck (grå værdi omkring 128, til overlay)
n1=noise(N,256,51); n2=noise(N,512,52); n3=fbm(N,53)
a=128+(n1-0.5)*60+(n2-0.5)*50+(n3-0.5)*70
save(np.stack([a,a,a],-1),'suede.png')
# 6 pap (skoæske)
f=fbm(N,61); stripe=np.sin(xx*N/3*np.pi)*0.5+0.5
c=np.stack([176,128,78]).reshape(3,1,1)*(0.85+0.15*f+0.04*stripe+0.06*(noise(N,256,62)-.5))
save(np.transpose(c,(1,2,0)),'cardboard.png')
# 7 læderhud (glat, mørkere, med årer)
f=fbm(N,71); v=np.abs(np.sin((xx*5+yy*3+f*4)*np.pi))
c=np.stack([120,62,30]).reshape(3,1,1)*(0.75+0.25*f+0.08*(v<0.08))
save(np.transpose(c,(1,2,0)),'hide.png')
print('ok')
