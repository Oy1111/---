"""Materialet til otte.py: gamle film, pressefotos og udklip. Det ligger ikke i repoet, for fotos og sang tilhoerer andre, og film fylder.
  python3 materiale.py mappe                 henter, klipper fri i tre processer og laver de syv stills til kontaktarket. Kan koeres igen: det, der findes, springes over
  MAT=mappe python3 otte.py ark ark.jpg 0.5 3.3 6 8.5 12 13.5 17 19.2        se, om det hele er der
Til en ny video: skift navnene ud (python3 stile/rapper.py "Navn" mappe --klip), og find nye filmklip paa archive.org (listen FILM i moonlight/kode/hent.py er et godt sted at begynde)."""
import sys, os, subprocess, importlib.util, cv2, numpy as np
HER = os.path.dirname(os.path.realpath(__file__)); SK = os.path.abspath(os.path.join(HER, '..', '..', '..')); ROD = os.path.abspath(os.path.join(SK, '..', '..', '..'))
sys.path.insert(0, os.path.join(SK, 'stile')); import rapper
FILM = ('smil', 'par', 'skrig2')                                    # to stykker af Design for Dreaming (1956) og ét af House on Haunted Hill (1959)
D = 'https://cdn-images.dzcdn.net/images/%s/%s-0-0.jpg'             # pressefotos og ét cover fra Deezer
FOTO = {'gilli': D % ('artist/d1f16ad0c3cc44a8801c5e3de6ec0074', '1000x1000-000000-80'), 'kesi': D % ('artist/50656cb54b66a32d095c3e0532c9dc32', '1400x1400-000000-80'), 'sivas': D % ('artist/80d3040e9623e2013effac739b704a87', '1400x1400-000000-80'),
        'sh_foto-01': D % ('artist/69c569506a8ff6ab0edfecbd1adf94b0', '1400x1400-000000-80'), 'sh_cover-05': D % ('cover/83a3bd39ee9bf539cb12c985df308f40', '1000x1000-000000-80')}
# hvad der skal klippes frit: (fra, til, hvordan). 'taet' = skaaret til omkring personen
FRI = [('por/%s.jpg' % n, 'por/%s_fri.png' % n, 'taet') for n in ('kesi', 'sivas')] + [('por/gilli.jpg', 'fri/gilli.png', 'top')] + [('por/%s.jpg' % n, 'fri/%s.png' % n, 'hel') for n in ('sh_foto-01', 'sh_cover-05')] + [('bil/skrig2/%05d.jpg' % i, 'fri/skrig2_%02d.png' % i, 'hel') for i in range(50)]
def hent(M):
    s = importlib.util.spec_from_file_location('hent', ROD + '/moonlight/kode/hent.py'); h = importlib.util.module_from_spec(s); s.loader.exec_module(h); h.BIL = M + '/bil/'
    with h.P(4) as p: [print(*q, flush=True) for q in p.map(h.en, [n for n in FILM if not os.path.exists(M + '/bil/%s/00060.jpg' % n)])]
    [os.makedirs(M + d, exist_ok=True) for d in ('/por', '/fri')]; P = [subprocess.Popen(['curl', '-s', '-m', '60', '--retry', '3', '-o', M + '/por/%s.jpg' % n, u]) for n, u in FOTO.items() if not os.path.exists(M + '/por/%s.jpg' % n)]; [q.wait() for q in P]
    for n in FOTO: assert cv2.imread(M + '/por/%s.jpg' % n) is not None, n + ': fotoet er flyttet. Find et nyt: python3 stile/rapper.py "Navn" mappe'
def klip(M, k, n):
    cv2.setNumThreads(1)
    for a, b, om in FRI[k::n]:
        if os.path.exists(M + '/' + b): continue
        I = cv2.imread(M + '/' + a); I = I[:int(len(I) * .865)] if om == 'top' else I; o = rapper.fri(I)      # Gillis foto er i stykker nederst hos Deezer
        if om == 'taet': y, x = np.where(o[..., 3] > 8); o = o[y.min():y.max() + 1, x.min():x.max() + 1]
        cv2.imwrite(M + '/' + b, o)
if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    M = os.path.abspath(sys.argv[1])
    if len(sys.argv) > 2: klip(M, int(sys.argv[2]), int(sys.argv[3])); sys.exit()
    hent(M); print('hentet. Klipper %d billeder fri ...' % len(FRI), flush=True); P = [subprocess.Popen([sys.executable, os.path.realpath(__file__), M, str(i), '3']) for i in range(3)]; r = [p.wait() for p in P]; assert not any(r), 'et udklip gik galt'
    subprocess.run([sys.executable, HER + '/otte.py', 'stills'], env={**os.environ, 'MAT': M}, check=True); print('klar:', M)
