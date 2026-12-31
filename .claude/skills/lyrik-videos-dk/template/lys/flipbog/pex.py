import sys,subprocess,os,concurrent.futures as cf
P=[f'{q}_{w}_{h}_{f}fps' for q,w,h in (('hd',1080,1920),('hd',1920,1080),('hd',1280,720),('sd',960,540)) for f in (25,30,24,50,60)]
def ok(u): 
    r=subprocess.run(['curl','-sI','-m','12','-o','/dev/null','-w','%{http_code}',u],capture_output=True,text=True).stdout; return r=='200'
def en(a):
    n,i=a.split('=')
    if n.startswith('f_'):
        f=f'fo/{n[2:]}.jpg'; subprocess.run(['curl','-sL','-m','40','-o',f,f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=1920']); return f'{n} foto {os.path.getsize(f)//1000} kB'
    f=f'kl/{n}.mp4'
    if os.path.exists(f): return n+' har'
    for p in P:
        for m in ((f'{i}-{p}',) if 1 else ()):
            u=f'https://videos.pexels.com/video-files/{i}/{m}.mp4'
            if ok(u): subprocess.run(['curl','-sL','-m','80','-o',f,u]); return f'{n} {p} {os.path.getsize(f)//1000000} MB'
    r=subprocess.run(['curl','-sIL','-m','12','-w','%{url_effective} %{http_code}','-o','/dev/null',f'https://www.pexels.com/download/video/{i}/'],capture_output=True,text=True).stdout
    return f'{n} IKKE FUNDET {r}'
with cf.ThreadPoolExecutor(10) as ex:
    for r in ex.map(en,sys.argv[1:]): print(r,flush=True)
