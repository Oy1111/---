"""python3 hent_ph.py mappe: modeller, teksturer og nathimmel fra Poly Haven (CC0) til 3D-gaden. Springer det over, der allerede er hentet."""
import urllib.request,json,os,sys
from concurrent.futures import ThreadPoolExecutor as P
os.makedirs(sys.argv[1],exist_ok=True);os.chdir(sys.argv[1])
def g(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'lyricvideo-build/1.0'}),timeout=90).read()
        except Exception as e: fejl=e
    raise fejl
M='street_lamp_01 painted_wooden_chair_01 covered_car fancy_picture_frame_01 fancy_picture_frame_02 hanging_picture_frame_01 standing_picture_frame_01 GothicBed_01 water_manhole_cover utility_box_01 dirty_football painted_wooden_bench fir_sapling_medium'.split()
T='red_brick_03 brick_wall_001 painted_plaster_wall asphalt_02 cobblestone_floor_08 pavement_04 roof_tiles_14 beige_wall_001'.split()
def model(k):
    f=json.loads(g(f'https://api.polyhaven.com/files/{k}'))['gltf'];r=(f.get('1k') or f[sorted(f)[0]])['gltf'];return [(r['url'],f'm/{k}/{k}.gltf')]+[(v['url'],f'm/{k}/{p}') for p,v in r['include'].items()]
def teks(k):
    f=json.loads(g(f'https://api.polyhaven.com/files/{k}'));return [(f[m]['2k' if 'asphalt' in k else '1k']['jpg']['url'],f't/{k}_{s}.jpg') for m,s in (('Diffuse','diff'),('nor_gl','nor'),('Rough','rough')) if m in f]
def s(j):
    if os.path.exists(j[1]) and os.path.getsize(j[1]): return 1
    os.makedirs(os.path.dirname(j[1]),exist_ok=True);d=g(j[0]);open(j[1]+'.tmp','wb').write(d);os.replace(j[1]+'.tmp',j[1]);return 1
with P(12) as p:
    J=[j for l in list(p.map(model,M))+list(p.map(teks,T)) for j in l]+[('https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/urban_courtyard_02_1k.hdr','h/court.hdr')]
    print(sum(p.map(s,J)),'filer fra Poly Haven')
