"""alt billedstof til Ekstratoget: ROD=mappe python3 hent.py   (Mixkit-klip, fire bidder af en gammel syfilm, fotos og materialer; bagefter: python3 fr.py fr.txt)
Én fil ad gangen, og kun det, der mangler. Hvert Mixkit-klips egen side bliver læst først: står der ikke "copyrightNotice":"Free", bliver klippet ikke hentet. Svarer et sted 403 eller 429, så stop, og prøv senere"""
import os, sys, json, time, subprocess, urllib.request, urllib.error
R = os.environ['ROD']; HER = os.path.dirname(os.path.abspath(__file__)); UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) lyric-tool/1.0'}
FOTO = ('9NRF8XPDPJ', '7AVEXUYJHQ', 'JQG2VEJN6M', 'CWQTH6Q5O9')                                       # skyer, by om natten, månen, Nyhavn (StockSnap, CC0)
FILM = 'https://archive.org/download/Patternf1948/Patternf1948.mp4'; BIDDER = dict(maal=471, klip_=541, sy1=751, sy2=823)      # "Pattern for Smartness", 1948 (Prelinger, public domain)
MAT = ['tex:container_side:2k', 'tex:blue_metal_plate:2k', 'tex:gravel_stones:2k', 'tex:painted_metal_shutter:2k', 'tex:rusty_metal_02:1k', 'tex:velour_velvet:1k', 'acg:PaintedMetal004', 'acg:Metal009']      # Poly Haven og ambientCG (CC0)
def faa(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()
def klip(nr, titel):
    f = f'{R}/mk/kl/{nr}.mp4'
    if os.path.exists(f): return
    s = faa(f'https://mixkit.co/free-stock-video/{titel.replace(" ", "-")}-{nr}/').decode('utf8', 'ignore'); time.sleep(6)
    if '"copyrightNotice":"Free"' not in s: print(nr, 'IKKE fri: springes over. Find et andet klip'); return
    open(f, 'wb').write(faa(f'https://assets.mixkit.co/videos/{nr}/{nr}-{1080 if nr == "4437" else 720}.mp4')); print(nr); time.sleep(1.5)
if __name__ == '__main__':
    for m in ('mk/kl', 'fo', 'hent', 'fr', 'pl'): os.makedirs(f'{R}/{m}', exist_ok=True)
    try:
        K = json.load(open(HER + '/kilder.json')); [klip(nr, K['fri'][nr]) for nr in K['brugt']]
        for i in FOTO:
            if not os.path.exists(f'{R}/fo/{i}.jpg'): open(f'{R}/fo/{i}.jpg', 'wb').write(faa(f'https://cdn.stocksnap.io/img-thumbs/960w/{i}.jpg')); time.sleep(1)
    except urllib.error.HTTPError as e: sys.exit(f'{e.url}: {e.code}. Vent, og kør igen')
    for n, t in BIDDER.items():
        if not os.path.isdir(f'{R}/fr/{n}'): os.makedirs(f'{R}/fr/{n}'); subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', FILM, '-t', '7', '-vf', 'fps=30,scale=800:-2', '-q:v', '3', '-start_number', '0', f'{R}/fr/{n}/%04d.jpg'])
    subprocess.run([sys.executable, '-I', HER + '/../../hent.py', R + '/hent', *MAT])
