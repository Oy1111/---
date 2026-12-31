#!/usr/bin/env python3
"""ÆGTE KLIP FRA MUSIKVIDEOEN (brugeren 2026-12-31: "så den også bruger videoer fra musikvideoen, hvis sangen har musikvideo").
  python3 stile/musikvideo.py "Kunstner - Titel" mappe [antal]     finder sangens egen musikvideo, ellers kunstnerens andre
  python3 stile/musikvideo.py --fil video.mp4 mappe                 det samme for en video, brugeren har sendt
Henter Apples officielle smagsprøve: 30 sekunder i op til 1080p, uden login. (YouTube beder om login herfra, og det går vi ikke uden om.)
Finder alle klip i videoen og skriver  mappe/mv1.m4v, mv1_klip.json (start, slut, bevægelse, lys) og mv1_ark.jpg (ét billede pr. klip med tiden på).
SE på arket: er det den rigtige kunstner? Er ansigter slørede eller maskerede i videoen, så bliver de ved med det."""
import sys,os,re,json,time,unicodedata,subprocess,urllib.request,urllib.parse,numpy as np,cv2
def norm(s): return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',s.lower().replace('æ','ae').replace('ø','oe').replace('å','aa')).encode('ascii','ignore').decode()).strip()
class Optaget(Exception): pass      # Apple svarede ikke. Det er IKKE det samme som, at der ingen musikvideo er
VENT=(0,6,15,30)
def soeg(q,land):
    u='https://itunes.apple.com/search?'+urllib.parse.urlencode(dict(term=q,entity='musicVideo',country=land,limit=50))
    for v in VENT:                                       # Apple siger 403, når der er spurgt for meget (ca. 20 gange i minuttet). Så venter vi
        time.sleep(v)
        try: return json.load(urllib.request.urlopen(u,timeout=20))['results']
        except Exception as e: fejl=e
    raise Optaget(f'Apple svarer ikke lige nu ({fejl})')
def find(navn):
    k,_,t=navn.partition(' - '); ks=[norm(x) for x in re.split(r',|&| x | feat\.? | ft\.? ',k) if x.strip()]; t=norm(re.sub(r'\(.*?\)','',t)); R=[]; set_=set()
    for q in dict.fromkeys([(ks[0]+' '+t).strip(),k.split(',')[0].strip()]):
        for land in ('dk','us'):
            for x in soeg(q,land):
                a=norm(x['artistName']+' '+x['trackName'])
                if not x.get('previewUrl') or x['trackId'] in set_ or not any(re.search(r'\b'+re.escape(n)+r'\b',a) for n in ks): continue
                set_.add(x['trackId']); n=norm(x['trackName']); R.append(((3 if t and (t==n or n.startswith(t)) else 0)+sum(n2 in norm(x['artistName']) for n2 in ks),x))
            if any(p>=3 for p,_ in R): break
        if any(p>=3 for p,_ in R): break
    return sorted(R,key=lambda r:-r[0])
def klip(f,ud):
    c=cv2.VideoCapture(f); fps=c.get(5) or 25; S=[];L=[]
    while True:
        ok,I=c.read()
        if not ok: break
        S.append(cv2.resize(I,(96,54),interpolation=cv2.INTER_AREA).astype(np.float32))
    # mørke videoer: løft hvert billede til samme lysstyrke, ellers er et klip i mørket kun 2-3 trin stort og bliver overset
    N=[np.clip(s/255,0,1)**.5 for s in S]; N=[(s-s.mean())/(s.std()+.03) for s in N]; g=[cv2.GaussianBlur(s,(0,0),2) for s in N]
    d=np.array([0]+[np.abs(a-b).mean() for a,b in zip(S,S[1:])]); r=np.array([0]+[1-float((a*b).mean()/np.sqrt((a*a).mean()*(b*b).mean()+1e-9)) for a,b in zip(g,g[1:])])
    med=np.array([np.median(np.r_[r[max(0,i-9):i],r[i+1:i+10]]) for i in range(len(r))]); K=[0]
    for i in range(1,len(r)):
        if r[i]>max(.16,4.5*med[i]) and r[i]>=r[max(0,i-2):i+3].max() and i-K[-1]>=5: K.append(i)
    K.append(len(S)); O=[];A=[]
    for a,b in zip(K,K[1:]):
        if b-a<6: continue
        m=(a+b)//2; O.append(dict(start=round(a/fps,2),slut=round(b/fps,2),laengde=round((b-a)/fps,2),bevaegelse=round(float(d[a+1:b].mean()),1),lys=round(float(S[m].mean()),0)))
        c.set(1,m); I=cv2.resize(c.read()[1],(320,180),interpolation=cv2.INTER_AREA); s=f'{a/fps:.1f}-{b/fps:.1f}'; cv2.putText(I,s,(6,20),0,.55,(0,0,0),4,16); cv2.putText(I,s,(6,20),0,.55,(0,255,255),1,16); A.append(I)
    json.dump(O,open(ud+'_klip.json','w'),indent=0); A+=[np.zeros((180,320,3),np.uint8)]*(-len(A)%6); cv2.imwrite(ud+'_ark.jpg',np.vstack([np.hstack(A[i:i+6]) for i in range(0,len(A),6)]))
    print(f'  {ud}: {len(O)} klip, {int(c.get(3))}x{int(c.get(4))}, {len(S)/fps:.1f} s, {fps:.0f} billeder/s -> {ud}_ark.jpg')
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2: sys.exit(__doc__)
    if a[0]=='--fil': os.makedirs(a[2],exist_ok=True); klip(a[1],a[2]+'/mv1'); sys.exit()
    os.makedirs(a[1],exist_ok=True)
    try: R=find(a[0])
    except Optaget as e: sys.exit(f'{e}. Det betyder IKKE, at sangen ingen musikvideo har. Byg videre, og kør den igen om et par minutter.')
    n=int(a[2]) if len(a)>2 else 2
    if not R: sys.exit('INGEN MUSIKVIDEO hos Apple. Brug billeder fra link.py og rapper.py, eller bed brugeren sende musikvideoen som fil (og kør --fil).')
    egen=R[0][0]>=3; print('SANGENS EGEN MUSIKVIDEO:' if egen else 'Sangen har ingen musikvideo hos Apple. Kunstnerens andre videoer (tjek, at det er den rigtige kunstner):')
    for i,(p,x) in enumerate(R[:8]): print(f"  {'*' if i<(1 if egen else n) else ' '} {x['artistName']} - {x['trackName']} ({x.get('releaseDate','')[:4]})")
    for i,(p,x) in enumerate(R[:1 if egen else n]):
        f=f'{a[1]}/mv{i+1}.m4v'; urllib.request.urlretrieve(x['previewUrl'],f); klip(f,f'{a[1]}/mv{i+1}')
    print('Kredit: musikvideoen tilhører kunstneren og pladeselskabet. Klip ligger kun i videoen, ikke i repoet.')
