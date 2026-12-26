"""Henter det, filmen skal bruge: rigtige skyer (Poly Haven, CC0) og saksen (StockSnap, CC0). ROD=mappe python3 hent.py
ZK's tre billeder kommer fra musikvideoen: python3 stile/rapper.py "ZK" mappe --link LINK --klip video-01.jpg ... -> $ROD/zk/p1_fri.png, p2_fri.png og p3_fri.png (de er ikke gemt her).
Pas på: alle covers og pressefotos, der kom op på navnet ZK, var andre kunstnere. Kun de tre billeder fra videoen er den rigtige."""
import json, os, urllib.request
ROD = os.environ['ROD']; g = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) lyric-tool/1.0'}), timeout=90).read()
def ned(f, u):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f): open(f, 'wb').write(g(u() if callable(u) else u)); print(f, os.path.getsize(f))
ned(f'{ROD}/sky/kloofendal_48d_partly_cloudy_puresky.jpg', lambda: json.loads(g('https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky'))['tonemapped']['url'])
ned(f'{ROD}/foto/saks.jpg', 'https://cdn.stocksnap.io/img-thumbs/960w/FOTXQJQPG0.jpg')
