"""Henter en by fra OpenStreetMap til kort.py: ROD=mappe python3 hentosm.py   (roligt tempo, 10-20 minutter; København ligger allerede færdig i kbh/)
Ret BB, LA og LO, og LON0/LAT1/KW/KH i kort.py og tavle.py, hvis det er en anden by. "out tags geom" taber relationernes ringe, så de hentes for sig med "out geom"."""
import subprocess, os, time
ROD = os.environ['ROD']; os.makedirs(f'{ROD}/osm', exist_ok=True); URL = 'https://overpass.openstreetmap.fr/api/interpreter'; BB = '55.590,12.440,55.765,12.700'; LA = [55.600 + .0255 * i for i in range(7)]; LO = [12.455 + .0458 * i for i in range(6)]
VA = '["natural"="water"]'; GR = '["leisure"~"park|garden|golf_course|nature_reserve"]'; LU = '["landuse"~"forest|cemetery|meadow"]'
Q = {f'b_{i}_{j}': (f'way["building"]({LA[i]:.4f},{LO[j]:.4f},{LA[i + 1]:.4f},{LO[j + 1]:.4f});', 'out tags geom;') for i in range(6) for j in range(5)}
Q |= dict(vand=(f'way{VA}({BB});way["waterway"~"riverbank|dock"]({BB});', 'out tags geom;'), r_vand=(f'relation{VA}({BB});', 'out geom;'), r_hus=(f'relation["building"]({BB});', 'out geom;'), kyst=(f'way["natural"="coastline"]({BB});', 'out tags geom;'), groen=(f'way{GR}({BB});way{LU}({BB});way["landuse"~"grass|allotments"]({BB});way["natural"~"wood|heath|wetland|scrub"]({BB});', 'out tags geom;'), r_groen=(f'relation{GR}({BB});relation{LU}({BB});', 'out geom;'), bane=(f'way["railway"~"^(rail|light_rail)$"]["service"!~"."]({BB});', 'out tags geom;'),
 vej=(f'way["highway"~"^(motorway|trunk|primary|secondary|tertiary|motorway_link|trunk_link|primary_link|residential|unclassified|living_street|pedestrian)$"]({BB});', 'out tags geom;'))
for n, (q, ud) in Q.items():
    f = f'{ROD}/osm/{n}.json'
    for _ in range(4):
        if os.path.exists(f) and os.path.getsize(f) > 1000 and open(f, 'rb').read(1) == b'{': break
        r = subprocess.run(['curl', '-s', '-m', '110', '-o', f, '-w', '%{http_code} %{size_download}', '--data-urlencode', f'data=[out:json][timeout:100];({q});{ud}', URL], capture_output=True, text=True); print(n, r.stdout, flush=True); time.sleep(3)
