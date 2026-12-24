#!/usr/bin/env python3
"""Find det ÆGTE logo for et mærke, og læg det i biblioteket (template/ting/maerker/logoer.json), så det kan laves i alle materialer.

    python3 stile/logo.py liste                        hvilke logoer der allerede ligger klar
    python3 stile/logo.py find "red bull"              leder i biblioteket og i de store logosamlinger
    python3 stile/logo.py hent red-bull c:red-bull     lægger et fund i biblioteket (kilden står i svaret fra find)
    python3 stile/logo.py hent lunar https://www.lunar.app/Lunar-logo.svg          officiel svg-fil fra mærkets egen side
    python3 stile/logo.py side https://www.netto.dk/   viser de logofiler og indlejrede logoer, der ligger på en side
    python3 stile/logo.py hent netto "https://www.netto.dk/#0"                     nr. 0 af de indlejrede logoer på siden
    python3 stile/logo.py spor lidl billede.png        tegner et logo af fra et rent billede (få, flade farver)
    python3 stile/logo.py ark ud.png [navne]           kontaktark over biblioteket

Samlingerne hentes med npm første gang og lægges i /tmp (LOGO_GEM bestemmer hvor). Mangler svg-værktøjet: pip install picosvg lxml"""
import sys, os, re, json, html, subprocess, functools, urllib.request, ssl, tempfile
HER = os.path.dirname(os.path.realpath(__file__)); TING = os.path.normpath(os.path.join(HER, '..', 'template', 'ting')); sys.path.insert(0, TING)
from faelles import svgsti
BIB = os.path.join(TING, 'maerker', 'logoer.json')
GEM = os.environ.get('LOGO_GEM', os.path.join(tempfile.gettempdir(), 'logo-samlinger'))
PAK = {'c': '@iconify-json/thesvg-color', 't': '@iconify-json/thesvg', 'l': '@iconify-json/logos', 'b': 'brands-logo', 'x': '@xsolla/xui-logos-brand', 'k': 'car-brand-logos', 's': 'simple-icons', 'p': '@iconify-json/cib'}
norm = lambda s: re.sub('[^a-z0-9]', '', s.lower().replace('æ', 'ae').replace('ø', 'oe').replace('å', 'aa'))
def _net(url, tid=20):
    ca = '/root/.ccr/ca-bundle.crt'; c = ssl.create_default_context(cafile=ca if os.path.exists(ca) else None); r = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36', 'Accept-Language': 'da,en'})
    with urllib.request.urlopen(r, timeout=tid, context=c) as q: return q.read()
def _pakke(k):
    """henter en samling med npm én gang og giver mappen"""
    m = os.path.join(GEM, k)
    if not os.path.isdir(m):
        t = m + '.ny'; os.makedirs(t, exist_ok=True); f = subprocess.run(['npm', 'pack', PAK[k], '--silent'], cwd=GEM, capture_output=True, text=True, timeout=110).stdout.split()[-1]; subprocess.run(['tar', '-xzf', os.path.join(GEM, f), '-C', t, '--strip-components=1'], check=True); os.remove(os.path.join(GEM, f)); os.rename(t, m)
    return m
@functools.lru_cache(None)
def samling(k):
    """{normeret navn: (navn, funktion der giver svg)}"""
    m = _pakke(k); o = {}
    if k in 'ctlp':
        d = json.load(open(m + '/icons.json')); W0, H0 = d.get('width', 16), d.get('height', 16)
        for n, q in d['icons'].items(): o[norm(n)] = (n, (lambda q=q: '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="%g %g %g %g">%s</svg>' % (q.get('left', 0), q.get('top', 0), q.get('width', W0), q.get('height', H0), q['body'])))
        return o
    rod = {'b': m + '/logos', 'x': m + '/assets', 'k': m, 's': m + '/icons'}[k]
    for r, _, F in os.walk(rod):
        for f in F:
            if f.endswith('.svg'): n = os.path.splitext(f)[0].replace('logo_', '').replace('-logo', ''); o[norm(n)] = (n, (lambda p=os.path.join(r, f): open(p, encoding='utf8', errors='ignore').read()))
    return o
def kandidater(s, kun='clbxkts'):
    """[(kilde, navn)] med de nærmeste først"""
    q = norm(s); L = []
    for k in kun:
        try: S = samling(k)
        except Exception as e: print('kunne ikke hente', PAK[k], str(e)[:80], file=sys.stderr); continue
        L += [(n == q, k + ':' + S[n][0]) for n in S if n == q or (len(q) > 3 and q in n)]
    return [n for _, n in sorted(L, key=lambda z: (not z[0], len(z[1])))]
# ---------- svg til flade lag ----------
def rens(s, farve=None):
    s = re.sub(r'<\?xml.*?\?>|<!DOCTYPE[^>\[]*(\[.*?\])?>|<!--.*?-->', '', s, flags=re.S); css = {}
    for st in re.findall(r'<style[^>]*>(.*?)</style>', s, re.S):
        for sel, krop in re.findall(r'([^{}]+)\{([^{}]*)\}', re.sub(r'<!\[CDATA\[|\]\]>', '', st)):
            for z in sel.split(','):
                z = z.strip().split()[-1] if z.strip() else ''
                if z.startswith('.'): css[z[1:]] = css.get(z[1:], '') + ';' + krop.strip()
    def kl(m): t = m.group(0); k = re.search(r'\sclass="([^"]*)"', t); st = ';'.join(css.get(c, '') for c in k.group(1).split()).strip(';'); t = t.replace(k.group(0), ''); e = re.search(r'\sstyle="([^"]*)"', t); t = t.replace(e.group(0), '') if e else t; st = (st + ';' + e.group(1)) if e else st; return re.sub(r'^<([\w:]+)', lambda q: '<%s style="%s"' % (q.group(1), st.replace('"', "'")), t) if st else t
    s = re.sub(r'<[\w:]+\b[^>]*\sclass="[^"]*"[^>]*>', kl, s); s = re.sub(r'<style.*?</style>', '', s, flags=re.S); s = re.sub(r'\s(?:data-[\w-]+|aria-[\w-]+|focusable|role|tabindex)(?:="[^"]*")?(?=[\s>/])', '', s); s = re.sub(r'="(-?[\d.]+)px"', r'="\1"', s); s = re.sub(r'<(/?)switch\b[^>]*>', r'<\1g>', s); s = re.sub(r'\shref="#', ' xlink:href="#', s)
    s = re.sub('currentColor', farve or '#111111', s, flags=re.I); s = re.sub(r'var\(--[\w-]+\s*,?\s*([^)]*)\)', lambda m: m.group(1).strip() or (farve or '#111111'), s)
    if 'xmlns=' not in s.split('>')[0]: s = s.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    if 'xlink:' in s and 'xmlns:xlink' not in s: s = s.replace('<svg', '<svg xmlns:xlink="http://www.w3.org/1999/xlink"', 1)
    if 'viewBox' not in s:
        w, h = re.search(r'<svg[^>]*\swidth="([\d.]+)', s), re.search(r'<svg[^>]*\sheight="([\d.]+)', s); s = s.replace('<svg', '<svg viewBox="0 0 %s %s"' % (w.group(1) if w else 100, h.group(1) if h else 100), 1)
    from lxml import etree
    r = etree.fromstring(s[s.index('<svg'):].encode('utf8'), etree.XMLParser(recover=True, huge_tree=True))
    for e in list(r.iter()):
        n = etree.QName(e).localname if isinstance(e.tag, str) else '#'
        if n in ('mask', 'filter', 'foreignObject', 'image', 'title', 'desc', 'metadata', 'animate', 'animateTransform', 'namedview', 'text', 'script', '#') and e.getparent() is not None: e.getparent().remove(e)
        elif n != '#': [e.attrib.pop(k) for k in list(e.attrib) if k in ('mask', 'filter') or 'inkscape' in k or 'sodipodi' in k or '/XML/' in k]
    return etree.tostring(r).decode()
def _hex(f):
    from picosvg.svg_transform import Affine2D
    import skia
    navne = {'white': '#ffffff', 'black': '#000000', 'red': '#ff0000', 'blue': '#0000ff', 'yellow': '#ffff00', 'green': '#008000', 'gold': '#ffd700', 'silver': '#c0c0c0', 'gray': '#808080', 'grey': '#808080', 'none': None, 'transparent': None, 'navy': '#000080', 'orange': '#ffa500'}
    f = f.strip().lower()
    if f in navne: return navne[f]
    if f.startswith('#'): return '#' + ''.join(c * 2 for c in f[1:4]) if len(f) in (4, 5) else f[:7]
    m = re.match(r'rgba?\(([^)]*)\)', f)
    if m: v = [float(q.strip('% ')) * (2.55 if '%' in q else 1) for q in re.split(r'[ ,/]+', m.group(1).strip())[:3]]; return '#%02x%02x%02x' % tuple(int(min(255, max(0, q)) + .5) for q in v)
    return '#111111'
def lag(svg, farve=None):
    """svg -> (højde/bredde, [[sti, farve]]) normeret til bredden 1000. farve er '#rrggbb' eller en overgang {'l' eller 'r': punkter, 's': [[plads, farve]]}"""
    from picosvg.svg import SVG; from picosvg.svg_types import SVGPath
    p = SVG.fromstring(rens(svg, farve)).topicosvg(allow_text=True); r = p.toetree() if hasattr(p, 'toetree') else p.svg_root; G = {}; NS = '{http://www.w3.org/2000/svg}'
    for g in r.iter(NS + 'linearGradient', NS + 'radialGradient'):
        S = []
        for z in g.iter(NS + 'stop'):
            st = dict(q.split(':', 1) for q in (z.get('style') or '').split(';') if ':' in q); o = z.get('offset', '0'); o = float(o.strip('%')) / (100 if '%' in o else 1); S.append([round(min(1, max(0, o)), 3), _hex(st.get('stop-color', z.get('stop-color', '#000')).strip()) or '#000000'])
        G[g.get('id')] = (g, S)
    L = []
    for e in r.iter(NS + 'path'):
        if any(a.tag in (NS + 'defs', NS + 'clipPath') for a in e.iterancestors()): continue
        f, o = e.get('fill', '#000000'), float(e.get('opacity', 1)) * float(e.get('fill-opacity', 1)); q = SVGPath(d=e.get('d')).absolute(); q = q.explicit_lines(); q = q.expand_shorthand(); q = q.arcs_to_cubics(); K = [(k.upper(), list(v)) for k, v in q.as_cmd_seq()]
        if o < .06 or len(K) < 3 or f == 'none': continue
        L.append((K, f, e.get('fill-rule') == 'evenodd'))
    if not L: raise ValueError('ingen flader i filen')
    kasse = lambda K: svgsti(''.join(k + ' '.join('%.4f' % z for z in v) for k, v in K)).computeTightBounds()
    if len(L) > 1 and not L[0][1].startswith('url') and _hex(L[0][1]) in ('#ffffff', '#fefefe') and len(L[0][0]) < 7:          # en hvid kasse bag logoet hører ikke til logoet
        a, R_ = kasse(L[0][0]), [kasse(K) for K, _, _ in L[1:]]
        if all(a.left() <= b.left() + 1e-3 and a.right() >= b.right() - 1e-3 and a.top() <= b.top() + 1e-3 and a.bottom() >= b.bottom() - 1e-3 for b in R_): L = L[1:]
    stier = [svgsti(''.join(k + ' '.join('%.4f' % z for z in v) for k, v in K)) for K, _, _ in L]; B = [q.computeTightBounds() for q in stier]; x0, y0, x1, y1 = min(b.left() for b in B), min(b.top() for b in B), max(b.right() for b in B), max(b.bottom() for b in B); s = 1000. / max(1e-6, x1 - x0); ud = []
    pkt = lambda x, y: (round((x - x0) * s, 1), round((y - y0) * s, 1)); tal_ = lambda z: ('%.1f' % z).rstrip('0').rstrip('.') if '.' in '%.1f' % z else '%.1f' % z
    for (K, f, eo), tb in zip(L, B):
        if f.startswith('url('):
            g, S = G.get(f[5:-1], (None, [[0, '#888888']]))
            if g is None or len(S) < 2: F = S[0][1] if S else '#888888'
            else:
                T = [1, 0, 0, 1, 0, 0]; m = re.match(r'matrix\(([^)]*)\)', g.get('gradientTransform', '')); T = [float(v) for v in re.split(r'[ ,]+', m.group(1).strip())] if m else T; A = lambda x, y: pkt(T[0] * x + T[2] * y + T[4], T[1] * x + T[3] * y + T[5]); bb = g.get('gradientUnits', 'objectBoundingBox') != 'userSpaceOnUse'
                tal = lambda n, d: float(str(g.get(n, d)).strip('%')) / (100 if '%' in str(g.get(n, d)) else 1); KK = (lambda x, y: A(tb.left() + x * tb.width(), tb.top() + y * tb.height())) if bb else A
                if g.tag.endswith('linearGradient'): F = {'l': [*KK(tal('x1', 0), tal('y1', 0)), *KK(tal('x2', 1), tal('y2', 0))], 's': S}
                else: cx, cy, rr = tal('cx', .5), tal('cy', .5), tal('r', .5); c0, c1, c2 = KK(cx, cy), KK(cx + rr, cy), KK(cx, cy + rr); F = {'r': [*c0, round((((c1[0] - c0[0]) ** 2 + (c1[1] - c0[1]) ** 2) ** .5 + ((c2[0] - c0[0]) ** 2 + (c2[1] - c0[1]) ** 2) ** .5) / 2, 1)], 's': S}
        else: F = _hex(f)
        if F is None: continue
        d = ''.join(k + ' '.join(tal_((z - (x0 if i % 2 == 0 else y0)) * s) for i, z in enumerate(v)) for k, v in K); ud.append([d, F, 1] if eo else [d, F])
    return round((y1 - y0) / (x1 - x0), 4), ud
def side(url):
    """(filer, indlejrede) logoer på en side"""
    s = _net(url).decode('utf8', 'ignore'); t = html.unescape(s.replace('\\u002F', '/').replace('\\/', '/')); F = sorted({urllib.parse.urljoin(url, q) for q in re.findall(r'[^"\'\s()<>\\,]+?\.svg(?:\?[^"\'\s()<>\\,]*)?', t)}, key=lambda q: (not re.search('logo', q, re.I), len(q)))
    return F, [m.group() for m in re.finditer(r'<svg\b.*?</svg>', s, re.S) if len(m.group()) > 500]
import urllib.parse
def svg_fra(kilde):
    if re.match(r'^[a-z]:', kilde) and not kilde.startswith('http'): return samling(kilde[0])[norm(kilde[2:].replace('logo_', '').replace('-logo', ''))][1]()
    if '#' in kilde and kilde.split('#')[1].isdigit(): return side(kilde.split('#')[0])[1][int(kilde.split('#')[1])]
    return (_net(kilde) if kilde.startswith('http') else open(kilde, 'rb').read()).decode('utf8', 'ignore')
def farve_af(kilde):
    """den officielle farve til ensfarvede logoer (fra simple-icons)"""
    try: d = json.load(open(_pakke('s') + '/data/simple-icons.json')); d = d if isinstance(d, list) else d['icons']; n = norm(kilde.split(':')[-1]); return next(('#' + q['hex'] for q in d if norm(q['title']) == n or norm(q.get('slug', '')) == n), None)
    except Exception: return None
def bibliotek(): return json.load(open(BIB, encoding='utf8')) if os.path.exists(BIB) else {}
def gem(navn, hb, L, kilde):
    d = bibliotek(); d[navn] = {'h': hb, 'lag': L, 'kilde': kilde}; os.makedirs(os.path.dirname(BIB), exist_ok=True); t = BIB + '.ny'
    open(t, 'w', encoding='utf8').write('{\n' + ',\n'.join('%s: %s' % (json.dumps(k, ensure_ascii=False), json.dumps(d[k], ensure_ascii=False, separators=(',', ':'))) for k in sorted(d)) + '\n}\n'); os.replace(t, BIB)
def hent(navn, kilde, farve=None): hb, L = lag(svg_fra(kilde), farve or farve_af(kilde)); gem(navn, hb, L, kilde.split('?')[0]); return hb, L
def spor(navn, fil, farver=None, udsnit=None, kilde='sporet fra et billede', bort='#ffffff', nye=None, n=5, glat=1.):
    """få, flade farver -> glatte flader. farver = palet ['#..'] (ellers findes den), bort = baggrundens farve (None = behold), nye = {fundet farve: rigtig farve}, udsnit = (x0, y0, x1, y1)"""
    import cv2, numpy as np
    a = cv2.imread(fil, cv2.IMREAD_UNCHANGED) if isinstance(fil, str) else fil; a = a[udsnit[1]:udsnit[3], udsnit[0]:udsnit[2]] if udsnit else a; a = cv2.cvtColor(a, cv2.COLOR_GRAY2BGR) if a.ndim == 2 else a; f_ = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32); a = a.astype(np.float32)
    if a.shape[2] == 4: al = a[..., 3:] / 255; a = a[..., :3] * al + (f_(bort)[::-1] if bort else 255.) * (1 - al)
    a = a[..., ::-1]; k = max(2, int(1500 // max(a.shape[:2]))); a = cv2.GaussianBlur(cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), (0, 0), k * .32 * glat)
    if farver is None: r = np.random.default_rng(1); q = a.reshape(-1, 3); C = cv2.kmeans(q[r.integers(0, len(q), 30000)], n, None, (3, 60, .5), 4, cv2.KMEANS_PP_CENTERS)[2]; M = []; [M.append(c) for c in C if all(np.linalg.norm(c - m) > 46 for m in M)]
    else: M = [f_(h) for h in farver]
    I = np.argmin(np.stack([((a - m) ** 2).sum(-1) for m in M]), 0); ud = []; s_ = 1000. / a.shape[1]
    if bort is None:                                                                                    # hvidt, der når ud til kanten, er luft
        for i, m_ in enumerate(M):
            if min(m_) > 238: _, Z = cv2.connectedComponents((I == i).astype(np.uint8)); ud_ = np.unique(np.concatenate([Z[0], Z[-1], Z[:, 0], Z[:, -1]])); I = np.where(np.isin(Z, ud_[ud_ > 0]), -1, I)
    ant = [(I == i).sum() for i in range(len(M))]
    for i in np.argsort(ant)[::-1]:
        h = '#%02x%02x%02x' % tuple(int(min(255, max(0, v)) + .5) for v in M[i])
        if ant[i] < I.size * 6e-4 or (bort and np.linalg.norm(M[i] - f_(bort)) < 40): continue
        m = (cv2.GaussianBlur((I == i).astype(np.float32), (0, 0), k * .45 * glat) > .5).astype(np.uint8); d = ''
        for q in cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]:
            if cv2.contourArea(q) < (k * 1.3) ** 2: continue
            q = cv2.approxPolyDP(q, k * .11, True)[:, 0].astype(np.float32) * s_; d += 'M' + 'L'.join('%.1f %.1f' % tuple(z) for z in q) + 'Z'
        if d and (nye or {}).get(h, h): ud.append([d, (nye or {}).get(h, h), 1])
    P_ = [svgsti(z[0], True).computeTightBounds() for z in ud]; x0, y0, x1, y1 = min(b.left() for b in P_), min(b.top() for b in P_), max(b.right() for b in P_), max(b.bottom() for b in P_); g = 1000. / (x1 - x0)
    def fl(d): v = re.findall(r'[MLZ]|-?[\d.]+', d); o, i = [], 0; return ''.join((lambda t: t)(z) for z in _flyt(v, x0, y0, g))
    ud = [[fl(z[0]), *z[1:]] for z in ud]; gem(navn, round((y1 - y0) / (x1 - x0), 4), ud, kilde); return ud
def _flyt(v, x0, y0, g):
    i = 0
    while i < len(v):
        if v[i] in 'MLZ': yield v[i]; i += 1
        else: yield '%.1f %.1f' % ((float(v[i]) - x0) * g, (float(v[i + 1]) - y0) * g); i += 2
def plade(navn, farve, margen=.12, rund=.12, form='kasse'):
    """lægger en plade i mærkets farve bag et hvidt logo (kasse eller skive)"""
    d = bibliotek(); q = d[navn]; h = q['h'] * 1000
    if form == 'skive': r = max(1000, h) / 2 * (1 + margen); w, H = 2 * r, 2 * r; k = .5523 * r; b = 'M%g %gC%g %g %g %g %g %gC%g %g %g %g %g %gC%g %g %g %g %g %gC%g %g %g %g %g %gZ' % (r, 0, r + k, 0, 2 * r, r - k, 2 * r, r, 2 * r, r + k, r + k, 2 * r, r, 2 * r, r - k, 2 * r, 0, r + k, 0, r, 0, r - k, r - k, 0, r, 0)
    else: m = 1000 * margen; w, H = 1000 + 2 * m, h + 2 * m; r = min(w, H) * rund; b = 'M%g 0L%g 0Q%g 0 %g %gL%g %gQ%g %g %g %gL%g %gQ0 %g 0 %gL0 %gQ0 0 %g 0Z' % (r, w - r, w, w, r, w, H - r, w, H, w - r, H, r, H, H, H - r, r, r)
    s = 1000. / w; dx, dy = (w - 1000) / 2, (H - h) / 2; t = lambda d_, a, b_: re.sub(r'(-?[\d.]+)[ ,](-?[\d.]+)', lambda m: '%.1f %.1f' % ((float(m.group(1)) + a) * s, (float(m.group(2)) + b_) * s), d_); fa = lambda f: f if isinstance(f, str) else {kk: ([round((v + (dx if i % 2 == 0 else dy)) * s, 1) for i, v in enumerate(vv[:4 if kk == 'l' else 2])] + ([round(vv[2] * s, 1)] if kk == 'r' else []) if kk != 's' else vv) for kk, vv in f.items()}
    d[navn] = {'h': round(H / w, 4), 'lag': [[t(b, 0, 0), farve]] + [[t(re.sub(r'(?<=\d)-', ' -', z[0]), dx, dy), fa(z[1]), *z[2:]] for z in q['lag']], 'kilde': q['kilde']}; gem(navn, d[navn]['h'], d[navn]['lag'], q['kilde'])
if __name__ == '__main__':
    A = sys.argv[1:] or ['liste']
    if A[0] == 'liste': d = bibliotek(); print(len(d), 'logoer:', ', '.join(d))
    elif A[0] == 'find': q = norm(A[1]); print('i biblioteket:', ', '.join(k for k in bibliotek() if q in norm(k)) or 'intet'); print('i samlingerne:', '  '.join(kandidater(A[1])[:24]) or 'intet. Prøv mærkets egen side med: logo.py side URL')
    elif A[0] == 'side': F, I = side(A[1]); print('\n'.join(F[:25])); [print('#%d' % i, len(q), 'tegn', (re.search(r'viewBox="([^"]*)"', q) or [0, '?'])[1]) for i, q in enumerate(I[:20])]
    elif A[0] == 'hent': hb, L = hent(A[1], A[2], A[3] if len(A) > 3 else None); print(A[1], 'gemt,', len(L), 'lag, h/b', hb)
    elif A[0] == 'spor': print(A[1], 'gemt,', len(spor(A[1], A[2], A[3].split(',') if len(A) > 3 else None)), 'farver')
    elif A[0] == 'ark': import maerker; maerker.ark_over(A[1], A[2:])
