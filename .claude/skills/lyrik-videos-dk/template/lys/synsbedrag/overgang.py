"""overgangene. Foer snittet aendres den gamle scene, efter snittet kommer den nye ind. Alt i lineaert lys, teksten ligger ovenpaa og er altid skarp"""
from syn import *
import s1
blodt=lambda a:(lambda q:q*q*(3-2*q))(np.clip(a,0,1))
def aff(L,M):return cv2.warpAffine(L,f32(M),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def om(z,rot,cx,cy):c,s=z*math.cos(rot),z*math.sin(rot);return [[c,-s,cx-c*cx+s*cy],[s,c,cy-s*cx-c*cy]]
def snit(z0,z1,r0,r1,cx,cy,L,n=5):return sum(aff(L,om(mix(z0,z1,i/(n-1)),mix(r0,r1,i/(n-1)),cx,cy)) for i in range(n))/n
FOER={'whip':.10,'op':.10,'zoom':.12,'drej':.12,'sluk':.07}
def foer(type_,k,L,p):
    """k 0..1 frem mod snittet"""
    e=k*k
    if type_ in('whip','op'):
        d=e*(W if type_=='whip' else H)*.55*p.get('r',1);b=int(20+d and abs(d)*.35)|1;M=[[1,0,-d],[0,1,0]] if type_=='whip' else [[1,0,0],[0,1,-d]];q=aff(L,M);return cv2.blur(q,(b,1) if type_=='whip' else (1,b))
    if type_=='zoom':z=1+e*p.get('z',1.6);return snit(z,z*(1+.16*e),0,0,p.get('x',540),p.get('y',1080),L)
    if type_=='drej':r=p.get('r',1)*e*.9;return snit(1+.25*e,1+.3*e,r,r*1.25,540,1030,L)
    if type_=='sluk':return L*(1-k)**2
    return L
EFTER_={'whip':.16,'op':.16,'zoom':.16,'drej':.18,'iris':.24,'flis':.30,'striber':.26,'skyd':.22,'taage':.36,'blink':.16,'taend':.12}
def efter(type_,k,L,gl,p):
    """k 0..1 efter snittet. gl() giver det sidste billede af den gamle scene"""
    e=ud(k)
    if type_ in('whip','op'):
        d=(1-e)*(W if type_=='whip' else H)*.5*p.get('r',1);b=int(1+abs(d)*.4)|1;M=[[1,0,d],[0,1,0]] if type_=='whip' else [[1,0,0],[0,1,d]];return cv2.blur(aff(L,M),(b,1) if type_=='whip' else (1,b))
    if type_=='zoom':z=1+(1-e)*p.get('ind',.35);return snit(z,z*(1+.10*(1-e)),0,0,540,1080,L)
    if type_=='drej':r=-p.get('r',1)*(1-e)*.7;return snit(1+.3*(1-e),1+.36*(1-e),r,r*1.25,540,1030,L)
    if type_=='taend':return L*(.25+.75*k)
    if type_=='iris':
        R=p.get('r0',30)+e*e*2300 if False else p.get('r0',30)*(1-k)+2200*k**1.7;d=np.hypot(X-p['x'],(Y-p['y'])*p.get('h',1.));m=np.clip((R-d)/3+.5,0,1)[...,None];ra=np.exp(-np.abs(d-R)/16)[...,None]*.25*(1-k);return gl()*(1-m)*(1-.5*k)+L*m+ra*VARM
    if type_=='flis':
        b,h=206.,150.;r=np.floor((Y-30)/h);o=np.array([0,.27,.5,.27])[r.astype(int)%4];c=np.floor(X/b+o);t=(c*.9+(12-r)*.35+((c*7+r*3)%3)*.5)/11.;f=np.clip((k*1.55-t)/.28,0,1);g=X/b+o-c;m=(np.abs(g-.5)<.5*np.sin(f*math.pi/2)**.8+1e-3)*(f>0);return np.where(m[...,None],L*(.35+.65*f)[...,None],gl())
    if type_=='striber':
        n=6;b=W/n;O=gl()*(1-.6*k)
        for i in range(n):
            f=ud(kl(k*1.7-i*.12));d=int((1-f)*H)*(1 if i%2 else -1);x0,x1=int(i*b),int((i+1)*b)
            if d>=0 and d<H:O[d:,x0:x1]=L[:H-d,x0:x1]
            elif -d<H:O[:H+d,x0:x1]=L[-d:,x0:x1]
        return O
    if type_=='skyd':
        rx,ry=p['r'];dx,dy=int((1-e)*W)*rx,int((1-e)*H)*ry;G=gl();return aff_sort(L,dx,dy)+aff_sort(G,dx-W*rx,dy-H*ry)
    if type_=='taage':
        import s3
        q=s3.taage()[:,300:300+W];m=blodt((k*1.7-.35-q)/.35)[...,None];return gl()*(1-m)+L*m
    if type_=='blink':R=1000*e;q=np.clip(1-((X-540)/1100)**2,0,1);return L*np.clip((R*q-np.abs(Y-1060)+30)/60,0,1)[...,None]
    return L
def aff_sort(L,dx,dy):return cv2.warpAffine(L,f32([[1,0,dx],[0,1,dy]]),(W,H),flags=cv2.INTER_NEAREST)
