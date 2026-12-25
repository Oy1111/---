"""Henter klip og fotos fra kilder.json til kl/ og fo/:  python3 hent.py kilder.json MAPPE
Mixkit: ét klip ad gangen med pause. For mange kald giver 429 og en robotspærring, og den skal man ikke omgå. Brug kun klip med "Mixkit Free License" (Restricted må ikke bruges)."""
import sys, json, os, subprocess, time
d = json.load(open(sys.argv[1])); m = sys.argv[2]; [os.makedirs(f'{m}/{q}', exist_ok=True) for q in ('kl', 'fo')]; UA = 'Mozilla/5.0 (X11; Linux x86_64) lyric-tool/1.0'
for q in d['klip']:
    u = f"{m}/kl/{q['fil']}.mp4"
    if os.path.exists(u): continue
    if 'archive.org' in q['url']: k = ['ffmpeg', '-v', 'error', '-y', '-ss', str(q['fra']), '-i', q['url'], '-t', str(q['sek']), '-an', '-vf', "scale='min(1920,iw)':-2", '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', u]
    else: k = ['curl', '-sfL', '-m', '120', '-A', UA, '-o', u, q['url']]; time.sleep(2)
    print(q['fil'], 'ok' if subprocess.run(k).returncode == 0 else 'FEJL')
for n, s in d['fotos'].items():
    a, i = s.split(); u = f'{m}/fo/{n}.jpg'; L = [f'https://cdn.stocksnap.io/img-thumbs/960w/{i}.jpg'] if a == 'S' else [f'https://burst.shopifycdn.com/photos/{i}.jpg?width=2400&format=pjpg&exif=0&iptc=0']
    if not os.path.exists(u): print(n, 'ok' if subprocess.run(['curl', '-sf', '-m', '60', '-A', UA, '-o', u, L[0]]).returncode == 0 else 'FEJL')
