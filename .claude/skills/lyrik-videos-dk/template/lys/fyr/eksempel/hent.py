"""python3 hent.py   henter fotos, materialer og månebilledet til Stjerneskud ned i $ROD/foto og $ROD/mat, og klipper fire af dem fri.
StockSnap er CC0 (de frie 960 px brede udgaver fra deres CDN), NASA er offentlig ejendom, Baileys-flasken er producentens eget produktbillede (varemærke)."""
import os, sys, json, time, subprocess, urllib.request
ROD = os.environ['ROD']; SKILL = os.environ['SKILL']; D = ROD + '/foto'; os.makedirs(D, exist_ok=True); os.makedirs(ROD + '/bl', exist_ok=True)
g = lambda u: urllib.request.urlopen(urllib.request.Request(u.replace('http:', 'https:'), headers={'User-Agent': 'fotohenter/1.0'}), timeout=60).read()
F = dict(bil='I83616DBNB', blok='22UZQXPGVU', haek='SSGLTRWCIG', stjerne='7A7QVPMADK', kalender='QQA4QVER48', havn='B8XBJWJO9F', nat='F1NE3A6KUQ', svejs='WYKHWRBI68', floede='BP7C0W9H3J')
for n, i in F.items():
    if not os.path.exists(f'{D}/{n}.jpg'): open(f'{D}/{n}.jpg', 'wb').write(g(f'https://cdn.stocksnap.io/img-thumbs/960w/{i}.jpg')); time.sleep(.5)
for n, i in dict(skib='jsc2022e044211', apollo16='as16-113-18339').items():
    if not os.path.exists(f'{D}/{n}.jpg'): j = json.loads(g(f'https://images-assets.nasa.gov/image/{i}/collection.json')); u = [x for x in j if '~large' in x] or [x for x in j if '~orig' in x]; open(f'{D}/{n}.jpg', 'wb').write(g(u[0]))
if not os.path.exists(f'{D}/flaske.png'): open(f'{D}/flaske.png', 'wb').write(g('https://images.ctfassets.net/p1wk6poseifr/7MqAH3TpYr58PUynz76hxU/dfe82ded5ee3757a0bc698ce5e9553c9/BaileysOriginalIrishCream.png?w=1600'))
subprocess.run([sys.executable, f'{SKILL}/template/lys/hent.py', f'{ROD}/mat', 'tex:asphalt_02:2k', 'acg:Cardboard004'])
subprocess.run([sys.executable, f'{SKILL}/stile/rapper.py', '--klip', *[f'{D}/{n}.jpg' for n in ('bil', 'stjerne', 'skib', 'floede')]]); print(sorted(os.listdir(D)))
