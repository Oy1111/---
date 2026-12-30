import json,sys,urllib.request,urllib.parse,concurrent.futures as cf
def g(u):
    for _ in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25))
        except Exception as e: err=e
    return {'fejl':str(err)}
def soeg(q,n=12):
    d=g('https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':f'collection:prelinger AND ({q})','rows':n,'output':'json'})+'&fl[]=identifier&fl[]=title&fl[]=year&fl[]=downloads&sort[]=downloads+desc')
    return d.get('response',{}).get('docs',[])
def filer(i):
    d=g('https://archive.org/metadata/'+i); 
    return [(f['name'],f.get('width'),f.get('height'),round(int(f.get('size',0))/1e6),f.get('length')) for f in d.get('files',[]) if f['name'].lower().endswith(('.mp4','.mpeg','.mpg','.mov','.ogv','.mkv'))]
if __name__=='__main__':
    with cf.ThreadPoolExecutor(6) as p:
        qs=sys.argv[1:]
        for q,r in zip(qs,p.map(soeg,qs)):
            print('##',q)
            for d in r: print('  ',d['identifier'],'|',str(d.get('title'))[:60],'|',d.get('year'))
