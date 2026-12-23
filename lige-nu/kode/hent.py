"""henter fotos og ting, alt CC0. python3 hent.py : 9 bladfotos (ambientCG) + 12 jordfotos (Poly Haven), det eneste filmen skal bruge.
python3 hent.py ting : ogsaa de 6 scannede modeller og himmellyset, som blender/ bruger til at lave ting/ om"""
import json,sys,os,subprocess,zipfile
from concurrent.futures import ThreadPoolExecutor as P
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../hent/');U=H+'ph/'
def c(u,f):
    os.makedirs(os.path.dirname(f),exist_ok=True)
    if os.path.exists(f) and os.path.getsize(f)>500: return 1
    return subprocess.run(['curl','-sfL','-m','300','--retry','3','-A','Mozilla/5.0','-o',f,u]).returncode==0
def info(n):
    assert c('https://api.polyhaven.com/files/'+n,U+n+'/f.json'),n;return json.load(open(U+n+'/f.json'))
def jord(n):
    d=info(n);return [(d[k]['2k']['jpg']['url'],U+n+'/'+ud+'.jpg') for k,ud in (('Diffuse','d'),('nor_gl','n'))]
def model(n):
    d=info(n);r=d['gltf'].get('1k') or d['gltf']['2k'];g=r['gltf'];o=[(g['url'],U+n+'/m.gltf')]
    for k,v in g['include'].items():
        assert '..' not in k and not k.startswith('/');o.append((v['url'],U+n+'/'+k))
    return o
def blad(n):
    z=H+'zip/%s.zip'%n;ud=H+'blad/%s/'%n[7:];assert c('https://ambientcg.com/get?file=%s_2K-JPG.zip'%n,z),n;os.makedirs(ud,exist_ok=True)
    with zipfile.ZipFile(z) as f:
        for m in f.namelist():
            if m.endswith(('_Color.jpg','_Opacity.jpg','_NormalGL.jpg')) and '/' not in m and '..' not in m: open(ud+m,'wb').write(f.read(m))
    return 1
B='LeafSet007 LeafSet008 LeafSet011 LeafSet012 LeafSet015 LeafSet021 LeafSet027 LeafSet028 LeafSet030'.split()
J='asphalt_02 clean_asphalt asphalt_04 concrete_pavement concrete_tiles_02 cobblestone_floor_08 leafy_grass sparse_grass grass_path_2 aerial_beach_01 pavement_04 square_concrete_pavers'.split()
M='digital_wrist_watch wall_clock dirty_football wine_bottles_01 rubber_boots plastic_monobloc_chair_01'.split() if 'ting' in sys.argv else []
with P(6) as p:
    b=p.map(blad,B);Q=[q for o in p.map(jord,J) for q in o]+[q for o in p.map(model,M) for q in o]
    if M: Q.append(('https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/autumn_park_1k.hdr',H+'hdri/autumn_park_1k.hdr'))
    R=list(p.map(lambda q:c(*q),Q));print(sum(b),'bladsaet,',sum(R),'af',len(Q),'filer');mangler=[q[1] for q,r in zip(Q,R) if not r]
if mangler: sys.exit('mangler: %s'%mangler)
