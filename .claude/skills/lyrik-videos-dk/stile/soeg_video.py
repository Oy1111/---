import sys,subprocess,re,json
for q in sys.argv[1:]:
    t=subprocess.run(['curl','-s','-m','25','-G','https://www.youtube.com/results','--data-urlencode','search_query='+q,'-H','Accept-Language: da'],capture_output=True,text=True).stdout
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',t); print('==',q,len(t))
    if not m: continue
    J=json.loads(m[1]); R=[]
    def g(o):
        if isinstance(o,dict):
            if 'videoRenderer' in o: v=o['videoRenderer']; R.append((v['videoId'],v['title']['runs'][0]['text'],v.get('ownerText',{}).get('runs',[{}])[0].get('text'),v.get('lengthText',{}).get('simpleText')))
            for x in o.values(): g(x)
        elif isinstance(o,list):
            for x in o: g(x)
    g(J)
    for r in R[:16]: print(*r,sep=' | ')
