"""En præget Dymo-strimmel: blankt plastik, hævede bogstaver med hvide spændingsmærker, rigtig glans, der flytter sig med lyset.
    q = strimmel('HVERDAGSTING', 128, lys=.3)      -> RGBA float, forud ganget (højde 128 px + kant)
    saet(I, q, x, y, rot, s)                         I = (H,W,3) float RGB 0-1; skygge følger med"""
import os, numpy as np, cv2, skia
from functools import lru_cache
f32 = np.float32; TTF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ttf')
@lru_cache(None)
def _tf(n): return skia.Typeface.MakeFromFile(f'{TTF}/{n}.ttf')
def _maske(s, h, ikon=None):
    f = skia.Font(_tf('barlow-condensed-600'), h * .86); f.setEdging(skia.Font.Edging.kAntiAlias); sp = h * .15; r = np.random.default_rng(len(s) * 7 + ord(s[0])); X = h * .42 + (h * .72 if ikon else 0); P = []
    for b in s: P.append((b, X)); X += f.measureText(b) + sp
    w = int(X - sp + h * .42); S = skia.Surface(w, h); c = S.getCanvas(); c.clear(0xff000000); p = skia.Paint(Color=0xffffffff, AntiAlias=True)
    for b, x in P: c.save(); c.translate(x, h * .5 + h * .30 + r.normal(0, h * .008)); c.rotate(float(r.normal(0, .5))); c.drawString(b, 0, 0, f, p); c.restore()
    if ikon:
        cx, cy, q = h * .72, h * .5, h * .27; st = skia.Paint(Color=0xffffffff, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=h * .085, StrokeCap=skia.Paint.kRound_Cap)
        if ikon == 'hjerte': k = skia.Path(); k.moveTo(cx, cy + q); k.cubicTo(cx - q * 1.9, cy - q * .2, cx - q * .9, cy - q * 1.35, cx, cy - q * .4); k.cubicTo(cx + q * .9, cy - q * 1.35, cx + q * 1.9, cy - q * .2, cx, cy + q); c.drawPath(k, p)
        elif ikon == 'plus': c.drawLine(cx - q, cy, cx + q, cy, st); c.drawLine(cx, cy - q, cx, cy + q, st)
        else: c.drawRoundRect(skia.Rect.MakeLTRB(cx - q * 1.15, cy - q * .95, cx + q * 1.15, cy + q * .6), q * .4, q * .4, p); k = skia.Path(); k.moveTo(cx - q * .5, cy + q * .4); k.lineTo(cx - q * .7, cy + q * 1.2); k.lineTo(cx + q * .2, cy + q * .5); k.close(); c.drawPath(k, p)
    return S.toarray()[..., 0].astype(f32) / 255
@lru_cache(64)
def strimmel(s, h=128, lys=0., ikon=None, farve=(.80, .045, .07)):
    z = 2; m = _maske(s, h * z, ikon); H, W = m.shape; b = lambda a, q: cv2.GaussianBlur(a, (0, 0), q * h * z / 128)
    y, x = np.mgrid[0:H, 0:W].astype(f32); r = np.random.default_rng(3); bul = cv2.resize(r.normal(0, 1, (4, W // 90 + 4)).astype(f32), (W, H), interpolation=cv2.INTER_CUBIC)
    d = np.minimum(np.minimum(y, H - y), np.minimum(x, W - x)) / (h * z); Z = 9 * b(m, 2.2) + 2.2 * b(m, 7) - 1.3 * np.exp(-(d / .03) ** 2) + bul * 1.1          # bogstaverne hæver sig, kanten falder
    Zx, Zy = cv2.Sobel(Z, cv2.CV_32F, 1, 0, scale=1 / 8), cv2.Sobel(Z, cv2.CV_32F, 0, 1, scale=1 / 8); k = 1.5; n = np.dstack([-Zx * k, -Zy * k, np.ones_like(Z)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    L = np.array([-.42 + lys * .5, -.62, .66], f32); L /= np.linalg.norm(L); V = np.array([0, 0, 1.], f32); Hh = (L + V) / np.linalg.norm(L + V); dif = np.clip((n * L).sum(2), 0, 1); sp = np.clip((n * Hh).sum(2), 0, 1)
    u = x / W - y / H * .10; baand = np.exp(-((u - (.18 + lys * .75)) / .10) ** 2) * .20 + np.exp(-((u - (.42 + lys * .75)) / .035) ** 2) * .12          # vinduet spejler sig i plastikken
    sn = b(r.normal(0, 1, (H, W)).astype(f32), 1.1); sn /= sn.std(); hv = np.clip(b(m, 1.5) * 1.45 - .22 + (sn * .06) * (m > .02), 0, 1); rand = np.clip(b(m, 5.5) * 1.1 - hv, 0, 1) * .22
    F = np.array(farve, f32); K = F * (.38 + .86 * dif[..., None]); hvid = np.array([.965, .945, .92], f32) * (.58 + .56 * dif[..., None]); K = K * (1 - hv[..., None]) + hvid * hv[..., None]; K = K + rand[..., None] * np.array([.55, .30, .30], f32)
    K = K + (sp ** 60 * .75 + sp ** 14 * .10)[..., None] + baand[..., None]; K = np.clip(K, 0, 1)
    tak = np.clip(np.minimum(x - 2 - 2.2 * np.abs(((y / (H / 7)) % 1) * 2 - 1), W - 3 - x), 0, 1) * np.clip(np.minimum(y - 1, H - 2 - y), 0, 1)
    q = np.dstack([K * tak[..., None], tak]); return cv2.resize(q, (W // z, H // z), interpolation=cv2.INTER_AREA)
def saet(I, q, x, y, rot=0., s=1., a=1., loeft=0., sk=.62):
    """midten i x,y. loeft = hvor højt den er over billedet (0 = klistret fast)"""
    h, w = q.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, s); M[:, 2] += (x - w / 2, y - h / 2); R = (abs(np.cos(np.radians(rot))) * w + abs(np.sin(np.radians(rot))) * h) * s / 2 + 60 + loeft; Q = (abs(np.sin(np.radians(rot))) * w + abs(np.cos(np.radians(rot))) * h) * s / 2 + 60 + loeft
    x0, x1, y0, y1 = int(max(0, x - R)), int(min(I.shape[1], x + R)), int(max(0, y - Q)), int(min(I.shape[0], y + Q))
    if x1 <= x0 or y1 <= y0: return I
    M[:, 2] -= (x0, y0); o = cv2.warpAffine(q, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR if s > .8 else cv2.INTER_AREA) * a; A = o[..., 3]
    if sk:
        N = np.float32([[1, 0, 5 + loeft * .5], [0, 1, 9 + loeft]]); S = cv2.GaussianBlur(cv2.warpAffine(A, N, (x1 - x0, y1 - y0)), (0, 0), 7 + loeft * .3) * sk; S2 = cv2.GaussianBlur(cv2.warpAffine(A, np.float32([[1, 0, 1], [0, 1, 3]]), (x1 - x0, y1 - y0)), (0, 0), 2) * .5 * (1 if loeft < 5 else 0); I[y0:y1, x0:x1] *= ((1 - S) * (1 - S2))[..., None]
    I[y0:y1, x0:x1] = I[y0:y1, x0:x1] * (1 - A[..., None]) + o[..., :3]; return I
if __name__ == '__main__':
    I = np.full((760, 1080, 3), .72, f32); I[:, :] *= np.linspace(.5, 1.1, 1080)[None, :, None]
    saet(I, strimmel('HVERDAGSTING', 132, .1), 540, 160, 4); saet(I, strimmel('HVERDAGSTING', 132, .6), 540, 380, -6)
    for i, (s, k) in enumerate((('LIKE', 'hjerte'), ('FØLG', 'plus'), ('SKRIV', 'boble'))): saet(I, strimmel(s, 104, .3, k), 220 + i * 320, 620, -2 + 2 * i)
    cv2.imwrite('f/dymo.png', (np.clip(I, 0, 1)[..., ::-1] * 255).astype(np.uint8))
