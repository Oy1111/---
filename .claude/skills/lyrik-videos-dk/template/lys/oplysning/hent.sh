i=$1; [ -s $i.mp4 ] && exit 0
n=$(curl -s -m 30 https://archive.org/metadata/$i | python3 -c "
import json,sys
f=[x for x in json.load(sys.stdin).get('files',[]) if x['name'].lower().endswith('.mp4') and int(x.get('width') or 0)>=600]
print(sorted(f,key=lambda x:int(x['size']))[0]['name'] if f else '')")
[ -z "$n" ] && { echo "INGEN $i"; exit 0; }
curl -sL -m 500 --retry 2 -o $i.tmp "https://archive.org/download/$i/$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$n")" && mv $i.tmp $i.mp4 && echo "ok $i $(du -m $i.mp4|cut -f1)MB" || echo "FEJL $i"
