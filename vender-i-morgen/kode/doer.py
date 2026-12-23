"""doeren gaar op (A) og holdet kommer ind (B). python3 doer.py A|B fra til trin spp skala"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../../.claude/skills/lyrik-videos-dk/template/traesnit/fig')
import fabrik
from plader import *
sl,a,b,st,spp=sys.argv[1],*[int(x) for x in sys.argv[2:6]];sk=float(sys.argv[6]);ud=K+'/seq';os.makedirs(ud,exist_ok=True)
reset();fabrik._M.clear()
W,HH=1.72,2.10;mv=M('kvaeg',(.56,.57,.53),.6,tex='painted_plaster_wall',ts=1.7,farve=False,nor=.9,kontrast=.8);so=M('kvaeg2',(.17,.23,.22),.42,tex='painted_plaster_wall',ts=1.3,farve=False,nor=.8,kontrast=.6)
for x0,x1,z0,z1 in((-3,-W/2,0,3),(W/2,3,0,3),(-W/2,W/2,HH,3)):
    boks('v',x1-x0,.18,z1-z0,((x0+x1)/2,.09,(z0+z1)/2),mv,0)
    if z0==0: boks('s',x1-x0,.004,1.15,((x0+x1)/2,-.002,.575),so,0)
fr=M('karm2',(.13,.15,.15),.4,smudge=.2)
for x in(-W/2,W/2): boks('k',.07,.22,HH+.05,(x,.08,HH/2),fr,.004)
boks('k',W+.14,.22,.07,(0,.08,HH+.02),fr,.004)
g=M('gulv',(.27,.265,.25),.34,tex='concrete_floor_02',ts=1.5,farve=False,nor=.35,kontrast=.6,coat=.35);gulvplan('g',-3,3,-6,5,0,g);gulvplan('l',-3,3,-6,.0,2.95,M('loft',(.5,.5,.47),.8)).visible_shadow=False
dm=M('doerstaal',(.25,.31,.30),.34,smudge=.2,orange=.2,ao=.3);kr=mats()['krom'];LEAF=[]
for sg in(-1,1):
    e=bpy.data.objects.new('blad',None);bpy.context.collection.objects.link(e);e.location=(sg*W/2,.02,0);w=W/2-.004;c=-sg*w/2;D=[]
    wx,ww,z0,z1=-sg*w*.56,.24,1.02,1.72
    for p in((w,.045,z0-.01,c,(z0+.01)/2),(w,.045,HH-z1-.01,c,(HH+z1)/2-.005)): D.append(boks('b',p[0],p[1],p[2],(p[3],0,p[4]),dm,.003))
    l,r=sorted((0,-sg*w));D.append(boks('b',wx-ww/2-l,.045,z1-z0+.002,((l+wx-ww/2)/2,0,(z0+z1)/2),dm,.002));D.append(boks('b',r-wx-ww/2,.045,z1-z0+.002,((r+wx+ww/2)/2,0,(z0+z1)/2),dm,.002));D.append(plan('gl',wx-ww/2,wx+ww/2,z0,z1,0,glas_spejl('rudeglas',.8,.05)))
    D.append(boks('st',w*.82,.022,.030,(c,-.062,.97),kr,.008));D+=[boks('st',.03,.055,.05,(c+q*w*.38,-.035,.97),kr,.006) for q in(-1,1)]
    for o in D: o.parent=e
    LEAF.append((e,sg))
gruppe('S',plan('himmel',-5,5,-.5,5,4.6,lys('himmel',s=5.)));sol('S',(.05,-.86,-.50),9.,.8);areal('S',(0,2.2,2.6),(0,-.4,.6),1.6,.5,60);areal('R',(-1.0,-2.2,2.8),(0,-1,.6),.1,1.3,26);areal('R',(1.2,-3.2,1.8),(0,0,1.),.6,.6,9)
HO=[]
if sl=='B':
    tr=M('holdtroeje',(.72,.10,.030),.8,sheen=.3);mk=M('moerktoej',(.030,.033,.040),.85,sheen=.3);bu=M('buks',(.05,.055,.07),.85,sheen=.2);hu=M('hud',(.23,.13,.085),.5);ha=M('haar',(.012,.010,.009),.6);sko=M('sko',(.62,.62,.60),.5)
    for i,(k,top,bund,hr,x,y,s_,ph) in enumerate((('hero','tee','bred','skaldet',0.,.0,1.,0.),('ven','hoodie','jogger','haette',-.44,.75,.985,.22),('ven','tee','jogger','skaldet',.46,.62,1.01,.55),('hero','hoodie','jogger','skaldet',-.20,1.55,1.02,.72),('ven','tee','bred','skaldet',.26,1.75,.97,.4))):
        t=time.time();f=fabrik.Fig(k,top=top,bund=bund,haar=hr,seed=i+1);m={fabrik.SK:hu,fabrik.TOP:tr if top=='tee' else mk,fabrik.BUN:bu,fabrik.SKO:sko,fabrik.HAAR:ha,fabrik.KRA:tr if top=='tee' else mk,fabrik.EX:mk,fabrik.EX2:mk}
        for o in f.c.mesh:
            for j,q in enumerate(o.data.materials): o.data.materials[j]=m.get(q.pass_index,mk)
        f.c.rig.scale=(s_,)*3;HO.append((f,x,y,ph));print('figur',i,'%.1fs'%(time.time()-t),flush=True)
cam((0,-4.7,1.32),(0,0,1.36),mm=43.5,f=4,fokus=(0,-.1,1.2))
if a==0: json.dump({'doer':[px((-W/2,0,HH)),px((W/2,0,HH)),px((W/2,0,0)),px((-W/2,0,0))]},open(f'{PL}/doer.json','w'))
from lib import walk
for i in range(a,b,st):
    t=i/15
    if sl=='A': k=min(1,i/9);k=1-(1-k)**2.2;an=104*k
    else: an=104
    for e,sg in LEAF: e.rotation_euler=(0,0,-sg*rad(an*(1 if sg<0 else .94)))
    for f,x,y,ph in HO:
        A,R,bob=walk(t*1.083+ph,.92);f.c.pose(A,R,(0,0,bob));f.c.place(x*(1+.25*max(0,min(1,(t+.3-y*.5)))),y+.55-1.35*t,0)
    render(f'doer{sl}{i:03d}',['S'] if i else ['S','R'],spp=spp,skala=sk,ud=ud)
