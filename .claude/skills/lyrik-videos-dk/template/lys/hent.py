"""henter CC0-materialer fra Poly Haven og ambientCG: python3 -I hent.py MAPPE model:navn tex:navn:2k hdri:navn acg:Ice003"""
import urllib.request,json,os,sys,zipfile,io
from concurrent.futures import ThreadPoolExecutor as P
UD=sys.argv[1]
def g(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=120).read()
        except Exception as e: err=e
    raise err
J=[]
def plan(a):
    q=a.split(':');r=[]
    if q[0]=='model':
        f=json.loads(g('https://api.polyhaven.com/files/'+q[1]))['gltf'];k=q[2] if len(q)>2 else '2k';m=(f.get(k) or f[sorted(f)[0]])['gltf'];r=[(m['url'],f'm/{q[1]}/{q[1]}.gltf')]+[(v['url'],f'm/{q[1]}/{p}') for p,v in m['include'].items()]
    elif q[0]=='tex':
        f=json.loads(g('https://api.polyhaven.com/files/'+q[1]));k=q[2] if len(q)>2 else '2k'
        for m,s in (('Diffuse','diff'),('nor_gl','nor'),('Rough','rough'),('Displacement','disp'),('AO','ao')):
            if m in f: r.append((f[m][k]['jpg']['url'],f't/{q[1]}_{s}.jpg'))
    elif q[0]=='hdri':
        f=json.loads(g('https://api.polyhaven.com/files/'+q[1]));r=[(f['tonemapped']['url'],f'h/{q[1]}.jpg'),(f['hdri'][q[2] if len(q)>2 else '1k']['hdr']['url'],f'h/{q[1]}.hdr')]
    elif q[0]=='acg': r=[(f'https://ambientcg.com/get?file={q[1]}_{q[2] if len(q)>2 else "2K"}-JPG.zip',f'z/{q[1]}')]
    return r
def s(j):
    f=os.path.join(UD,j[1])
    if os.path.exists(f): return
    d=g(j[0]);os.makedirs(os.path.dirname(f),exist_ok=True)
    if j[1].startswith('z/'):
        z=zipfile.ZipFile(io.BytesIO(d));os.makedirs(f,exist_ok=True)
        for n in z.namelist():
            if n.lower().endswith('.jpg') and '/' not in n and '..' not in n:
                b=z.read(n);open(os.path.join(f,n),'wb').write(b)
                for m,e in (('_Color.','diff'),('_NormalGL.','nor'),('_Roughness.','rough'),('_Displacement.','disp'),('_AmbientOcclusion.','ao')):          # samme navne som Poly Haven, saa Mat('Rubber004') virker
                    if m in n: os.makedirs(os.path.join(UD,'t'),exist_ok=True);open(os.path.join(UD,'t',f'{j[1][2:]}_{e}.jpg'),'wb').write(b)
    else: open(f,'wb').write(d)
def sikker(f,j):
    try: f(j)
    except Exception as e: print('FEJL',j,repr(e)[:160])
with P(8) as p:
    for r in p.map(lambda a:(plan(a) if True else []),sys.argv[2:]): J+=r
    list(p.map(lambda j:sikker(s,j),J))
print('hentet',len(J),'filer')
