"""Henter de frie fotos til diasene i branco.py:  python3 hent_dias.py arbejdsmappe     -> arbejdsmappe/dias/h/*.jpg
Kilder: StockSnap (CC0), Burst (fri til brug) og iNaturalist (CC0). Find nye med stile/soeg_foto.py"""
import sys, os, urllib.request, concurrent.futures as cf
UA = {'User-Agent': 'Mozilla/5.0 lyric-tool/1.0'}; UD = sys.argv[1] + '/dias/h/'; os.makedirs(UD, exist_ok=True)
D = {'suv':'Y4OT2EOKYG','ammo':'YJJ0DO8IB3','patron':'QTSLLMCBQU','celle':'F3CBRHMWNW','haand':'ES3KNM29H8','oeje0':'ATX4KHFRHK','oeje1':'UROGO8AGD3','skak':'KRQQUX0GMS','doer':'MBGMKPIOHZ','mund':'3YWYBJ2TPW','baby':'WM7PX0T9C3','album':'S04DBIVVHM','gade':'RWCXVF1AFC'}
U = {k: f'https://cdn.stocksnap.io/img-thumbs/960w/{v}.jpg' for k, v in D.items()}; U['glem'] = 'https://inaturalist-open-data.s3.amazonaws.com/photos/707129184/large.jpg'; U['ur'] = 'https://burst.shopifycdn.com/photos/sands-of-time.jpg?width=1000&format=pjpg&exif=0&iptc=0'
def h(k): b = urllib.request.urlopen(urllib.request.Request(U[k], headers=UA), timeout=25).read(); open(UD + k + '.jpg', 'wb').write(b); return k, len(b)
with cf.ThreadPoolExecutor(5) as ex: print(list(ex.map(h, U)))
