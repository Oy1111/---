"""det, de seks scener deler: tegning -> lineært lys, former med højde og glans, foto-udsnit, kamera og måling af lyden"""
import sti, json
from lys import *; from lys import _rgba, _tf
import soundfile as sf
X, Y = gitter()
def tegn(b, h, fn, z=1):
    """fn(c) tegner i skia. Giver (farve i lineært lys, alfa)"""
    S = skia.Surface(int(b * z), int(h * z)); c = S.getCanvas(); c.clear(0); c.scale(z, z); fn(c); q = _rgba(S); a = q[..., 3]; return lin(q[..., :3] / np.maximum(q[..., 3:], 1e-3) * 255), a
def mal(farve=0xFFFFFFFF, streg=0, **k):
    p = skia.Paint(AntiAlias=True, Color=farve, **k)
    if streg: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(streg); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def ord_(c, s, x, y, st, font='anton', farve=0xFF000000, midt=True, sp=0., p=None):
    f = skia.Font(_tf(font), st); f.setSubpixel(True); b = sum(f.measureText(q) for q in s) + sp * (len(s) - 1); x = x - b / 2 if midt else x
    for q in s: c.drawString(q, x, y, f, p or mal(farve)); x += f.measureText(q) + sp
    return b
def sdf(x, y, cx, cy, w, h, r): qx, qy = np.abs(x - cx) - w / 2 + r, np.abs(y - cy) - h / 2 + r; return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
def nor(h, k=1.): h = np.asarray(h, f32); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8; n = np.stack([-gx * k, -gy * k, np.ones_like(gx)], 2); return n / np.linalg.norm(n, axis=2, keepdims=True)
class Form:
    """en overflade lavet af et højdekort: farve (h, w, 3) eller tal, ruhed"""
    def __init__(s, hoej, farve, ru=.4, k=1.):
        s.n = nor(hoej, k); h, w = hoej.shape; s.farve = np.broadcast_to(f32(farve), (h, w, 3)).astype(f32).copy() if np.ndim(farve) < 3 else farve.astype(f32); s.ru = np.broadcast_to(f32(ru), (h, w)).astype(f32).copy(); s.ao = np.ones((h, w), f32); s.hoej = hoej
def bland(A, B, a):
    """to overflader i én: B dér, hvor a er 1"""
    M = Form.__new__(Form); q = a[..., None]; n = A.n * (1 - q) + B.n * q; M.n = (n / np.linalg.norm(n, axis=2, keepdims=True)).astype(f32); M.farve = (A.farve * (1 - q) + B.farve * q).astype(f32); M.ru = (A.ru * (1 - a) + B.ru * a).astype(f32); M.ao = (A.ao * (1 - a) + B.ao * a).astype(f32); return M
def flyt(I, a, M, w=W, h=H):
    """lagt ind i billedet med en 2x3-matrix. I er lineært lys, a er alfa"""
    M = f32(M); q = cv2.warpAffine(I * a[..., None], M, (w, h), flags=cv2.INTER_AREA if abs(M[0, 0]) < .7 else cv2.INTER_LINEAR); b = cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_LINEAR); return q, b
def sted(cx, cy, b, h, z=1., rot=0.):
    """matrix: midten af et (b, h)-billede lægges på (cx, cy)"""
    r = math.radians(rot); c, s = math.cos(r) * z, math.sin(r) * z; return f32([[c, -s, cx - c * b / 2 + s * h / 2], [s, c, cy - s * b / 2 - c * h / 2]])
def over(L, q, a): L *= (1 - a[..., None]); L += q; return L
def kam(L, z, x=540., y=960., dx=0., dy=0., rot=0.):
    M = cv2.getRotationMatrix2D((x, y), rot, z); M[:, 2] += (dx, dy); return cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def foto(f, x, y, b, h=None, ud=(300, 300), graa=True):
    """udsnit af et foto (x, y, b, h er dele af billedet, 0-1)"""
    I = cv2.imread(f'{sti.ROD}/rap/{f}'); hh, ww = I.shape[:2]; h = h or b * ww / hh * ud[1] / ud[0]; I = I[int(y * hh):int((y + h) * hh), int(x * ww):int((x + b) * ww)]; I = cv2.resize(I, ud, interpolation=cv2.INTER_AREA if I.shape[0] > ud[1] else cv2.INTER_CUBIC); return cv2.cvtColor(I, cv2.COLOR_BGR2GRAY) if graa else I[..., ::-1]
def kurve(sang, a, sek, hz=30, lav=None, slap=.80):
    """sangens styrke pr. billede (0-1). lav = kun bassen under så mange Hz"""
    x, sr = sf.read(f'{sti.ROD}/lyd/{sang}.wav'); x = x.mean(1)[int(a * sr):int((a + sek) * sr) + sr // 10]
    if lav: F = np.fft.rfft(x); F[int(lav * len(x) / sr):] = 0; x = np.fft.irfft(F, len(x))
    n = sr // hz; R = np.sqrt([np.mean(x[i * n:(i + 1) * n] ** 2) + 1e-12 for i in range(int(sek * hz) + 2)]); R = R / np.percentile(R, 97); U = []; v = 0.
    for r in R: v = max(r, v * slap); U.append(v)
    return np.clip(U, 0, 1.2)
