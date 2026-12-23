"""Henter CC0-teksturer og -modeller fra Poly Haven."""
import json,os,sys,urllib.request,concurrent.futures as cf
PH=os.environ.get('VASK',os.path.dirname(os.path.abspath(__file__))+'/arbejde')+'/ph'
def j(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'curl/8'}),timeout=30))
def ned(u,d):
    if os.path.exists(d) and os.path.getsize(d)>0: return d
    os.makedirs(os.path.dirname(d),exist_ok=True);r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'curl/8'}),timeout=60).read();open(d,'wb').write(r);return d
def tex(n,res='2k'):
    f=j(f'https://api.polyhaven.com/files/{n}');o={}
    for a,b in(('Diffuse','diff'),('Rough','rough'),('nor_gl','nor'),('AO','ao'),('Displacement','disp')):
        if a in f: o[b]=ned(f[a][res]['jpg']['url'],f'{PH}/t/{n}/{b}.jpg')
    return n,list(o)
def model(n,res='1k'):
    g=j(f'https://api.polyhaven.com/files/{n}')['gltf'][res]['gltf'];d=f'{PH}/m/{n}';ned(g['url'],f'{d}/{n}.gltf')
    for k,v in g['include'].items():
        k=os.path.normpath(k);assert not k.startswith(('..','/'));ned(v['url'],f'{d}/{k}')
    return n,'model'
if __name__=='__main__':
    T=[x for x in sys.argv[1].split(',') if x];M=[x for x in (sys.argv[2] if len(sys.argv)>2 else '').split(',') if x]
    with cf.ThreadPoolExecutor(8) as e:
        fs=[e.submit(tex,n) for n in T]+[e.submit(model,n) for n in M]
        for f in fs:
            try: print(*f.result())
            except Exception as x: print('FEJL',repr(x)[:160])
