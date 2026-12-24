#!/usr/bin/env python3
"""henter materialet til eksemplerne: python3 materiale.py [arbejdsmappe]   (ca. 120 MB, det hele er CC0 undtagen månen)
Poly Haven og ambientCG: CC0. Månekortet: Solar System Scope (CC BY 4.0, ud fra NASA's kort). Fotos af rapperne er IKKE med: python3 stile/rapper.py "Navn" ARBEJDSMAPPE/rap/kortnavn"""
import os, sys, subprocess, shutil, urllib.request
HER = os.path.dirname(os.path.realpath(__file__)); ROD = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('LYS_ROD', os.getcwd())); UD = ROD + '/hent'
subprocess.run([sys.executable, HER + '/../hent.py', UD, 'tex:asphalt_02:4k', 'tex:aerial_beach_01:2k', 'tex:grey_plaster_02:2k', 'acg:Metal009', 'hdri:hansaplatz', 'model:Television_01:2k', 'model:television_02:2k', 'model:lifebuoy:2k'], check=True)
for navn in os.listdir(UD + '/z'):                       # ambientCG får samme navne som Poly Haven
    for fra, til in (('Color', 'diff'), ('NormalGL', 'nor'), ('Roughness', 'rough'), ('Displacement', 'disp')):
        for f in os.listdir(f'{UD}/z/{navn}'):
            if f.endswith(f'_{fra}.jpg'): os.makedirs(UD + '/t', exist_ok=True); shutil.copy(f'{UD}/z/{navn}/{f}', f'{UD}/t/{navn}_{til}.jpg')
if not os.path.exists(UD + '/moon_087a.jpg'):
    with urllib.request.urlopen(urllib.request.Request('https://www.solarsystemscope.com/textures/download/2k_moon.jpg', headers={'User-Agent': 'asset-fetch/1.0'}), timeout=120) as r: open(UD + '/moon_087a.jpg', 'wb').write(r.read())
print('klar i', UD)
