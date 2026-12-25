"""70 ægte ting fotograferet én gang lige oppefra i seks lys (over, øst, nord, vest, syd, himmel). Tingen er 2D bagefter, men får rigtig glans og skygge
fra den lampe, du giver den, uanset hvor den ligger, og hvordan den drejer.

    import oppefra
    oppefra.tegn(c, 'krus', 540, 1300, 420, rot=12, lampe=(540 + 300 * math.sin(t * 3), 700, 900))
    K, A, Z, ppc = oppefra.lager('noegle')          # de rå lag til en numpy-motor (se mand-over-bord/kode/motor.py)
    python3 oppefra.py ark ark.jpg                  # alle tingene med navn

Mål i cm står i oppefra/maal.json. Nye ting laves i fotostudiet: mand-over-bord/st/ (studio.py, og bagefter pak.py)."""
import os, json, math, functools, numpy as np, cv2, skia
HER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oppefra'); MAAL = json.load(open(os.path.join(HER, 'maal.json'))); NAVNE = sorted(MAAL); f32 = np.float32


@functools.lru_cache(16)
def lager(navn):
    """K (6,h,w,3) lineært lys, forudganget med alfa · A alfa · Z højde i cm · pixel pr. cm"""
    m = MAAL[navn]; q = cv2.imread(os.path.join(HER, navn + '-a.webp'), cv2.IMREAD_UNCHANGED).astype(f32) / 255; h, w = q.shape[:2]; I = cv2.imread(os.path.join(HER, navn + '.webp'))[..., ::-1].astype(f32) / 255
    K = np.expm1(I * np.log1p(20 * m['lys'])) / 20 if m.get('kode') == 'log' else I * I * m['lys']
    return K.astype(f32).reshape(6, h, w, 3), q[..., 2], q[..., 1] * m['hoej'], m['ppc']


def vaegte(vx, vy, rot=0.):
    """hvor meget hvert af de fem lamper-lys tæller. (vx, vy) = retningen til lampen delt med lampens højde (y opad), rot = tingens drejning i grader"""
    r = math.radians(rot); c, d = math.cos(r), math.sin(r); ux, uy = vx * c - vy * d, vx * d + vy * c; L = 1 / math.sqrt(1 + ux * ux + uy * uy); bx, by = abs(ux) * L * 1.414, abs(uy) * L * 1.414
    return max(.12, L - (bx + by) * .7071), bx if ux > 0 else 0, by if uy > 0 else 0, bx if ux <= 0 else 0, by if uy <= 0 else 0


@functools.lru_cache(64)
def belyst(navn, vx, vy, rot, varme=(1., .72, .42), styrke=1.5, kold=(.35, .55, .85), himmel=.42, br=0):
    """tingen med lys på som skia-billede (forudganget sRGB). br = bredde i pixel (0 = fuld størrelse)"""
    K, A, Z, ppc = lager(navn); g = vaegte(vx, vy, rot); I = sum(K[i] * g[i] for i in range(5)) * np.array(varme, f32) * styrke + K[5] * np.array(kold, f32) * himmel
    if br and br < A.shape[1]: s = (br, max(1, round(br * A.shape[0] / A.shape[1]))); I, A = cv2.resize(I, s, interpolation=cv2.INTER_AREA), cv2.resize(A, s, interpolation=cv2.INTER_AREA)
    a = np.clip(A, 0, 1)[..., None]; q = I / np.maximum(a, 1e-3); q = q * (1 + q / 6.) / (1 + q * .55); q = np.where(q <= .0031308, q * 12.92, 1.055 * np.maximum(q, 1e-6) ** (1 / 2.4) - .055); q = np.clip(q, 0, 1) * a
    return skia.Image.fromarray((np.dstack([q, a]) * 255 + .5).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType, copy=True)


def tegn(c, navn, x, y, b, rot=0., lampe=(540, 800, 900), z=0., skygge=.55, alfa=1., **lys):
    """tegner tingen med midten i (x, y) og bredden b. lampe = (x, y, højde over bordet) i samme mål. z = hvor højt den svæver"""
    m = MAAL[navn]; lx, ly, lh = lampe; vx, vy = (lx - x) / lh, -(ly - y) / lh; e = b / m['b']; hoej = m['hoej'] * e; br = int(b * 1.15) if b * 1.15 < m['b'] * m['ppc'] else 0
    im = belyst(navn, round(vx, 1), round(vy, 1), round(rot / 3) * 3, br=br, **lys); s = b / im.width()
    if skygge:
        c.save(); d = (z + hoej * .45) / lh; c.translate(x - (lx - x) * d, y - (ly - y) * d); c.rotate(rot); c.scale(s, s); p = skia.Paint(AntiAlias=True, ColorFilter=skia.ColorFilters.Blend(skia.Color4f(.02, .015, .02, skygge * alfa).toColor(), skia.BlendMode.kSrcIn), ImageFilter=skia.ImageFilters.Blur((3 + hoej * .10 + z * .06) / s, (3 + hoej * .10 + z * .06) / s)); c.drawImage(im, -im.width() / 2, -im.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p); c.restore()
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawImage(im, -im.width() / 2, -im.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True, Alphaf=alfa)); c.restore()


def ark(ud, kol=8, f=190):
    """oversigt over alle tingene med navn"""
    n = len(NAVNE); W, H = kol * f, (n + kol - 1) // kol * (f + 26); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(skia.Color(96, 66, 44)); ty = skia.Font(skia.Typeface('DejaVu Sans'), 15)
    for i, q in enumerate(NAVNE): m = MAAL[q]; x, y = i % kol * f + f / 2, i // kol * (f + 26) + f / 2; b = f * .86 * min(1, m['b'] / m['h']); tegn(c, q, x, y, b, lampe=(x - 150, y - 260, 420)); c.drawString(q, x - ty.measureText(q) / 2, y + f / 2 + 12, ty, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))
    cv2.imwrite(ud, S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == '__main__':
    import sys; ark(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oppefra', 'ark.jpg'))
