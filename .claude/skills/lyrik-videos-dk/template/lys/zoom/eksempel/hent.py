"""alt det frie billedstof til Stor Mand: ROD=mappe python3 hent.py  ->  ROD/hent/ (13 fotos fra StockSnap, hænder fra Burst, Natural Earth, Aarhus fra OpenStreetMap)
Én fil ad gangen, og kun det, der mangler. Svarer et sted 403 eller 429, så vent, og prøv igen senere. Navnet i User-Agent er det samme, som stile/soeg_foto.py bruger"""
import os, sys, json, time, urllib.request
import xml.etree.ElementTree as ET
H = os.environ['ROD'] + '/hent/'; os.makedirs(H, exist_ok=True); UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) lyric-tool/1.0'}
SS = dict(ur='8NUXGZOM1G', dollar='WEGG2ISNTG', rister='0UTZ00FWC6', hus='GSHIXNLN3K', sko='NNN66RMYU2', kanal='776C93E662', maane='JQG2VEJN6M', oel='F15A241D0A', gulv='V3YTL2JLQD', sil='8DEAMVR3DI', gade='N6LYB1HWK5', gade1='VD2OUBNZVD', baad='0A92VJXHAL', dollar6='SR2G0H26AL', roser='FHHQMJJNS3', gulv2='AXODIWO7DR')
K = {n + '.jpg': f'https://cdn.stocksnap.io/img-thumbs/960w/{i}.jpg' for n, i in SS.items()}
K['haender.jpg'] = 'https://burst.shopifycdn.com/photos/hands-hold-red-apple.jpg?width=2000&format=pjpg&exif=0&iptc=0'
K['ne.json'] = 'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson'
K['aarhus.osm'] = 'https://api.openstreetmap.org/api/0.6/map?bbox=10.196,56.1505,10.2165,56.1605'          # vest,syd,øst,nord
def hent():
    for n, u in K.items():
        if os.path.exists(H + n): continue
        try: open(H + n, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()); print(n)
        except Exception as e: os.path.exists(H + n) and os.remove(H + n); print(n, e)
        time.sleep(1)
def osm(ind, ud):
    """veje, å, vand og huse som punkter (længde, bredde)"""
    r = ET.parse(ind).getroot(); N = {n.get('id'): (float(n.get('lon')), float(n.get('lat'))) for n in r.iter('node')}; W = {'vej': [], 'aa': [], 'vand': [], 'hus': []}
    for w in r.iter('way'):
        t = {q.get('k'): q.get('v') for q in w.iter('tag')}; p = [N[x.get('ref')] for x in w.iter('nd') if x.get('ref') in N]
        if 'highway' in t: W['vej'].append((t['highway'], t.get('name', ''), p))
        if t.get('waterway') in ('river', 'stream', 'canal'): W['aa'].append((t['waterway'], t.get('name', ''), p))
        if t.get('natural') == 'water' or t.get('waterway') == 'riverbank': W['vand'].append((t.get('water', ''), t.get('name', ''), p))
        if 'building' in t: W['hus'].append(p)
    json.dump(W, open(ud, 'w')); print({k: len(v) for k, v in W.items()})
if __name__ == '__main__': hent(); osm(H + 'aarhus.osm', H + 'osm.json')
