"""fotos -> plader på 1350 x 2400 (billedet selv er de midterste 1080 x 1920). navn: (fil, cx, cy, højde som brøkdel af fotoets højde, drejning, sort, hvid, gamma, toploft)"""
import cv2,numpy as np,sys
PW,PH=1350,2400; F='../fo/'
def plade(fil,cx,cy,hf,rot=0.,kant='fyld',farve=False):
    I=cv2.imread(F+fil+'.jpg'); h,w=I.shape[:2]; k=PH/(hf*h); M=cv2.getRotationMatrix2D((cx*w,cy*h),rot,k); M[:,2]+=(PW/2-cx*w,PH/2-cy*h)
    q=cv2.warpAffine(I,M,(PW,PH),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE if kant=='fyld' else cv2.BORDER_CONSTANT)
    v=cv2.warpAffine(np.full((h,w),255,np.uint8),M,(PW,PH))
    if kant=='sort':          # bløde kanter ud i det sorte
        e=cv2.erode(v,np.ones((3,3),np.uint8),iterations=60); e=cv2.GaussianBlur(e,(0,0),45)[...,None]/255.; q=(q*e).astype(np.uint8)
    return q,M
def toning(g,s,h,ga,top=.0):
    """sort-hvid: sort- og hvidpunkt, gamma, og mørkere øverst til teksten"""
    x=np.clip((g.astype(np.float32)/255-s)/(h-s),0,1)**ga; x=x*x*(3-2*x)*.45+x*.55
    if top: y=np.linspace(0,1,PH)[:,None].astype(np.float32); x=x*(1-top*np.clip(1-(y-.10)/.42,0,1)**1.2)
    return x
P={ # fil cx cy hf rot | sort hvid gamma top | loft
'haand':('haand',.475,.50,1.02,0,'fyld',.02,.80,.95,.0,.95),
'telefon':('telefon',.527,.385,1.25,0,'fyld',.03,1.05,1.25,.55,.80),
'blok':('blok',.47,.50,.98,0,'fyld',.02,.62,.95,.0,.80),
'kasse':('kasse',.47,.50,.98,0,'fyld',.04,.95,1.35,.5,.80),
'loeb':('loeb',.62,.55,.9,0,'fyld',.05,.95,1.5,.45,0.9),
'venner':('venner',.50,.20,1.60,0,'sort',.03,.85,1.1,.0,.85),
'kalender':('kalender',.53,.50,1.,0,'fyld',.10,1.05,1.9,.45,0.78),
'is':('is',.43,.47,2.05,0,'sort',.03,.72,.9,.0,.98),
'ski':('ski',.52,.46,.92,0,'fyld',.15,1.05,2.0,.45,0.82),
'dame':('dame',.435,.42,1.0,0,'fyld',.05,1.0,1.7,.40,0.86),
'dronning':('dronning',.545,.46,1.25,-18,'sort',.03,.95,1.15,.0,.85),
'tacho':('tacho',.47,.42,.80,0,'fyld',.02,.85,1.0,.0,.95),
'moenter':('moenter',.44,.50,1.,0,'fyld',.02,.92,1.1,.35,.90),
'baenk':('baenk',.55,.52,.96,0,'fyld',.02,.95,1.15,.35,.90),
'fisker':('fisker',.56,.50,1.,0,'fyld',.05,1.05,1.75,.45,0.9),
'bon':('bon',.52,.50,1.,-9,'fyld',.10,1.05,1.9,.45,0.82),
'line':('line',.42,.52,.95,0,'fyld',.05,.75,1.2,.30,.72),
'hund':('hund',.60,.50,1.,0,'fyld',.05,1.0,1.55,.40,0.95),
'bus1':('bus1',.47,.50,.99,0,'fyld',.015,.55,.80,.0,.92),
'svane':('svane',.50,.46,.90,0,'fyld',.05,1.0,1.5,.40,.80),
'skak':('skak',.555,.50,1.,0,'fyld',.02,.92,1.05,.30,.88),
'yacht':('yacht',.43,.60,.62,0,'fyld',.05,1.0,1.4,.40,.80),
}
if __name__=='__main__':
    A=[]
    for n in (sys.argv[1:] or P):
        f,cx,cy,hf,rot,kant,s,h,ga,top,loft=P[n]; q,M=plade(f,cx,cy,hf,rot,kant); cv2.imwrite(f'pl/{n}_f.jpg',q,[1,95]); g=toning(cv2.cvtColor(q,6),s,h,ga,top)*loft; cv2.imwrite(f'pl/{n}.png',(g*255).astype(np.uint8)); np.save(f'pl/{n}_M.npy',M)
        a=cv2.resize((g*255).astype(np.uint8),(270,480),interpolation=3); a=cv2.cvtColor(a,8); cv2.rectangle(a,(27,48),(242,431),(0,200,255),1)
        for y in range(0,480,40): cv2.putText(a,str(y*5),(0,y+4),0,.28,(0,200,255),1)
        for x in range(0,270,40): cv2.putText(a,str(x*5),(x,10),0,.28,(0,200,255),1)
        cv2.putText(a,n,(100,470),0,.5,(0,255,120),1); A.append(a)
    while len(A)%8: A.append(A[0]*0)
    cv2.imwrite('pl/ark.jpg',np.vstack([np.hstack(A[i:i+8]) for i in range(0,len(A),8)]))
