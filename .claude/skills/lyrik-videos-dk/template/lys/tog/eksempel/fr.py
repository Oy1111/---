"""python3 fr.py  -> udpakker klippene i fr/<navn>/ (30 billeder i sekundet). fr.txt: navn id fra sek [bredde] [vf]"""
import subprocess, os, sys; from concurrent.futures import ThreadPoolExecutor as P
R = os.environ['ROD']
def en(l):
    n, i, fra, sek, *q = l.split(); m = f'{R}/fr/{n}'
    if os.path.isdir(m) and os.listdir(m): return
    os.makedirs(m, exist_ok=True); b = q[0] if q else '900'; vf = ',' + q[1] if len(q) > 1 else ''; subprocess.run(['ffmpeg', '-v', 'error', '-ss', fra, '-i', f'{R}/mk/kl/{i}.mp4', '-t', sek, '-vf', f'fps=30{vf},scale={b}:-2', '-q:v', '3', '-start_number', '0', f'{m}/%04d.jpg']); print(n, len(os.listdir(m)))
with P(3) as p: list(p.map(en, [l for l in open(sys.argv[1]) if l.strip() and l[0] != '#']))
