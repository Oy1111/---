# Pexels efter nummer, ogsaa de nye adresser: python3 pex2.py mappe navn=ID ...
import sys,subprocess,os,concurrent.futures as cf
ud=sys.argv[1]
def en(a):
    n,i=a.split('='); f=f'{ud}/{n}.mp4'
    if os.path.exists(f): return n+' har'
    u=subprocess.run(['curl','-sIL','-m','20','-o','/dev/null','-w','%{url_effective}',f'https://www.pexels.com/download/video/{i}/'],capture_output=True,text=True).stdout
    if 'videos.pexels' not in u: return f'{n}={i} IKKE FUNDET {u}'
    subprocess.run(['curl','-sL','-m','90','-o',f,u]); return f'{n} {u.rsplit("/",1)[1]} {os.path.getsize(f)/1e6:.1f} MB'
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(en,sys.argv[2:]): print(r,flush=True)
