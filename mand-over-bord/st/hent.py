"""cd ph && python3 ../st/hent.py modelnavn,modelnavn teksturnavn,teksturnavn : henter fra Poly Haven (CC0) til ph/m og ph/t"""
import json,sys,os,urllib.request,concurrent.futures as cf
H={'User-Agent':'lyric-video-builder/1.0'}
def aab(u,t): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=t)
def j(u): return json.load(aab(u,30))
def hent(u,p):
    if os.path.exists(p) and os.path.getsize(p)>0: return
    os.makedirs(os.path.dirname(p),exist_ok=True); d=aab(u,60).read(); open(p,'wb').write(d)
op=[]
def model(n,res='2k'):
    f=j('https://api.polyhaven.com/files/'+n)['gltf']; r=res if res in f else sorted(f)[0]; g=f[r]['gltf']; op.append((g['url'],'m/%s/%s'%(n,os.path.basename(g['url']))))
    for k,v in g['include'].items(): op.append((v['url'],'m/%s/%s'%(n,k)))
def tekst(n,res='2k'):
    f=j('https://api.polyhaven.com/files/'+n)
    for k in ('Diffuse','nor_gl','Rough','Displacement','AO'):
        if k in f and res in f[k]: q=f[k][res]; e='jpg' if 'jpg' in q else 'png'; op.append((q[e]['url'],'t/%s/%s.%s'%(n,k,e)))
M=sys.argv[1].split(',') if sys.argv[1] else []; T=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else []
def prov(f,n):
    try: f(n); return n,'ok'
    except Exception as e: return n,str(e)[:80]
with cf.ThreadPoolExecutor(12) as ex:
    R=list(ex.map(lambda n:prov(model,n),M))+list(ex.map(lambda n:prov(tekst,n),T)); print([r for r in R if r[1]!='ok'])
    B=list(ex.map(lambda q:prov(lambda _:hent(*q),q[1]),op)); print(len(op),'filer; fejl:',[b for b in B if b[1]!='ok'])
