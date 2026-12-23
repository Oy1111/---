"""henter kunstnerens egne covers (udgivet under navnet Benny Jamz) fra Deezer til udklippene: python3 -I hent.py mappe
Coverne er ophavsretligt beskyttede og ligger derfor ikke i repoet. De bruges kun som smaa sort-hvide udklip i videoen."""
import json,sys,os,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as T
D=sys.argv[1];os.makedirs(D,exist_ok=True);AID=5395257
def g(q): return u.urlopen(u.Request(q,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read()
A=json.loads(g(f'https://api.deezer.com/artist/{AID}/albums?limit=100'))['data'];J=[]
for n,w in(('1010','1010'),('fly','flytilstand'),('okay','okay'),('kenny','kenny'),('koldt','koldt'),('cali','calirose'),('jamo','jamo')):
    k=[a['md5_image'] for a in A if w in a['title'].lower()]
    if k: J.append((n,f'cover/{k[0]}'))
    else: print('fandt ikke',w)
J.append(('troeje',json.loads(g(f'https://api.deezer.com/artist/{AID}'))['picture_xl'].split('/images/')[1].rsplit('/',1)[0]))
def h(j):
    try: d=g(f'https://cdn-images.dzcdn.net/images/{j[1]}/1900x1900-000000-95-0-0.jpg');open(f'{D}/{j[0]}.jpg','wb').write(d);return j[0],len(d)
    except Exception as e: return j[0],'FEJL '+str(e)
for r in T(6).map(h,J): print(*r)
