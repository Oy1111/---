"""København set oppefra med 148.771 rigtige huse i deres egen højde: python3 kort.py  ->  $ROD/kort/ (30 sekunder)
Uden $ROD/osm bruges de færdige masker i kbh/ (OpenStreetMap, ODbL: skriv "© OpenStreetMap contributors"). Med $ROD/osm (hentosm.py) bygges de forfra: så kan det også være en anden by.
1 enhed = 2,5 m. Verdens (0, 0) er kortets øverste venstre hjørne. Højden er i samme enhed, så skyggerne passer."""
import json, glob, os, math, numpy as np, cv2, skia
ROD = os.environ['ROD']; SK = os.environ.get('SKILL') or os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..')
LON0, LAT1, M = 12.455, 55.753, 2.5; KX = 111320 * math.cos(math.radians(55.68)) / M; KY = 111320 / M; KW, KH = 5752, 6813; f32 = np.float32; Q = 1; X0 = Y0 = 0; ND = ''
def taet(lat0=55.6535, lon0=12.5150, lat1=55.7165, lon1=12.6230):
    """midtbyen i dobbelt størrelse, til når kameraet er tæt på"""
    global Q, X0, Y0, KW, KH, ND; Q = 2; X0 = round((lon0 - LON0) * KX); Y0 = round((LAT1 - lat1) * KY); KW = 2 * round((lon1 - lon0) * KX); KH = 2 * round((lat1 - lat0) * KY); ND = 't'; os.makedirs(f'{ROD}/kort', exist_ok=True); json.dump([X0, Y0, Q, KW, KH], open(f'{ROD}/kort/taet.json', 'w')); print('tæt kort', KW, KH)
def xy(lat, lon): return ((lon - LON0) * KX - X0) * Q, ((LAT1 - lat) * KY - Y0) * Q
def pt(g): return np.array([xy(p['lat'], p['lon']) for p in g if p], f32)
def hent(n): return json.load(open(f'{ROD}/osm/{n}.json'))['elements']
SH = 3; fx = lambda P: np.round(P * (1 << SH)).astype(np.int32)
def ringe(e):
    """(ydre, indre) ringe af en way eller relation"""
    if e['type'] == 'way': return ([pt(e['geometry'])] if 'geometry' in e else []), []
    ud = {'outer': [], 'inner': []}
    for r in ('outer', 'inner'):
        S = [pt(m['geometry']) for m in e.get('members', []) if m.get('role', 'outer') in (r, '' if r == 'outer' else r) and 'geometry' in m and len(m['geometry']) > 1]
        while S:
            a = S.pop()
            while len(a) and np.abs(a[0] - a[-1]).max() > .05:
                for i, b in enumerate(S):
                    if np.abs(b[0] - a[-1]).max() < .05: a = np.vstack([a, b[1:]]); break
                    if np.abs(b[-1] - a[-1]).max() < .05: a = np.vstack([a, b[::-1][1:]]); break
                else: break
                S.pop(i)
            ud[r].append(a)
    return ud['outer'], ud['inner']
def fyld(I, e, v):
    o, i = ringe(e)
    if not o: return
    P = np.vstack(o + i)
    if P[:, 0].max() < 0 or P[:, 1].max() < 0 or P[:, 0].min() > KW or P[:, 1].min() > KH: return
    cv2.fillPoly(I, [fx(p) for p in o + i if len(p) > 2], v, cv2.LINE_AA, SH)
def linjer(n, bred, I):
    for e in hent(n):
        if 'geometry' in e:
            b = bred(e.get('tags', {}))
            if b: cv2.polylines(I, [fx(pt(e['geometry']))], False, 255, b * Q, cv2.LINE_AA, SH)
def _hav(B, PAD):
    if Q > 1: g = cv2.imread(f'{ROD}/kort/m_hav.png', 0); M_ = f32([[Q, 0, -X0 * Q + .5], [0, Q, -Y0 * Q + .5]]); a = cv2.warpAffine(g, M_, (KW, KH), flags=cv2.INTER_CUBIC); b = (a > 127).astype(np.uint8) * 255; return b
    x, y = xy(55.700, 12.665); m = np.zeros((B.shape[0] + 2, B.shape[1] + 2), np.uint8); cv2.floodFill(B, m, (int(x + PAD), int(y + PAD)), 128); h = cv2.dilate((B[PAD:-PAD, PAD:-PAD] == 128).astype(np.uint8) * 255, np.ones((3, 3), np.uint8)); cv2.imwrite(f'{ROD}/kort/m_hav.png', h); return h
def byg():
    z = (KH, KW); PAD = 260
    # vandet: kysten er en mur, og havet fyldes fra Øresund
    B = np.zeros((KH + 2 * PAD, KW + 2 * PAD), np.uint8)
    for e in hent('kyst'): cv2.polylines(B, [fx(pt(e['geometry']) + PAD)], False, 255, 2, cv2.LINE_8, SH)
    vand = _hav(B, PAD)
    for e in hent('vand') + hent('r_vand'): fyld(vand, e, 255)
    groen = np.zeros(z, np.uint8)
    for e in hent('groen') + hent('r_groen'): fyld(groen, e, 255)
    vej = np.zeros(z, np.uint8); stor = np.zeros(z, np.uint8); bane = np.zeros(z, np.uint8); BR = dict(motorway=9, trunk=8, primary=7, secondary=6, tertiary=5)
    linjer('vej', lambda t: BR.get(t.get('highway', '').replace('_link', ''), 3), vej); linjer('vej', lambda t: BR.get(t.get('highway', ''), 0), stor); linjer('bane', lambda t: 2, bane)
    hus = np.zeros(z, f32); hm = np.zeros(z, np.uint8); n = 0; r = np.random.default_rng(3)
    for f in sorted(glob.glob(f'{ROD}/osm/b_*.json')) + [f'{ROD}/osm/r_hus.json']:
        for e in json.load(open(f))['elements']:
            t = e.get('tags', {}); o, i = ringe(e)
            if not o: continue
            P = np.vstack(o)
            if len(P) < 3 or P[:, 0].max() < 0 or P[:, 1].max() < 0 or P[:, 0].min() > KW or P[:, 1].min() > KH: continue
            try: h = float(t['height'].split()[0].replace(',', '.')) if 'height' in t else 3.1 * float(t['building:levels'].split(';')[0].replace(',', '.')) + 2.5
            except Exception: h = 0
            if h <= 0: a = np.ptp(P[:, 0]) * np.ptp(P[:, 1]) * M * M; h = 4.5 if a < 90 else 7.5 if a < 420 else 15
            r_ = np.random.default_rng(int(e['id'])); v = min(h, 90) / M * float(r_.uniform(.94, 1.06)); cv2.fillPoly(hus, [fx(p) for p in o + i if len(p) > 2], v, cv2.LINE_8, SH); cv2.fillPoly(hm, [fx(p) for p in o + i if len(p) > 2], int(r_.integers(120, 256)), cv2.LINE_8, SH); n += 1
    print(n, 'huse')
    for q, a in dict(vand=vand, groen=groen, vej=vej, stor=stor, bane=bane, hm=hm).items(): cv2.imwrite(f'{ROD}/kort/{ND}m_{q}.png', a)
    np.save(f'{ROD}/kort/{ND}hus.npy', hus.astype(np.float16))
NAVNE = [('NØRREBRO', 55.6985, 12.5490, 74, -24), ('ØSTERBRO', 55.7085, 12.5790, 74, 0), ('VESTERBRO', 55.6675, 12.5440, 66, 0), ('FREDERIKSBERG', 55.6795, 12.5230, 74, 0), ('VALBY', 55.6605, 12.5090, 74, 0), ('VANLØSE', 55.6895, 12.4880, 70, 0), ('BRØNSHØJ', 55.7060, 12.4970, 70, 0), ('BISPEBJERG', 55.7175, 12.5330, 70, 0),
 ('AMAGER', 55.6560, 12.6130, 92, 0), ('CHRISTIANSHAVN', 55.6738, 12.5925, 40, -47), ('INDRE BY', 55.6815, 12.5760, 52, 0), ('SYDHAVNEN', 55.6480, 12.5340, 56, 0), ('KASTRUP', 55.6330, 12.6420, 70, 0), ('HELLERUP', 55.7320, 12.5700, 66, 0), ('GENTOFTE', 55.7470, 12.5450, 60, 0), ('SØBORG', 55.7370, 12.5050, 64, 0), ('RØDOVRE', 55.6820, 12.4620, 58, 90), ('HVIDOVRE', 55.6420, 12.4780, 70, 0), ('TÅRNBY', 55.6290, 12.6020, 64, 0), ('TINGBJERG', 55.7185, 12.4830, 50, 0),
 ('ØRESUND', 55.7130, 12.6420, 120, -74), ('NORDHAVN', 55.7125, 12.6060, 50, 24), ('REFSHALEØEN', 55.6925, 12.6170, 40, 0)]
def farver():
    """malingen: støvede farver som en gammel plakat, slidt og trykt på metal. Skriver tre størrelser af A (farve + hvor tæt på vandet) og B (normaler, højde, gadelys)"""
    os.environ.setdefault('LYS_HENT', f'{ROD}/hent'); L = lambda n: cv2.imread(f'{ROD}/kort/{ND}m_{n}.png', 0).astype(f32) / 255; r = np.random.default_rng(7); va, gr, ve, st, ba, hm = [L(n) for n in 'vand groen vej stor bane hm'.split()]; hus = np.load(f"{ROD}/kort/{ND}hus.npy").astype(f32) * (va < .5).astype(f32)
    udsnit = lambda q: cv2.warpAffine(q, f32([[Q, 0, -X0 * Q + .5], [0, Q, -Y0 * Q + .5]]), (KW, KH), flags=cv2.INTER_CUBIC) if Q > 1 else q
    def st_(s, sd): q = np.random.default_rng(sd).standard_normal((6813 // s + 3, 5752 // s + 3)).astype(f32); q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 1.), (5752, 6813), interpolation=cv2.INTER_CUBIC); return udsnit(q / q.std())
    hx = lambda h: f32([(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)]); f = np.empty((KH, KW, 3), f32); f[:] = hx('b79f78'); n1 = st_(220, 1); n2 = st_(37, 2); mal = lambda a, c, k=1.: f.__iadd__((c - f) * (a * k)[..., None])
    f *= (1 + .05 * n1 + .04 * n2)[..., None]; mal(gr, hx('7d8a62')); f *= (1 + .10 * n2 * (gr > .5))[..., None]; mal(ve, hx('d8c8a4'), .85); mal(ba, hx('4a3b35'), .85)
    h1 = hx('e4d6b8'); h2 = hx('c98f6b'); h3 = hx('f0e6d0'); a = (hus > 0).astype(f32); q = np.clip((hm - .47) / .53, 0, 1); F = h1 * (.80 + .30 * q)[..., None]; rd = (q > .62) & (q < .84); F[rd] = h2 * .95; F[q > .93] = h3; f += (F - f) * a[..., None]
    d = cv2.distanceTransform((va < .5).astype(np.uint8), cv2.DIST_L2, 5); f = np.where((va > .5)[..., None], hx('41606a') * (1 + .05 * n1)[..., None], f)
    for s in (9, 26): f *= (1 - .05 * np.clip(st_(s, s), -1.5, 2.))[..., None]
    S = skia.Surface(KW, KH); c = S.getCanvas(); c.clear(0); fo = skia.Font(skia.Typeface.MakeFromFile(f'{SK}/template/ting/ttf/anton.ttf'), 60); p = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)
    for n, la, lo, s_, rot in NAVNE:
        s_ = s_ * Q; fo.setSize(s_); x, y = xy(la, lo); b = [fo.measureText(k) + s_ * .34 for k in n]; c.save(); c.translate(x, y); c.rotate(rot); u = -sum(b) / 2
        for k, w in zip(n, b): c.drawString(k, u, s_ * .4, fo, p); u += w
        c.restore()
    na = S.toarray()[..., 3].astype(f32) / 255; slid = np.clip(1.05 - .16 * np.clip(st_(5, 11), 0, 3), .3, 1); f += (np.where((va > .5)[..., None], hx('c9d3cf'), hx('3a2a20')) - f) * (na * slid * .90)[..., None]
    h = hus * (1 - .55 * na) + (va < .5).astype(f32) * f32(3.2); g = cv2.GaussianBlur(h, (0, 0), .8) * f32(Q); nx = -cv2.Sobel(g, -1, 1, 0, ksize=3) / 8; ny = -cv2.Sobel(g, -1, 0, 1, ksize=3) / 8; ao = np.clip((cv2.GaussianBlur(h, (0, 0), 7 * Q) - h) * .055, 0, .5) + np.clip((cv2.GaussianBlur(h, (0, 0), 2.4 * Q) - h) * .05, 0, .35); f *= np.clip(1 - ao, .3, 1)[..., None]
    if Q == 1: lyg = np.zeros((KH, KW), f32); m = (st > .5); k = r.random((KH, KW)) < .020; lyg[m & k] = 1; m = (ve > .5) & ~m; lyg[m & (r.random((KH, KW)) < .006)] = .7; k = (hus > 0) & (r.random((KH, KW)) < .007); lyg[k] = .55; lyg = np.clip(cv2.GaussianBlur(lyg, (0, 0), 1.1) * 6 + cv2.GaussianBlur(lyg, (0, 0), 5) * 9, 0, 1); np.save(f'{ROD}/kort/lyg.npy', lyg.astype(np.float16))
    else: lyg = np.clip(udsnit(np.load(f'{ROD}/kort/lyg.npy').astype(f32)), 0, 1)
    nt = np.where(va > .5, 255, np.clip(250 - d * .19 / Q, 0, 250)); A = np.dstack([np.clip(np.power(np.clip(f, 0, 1), 1 / 2.2) * 255 + .5, 0, 255), nt]).astype(np.uint8); z = np.sqrt(nx * nx + ny * ny + 1); B = np.dstack([nx / z * 127 + 127.5, ny / z * 127 + 127.5, np.clip(h * 6, 0, 255), lyg * 255]).astype(np.uint8)
    for i in range(3 if Q == 1 else 1): np.save(f'{ROD}/kort/{ND}A{i}.npy', A); np.save(f'{ROD}/kort/{ND}B{i}.npy', B); A = cv2.resize(A, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); B = cv2.resize(B, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
PAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kbh')
def pak():
    """gemmer maskerne tabsfrit i kbh/, så kortet kan laves igen uden at hente noget"""
    os.makedirs(PAK, exist_ok=True); W_ = [cv2.IMWRITE_WEBP_QUALITY, 101]
    for nd in ('', 't'):
        for n in 'vand groen vej stor bane hm'.split() + (['hav'] if not nd else []): cv2.imwrite(f'{PAK}/{nd}{n}.webp', cv2.imread(f'{ROD}/kort/{nd}m_{n}.png', 0), W_)
        cv2.imwrite(f'{PAK}/{nd}hus.webp', np.clip(np.load(f'{ROD}/kort/{nd}hus.npy').astype(f32) * 6 + .5, 0, 255).astype(np.uint8), W_)
def pak_ud(nd):
    os.makedirs(f'{ROD}/kort', exist_ok=True)
    for n in 'vand groen vej stor bane hm'.split() + (['hav'] if not nd else []): cv2.imwrite(f'{ROD}/kort/{nd}m_{n}.png', cv2.imread(f'{PAK}/{nd}{n}.webp', 0), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    np.save(f'{ROD}/kort/{nd}hus.npy', (cv2.imread(f'{PAK}/{nd}hus.webp', 0).astype(f32) / 6).astype(np.float16))
if __name__ == '__main__':
    fra = byg if os.path.exists(f'{ROD}/osm/vand.json') else None
    (fra() if fra else pak_ud('')); farver(); taet(); (fra() if fra else pak_ud('t')); farver()
