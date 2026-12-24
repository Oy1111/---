"""Søger rigtige, frie fotos af ting (til dias, papir, collage) i StockSnap (CC0) og Burst (fri til brug). Ca. 4 sekunder for otte søgninger.
    python3 stile/soeg_foto.py ark.jpg "suv=jeep" "oeje=eye" "celle=prison"      navn=engelsk søgeord. Se arket, og tag id'et fra listen
    StockSnap i stor størrelse: https://cdn.stocksnap.io/img-thumbs/960w/ID.jpg      Burst: https://burst.shopifycdn.com/photos/NAVN.jpg?width=1000&format=pjpg&exif=0&iptc=0
Openverse og Wikimedia svarer tit "for mange forespørgsler" herfra (2026-12-24). Blomster og dyr med rigtigt navn: api.inaturalist.org med photo_license=cc0."""
import sys,json,re,urllib.request,urllib.parse,concurrent.futures as cf
import numpy as np, cv2
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) lyric-tool/1.0'}
get=lambda u: urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=12).read()
def hent(u):
    try: return cv2.imdecode(np.frombuffer(get(u),np.uint8),1)
    except Exception: return None
def en(q):
    navn,o=q.split('=',1); U=[]
    try:
        for r in json.loads(get('https://stocksnap.io/api/search-photos/'+urllib.parse.quote(o)+'/relevance/desc/1'))['results'][:9]: U.append(('S '+r['img_id'],f"https://cdn.stocksnap.io/img-thumbs/280h/{r['img_id']}.jpg"))
    except Exception as e: print(navn,'S',e)
    try:
        h=get('https://www.shopify.com/stock-photos/photos/search?q='+urllib.parse.quote(o)).decode('utf8','ignore'); s=[]
        for x in re.findall(r'https://burst\.shopifycdn\.com/photos/([a-z0-9-]+)\.jpg',h):
            if x not in s: s.append(x)
        U+=[('B '+x,f'https://burst.shopifycdn.com/photos/{x}.jpg?width=373&format=pjpg&exif=0&iptc=0') for x in s[:9]]
    except Exception as e: print(navn,'B',e)
    return navn,U
with cf.ThreadPoolExecutor(8) as ex:
    L=list(ex.map(en,sys.argv[2:])); A=[(n,k,u) for n,U in L for k,u in U]; I=dict(zip([a[2] for a in A],ex.map(hent,[a[2] for a in A])))
n=9; R=[]
for navn,U in L:
    U=[(k,u) for k,u in U if I[u] is not None]; print(navn,' | '.join(f'{i}:{k}' for i,(k,_) in enumerate(U)))
    for q in range(0,max(1,len(U)),n):
        r=np.full((168,n*236,3),30,np.uint8)
        for i,(k,u) in enumerate(U[q:q+n]):
            im=I[u]; s=min(232/im.shape[1],164/im.shape[0]); a=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); r[2:2+a.shape[0],i*236+2:i*236+2+a.shape[1]]=a
            cv2.putText(r,f'{navn}{q+i}',(i*236+6,158),0,.55,(0,0,0),4,cv2.LINE_AA); cv2.putText(r,f'{navn}{q+i}',(i*236+6,158),0,.55,(60,240,255),1,cv2.LINE_AA)
        R.append(r)
cv2.imwrite(sys.argv[1],np.vstack(R),[1,86])
