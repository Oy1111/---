#!/usr/bin/env python3
"""Finder brugerens EGNE sange i repoet, på alle grene, uden at hente grenene (brugeren arbejder fra flere konti, så lyden ligger spredt).
  python3 stile/hent_sang.py                     liste over alle lydfiler: gren, sti, størrelse
  python3 stile/hent_sang.py "larry" mappe       henter lyden og ordtiderne (timing, tekst, words) til mappe/<projekt>/
Bagefter: ord med tider ligger næsten altid i *timing.ts eller *-tekst.js. Tjek dem mod lyden, for i nogle projekter begynder lydfilen midt i sangen.
"""
import base64,json,os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
REPO=re.search(r'([\w.-]+/[\w.-]+?)(?:\.git)?$',subprocess.run(['git','remote','get-url','origin'],capture_output=True,text=True).stdout.strip()).group(1)
def api(p): r=subprocess.run(['gh','api',f'repos/{REPO}/{p}'],capture_output=True,text=True); return json.loads(r.stdout) if r.returncode==0 and r.stdout else None
def grene():
    L=[]
    for n in range(1,9):
        q=api(f'branches?per_page=100&page={n}') or []; L+=[(b['name'],b['commit']['sha']) for b in q]
        if len(q)<100: break
    return L
def trae(b): t=api(f'git/trees/{b[1]}?recursive=1') or {}; return b[0],[(q['path'],q['sha'],q.get('size',0)) for q in t.get('tree',[]) if q['type']=='blob']
def hent(sha,ud): os.makedirs(os.path.dirname(ud),exist_ok=True); open(ud,'wb').write(base64.b64decode(api(f'git/blobs/{sha}')['content']))
def main():
    a=sys.argv[1:]; soeg=a[0].lower() if a else ''; mp=a[1] if len(a)>1 else None
    with T(8) as p: TR=list(p.map(trae,grene()))
    set_,F=set(),[]
    for g,L in TR:
        for q,s,z in L:
            if re.search(r'\.(mp3|m4a|wav|aac|ogg)$',q,re.I) and z>150000 and s not in set_ and soeg in q.lower() and not re.search(r'sfx|/beat\d*\.|voice',q,re.I): set_.add(s); F.append((g,q,s,z,L))
    for g,q,s,z,_ in F: print(f'{z/1e6:5.1f} MB  {g:44s} {q}')
    print(len(F),'lydfiler på',len(TR),'grene')
    if not mp: return
    J=[]
    for g,q,s,z,L in F:
        rod=q.split('/')[0]; m=os.path.join(mp,rod); J.append((s,os.path.join(m,os.path.basename(q))))
        J+=[(s2,os.path.join(m,p[len(rod)+1:].replace('/','_'))) for p,s2,z2 in L if p.startswith(rod+'/') and z2<400000 and 'node_modules' not in p and re.search(r'(timing|ord|words|lyric|tekst|lines)[^/]*\.(ts|js|json|txt)$',p,re.I)]
    with T(6) as p: list(p.map(lambda j:hent(*j),dict((u,(s,u)) for s,u in J).values()))
    print('hentet:',*sorted({u for _,u in J}),sep='\n  ')
if __name__=='__main__': main()
