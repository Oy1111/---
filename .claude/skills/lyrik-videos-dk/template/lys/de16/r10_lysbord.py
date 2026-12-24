"""10 LYSBORDET (efter Holy Moly): kort klip af lys/lysbord/eksempel/branco.py. De sidste 24 slag (6 takter): luppen begynder på ham, går gennem fem billeder og finder ham igen. Branco - Ingen introduktion
ROD/../v er mappen med yt_branco/, dias/h/ og branco_ord.json (se branco.py)."""
import os, sys, inspect; sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)) + '/../lysbord/eksempel']; os.environ['ROD'] = os.environ.get('FILMROD', os.environ['ROD'] + '/../v')
import branco as F
N0, N = 720, 309; T0 = N0 / 30; A = F.A; F.T0 = T0; i_ = [q[1] for q in F.STOP].index('oeje1'); F.STOP = [(24.6, 's1', 1, -40, 0)] + F.STOP[i_:]
exec(inspect.getsource(F.K).replace('2 * np.pi * t / T;', '2 * np.pi * (t - T0) / (T - T0);'), F.__dict__)
def fremme(t):
    B = F.bord(); S = F._stop(); B.U = {}
    for i, s in enumerate(F.STOP[1:], 1): a, b = S[i][0], S[i + 1][1] if i + 1 < len(S) else A(31.5); B.U[(id(B.n[s[1]]), s[2])] = float(F.np.clip((t - a) / (b - a), 0, 1))
    B.U[(id(B.n['s1']), 1)] = 0.
def billede(n):
    n = n % N; t = (N0 + n) / 30; fremme(t); skia, W, H, ss, np = F.skia, F.W, F.H, F.ss, F.np; B = F.bord().tegn(F.K, t); S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0)
    for o, a, b in F.fraser():
        u = t + F.T - T0 if b > F.T and t < T0 + .3 else t
        if (a > T0 + .1) and a - .1 < u < b + .05: F.skriv(c, o, u, b)
    if t > A(31.4): F.slut(c, t)
    a = float(np.clip((T0 + 3.4 - t) / .2, 0, 1)); a = float(ss(F.T - .30, F.T - .05, t)) if t > F.T - .4 else a
    if a > 0: F.maerkat(c, 1150, ['POV: du finder kassen med', 'Brancos gamle billeder'], 41, a); F.maerkat(c, 1316, ['Branco', 'Ingen introduktion (4x4)'], 29, a)
    f = F.skrift('inter-900.ttf', 34); f.setSubpixel(True); x = W / 2 - 104
    for b_ in 'RAPFRADK': c.drawString(b_, x, 1770, f, F.G(255, .20, 4)); c.drawString(b_, x, 1770, f, F.G(30, .30)); x += f.measureText(b_) + 5
    q = S.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(F.f32) / 255; return F.ud8(B * (1 - q[..., 3:]) + q[..., :3] + F._korn(n % 4))[..., ::-1]
if __name__ == '__main__': import f16; f16.koer(billede, N)
