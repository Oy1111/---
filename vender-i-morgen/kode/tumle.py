"""renderer tromlen: 'tom' (24 billeder = 120 grader) eller 'toej' (simuleret toej). python3 tumle.py tom|toej fra til trin spp px"""
import sys;from plader import *
sl,a,b,st,spp,pxs=sys.argv[1],*[int(x) for x in sys.argv[2:7]];ud=K+'/seq';os.makedirs(ud,exist_ok=True)
reset();h=tromle();drej('pak2',[(.30,.02),(.262,.030),(.250,.034),(.247,.040)],mats()['gummi'],(0,0,DZ),seg=160)
areal('I',(0,.012,DZ+.150),(0,.33,DZ-.10),.16,.03,1.3);areal('I',(-.25,-.55,DZ+.40),(0,.2,DZ),.35,.35,5.);areal('I',(.45,-.5,DZ-.1),(0,.2,DZ),.2,.4,1.2)
cam((0,-.78,DZ),(0,0,DZ),mm=36*.78/.352,f=0,b=pxs,h=pxs);s=bpy.context.scene
if sl=='toej':
    d=np.load(K+'/tumle.npz');P,F,Mi,an=d['P'],d['F'],d['M'],d['ang']
    hv=M('hvidt',(.74,.74,.72),.62,tex='waffle_pique_cotton',ts=.16,farve=False,nor=.5,sheen=.15);ro=M('roedsok',(.78,.085,.022),.60,tex='terry_cloth',ts=.10,farve=False,nor=.8,sheen=.2);gr=M('hvidt2',(.62,.64,.66),.62,tex='cotton_jersey',ts=.12,farve=False,nor=.6,sheen=.15)
    me=bpy.data.meshes.new('toej');me.from_pydata([(0,0,0)]*P.shape[1],[],[tuple(int(i) for i in t) for t in F]);o=ob('toej',me,None,(0,0,DZ),kant=0)
    for m in(hv,gr,hv,ro): me.materials.append(m)
    me.polygons.foreach_set('material_index',Mi.astype(np.int32));m1=o.modifiers.new('g','SMOOTH');m1.factor=.5;m1.iterations=2;m2=o.modifiers.new('s','SUBSURF');m2.levels=m2.render_levels=2;m3=o.modifiers.new('t','SOLIDIFY');m3.thickness=.0022;m3.offset=0
for i in range(a,b,st):
    if sl=='toej': me.vertices.foreach_set('co',P[i].ravel());me.update();h.rotation_euler=(0,-float(an[i]),0)
    else: h.rotation_euler=(0,2*math.pi/3*i/24,0)
    render(f'{sl}{i:03d}',['I'],spp=spp,ud=ud)
