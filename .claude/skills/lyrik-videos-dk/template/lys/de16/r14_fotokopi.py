"""14 REVET FOTOKOPI (efter Top Boy): kort klip af lys/fotokopi/eksempel/node.py. De sidste 24 slag (6 takter) fra FLOUS til slutkortet, og slutkortet bliver revet væk til loopet. Node - Pull Up
ROD/../v er mappen med yt_node/, rap/node/ og node_ord.json (se node.py)."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)) + '/../fotokopi/eksempel']; os.environ['ROD'] = os.environ.get('FILMROD', os.environ['ROD'] + '/../v')
import node as F
N0, N = 551, 313; T0 = N0 / 30; TE = F.T; F.T = 99.; F.MAERKAT = "POV: du gi'r, hvad du får"; i_ = [q[1] for q in F.SC].index(F.s10); F.SC = [(T0, F.s10, 'riv', .24)] + F.SC[i_ + 1:]; skia, np = F.skia, F.np
def billede(n):
    n = n % N; t = (N0 + n) / 30 + 1e-4; i = max(j for j, q in enumerate(F.SC) if q[0] <= t); a, _, typ, d = F.SC[i]; O_ = F.side(i, t, n); k = (t - a + .017) / d
    if k < 1: A_ = F.side(i - 1, t if i else t + TE - T0, n + (0 if i else N)); O_ = F.scan(A_, O_, k) if typ == 'scan' else F.riv(A_, O_, k, seed=i) if typ == 'riv' else F.glid(A_, O_, k, 1 if typ == 'glid' else -1, i)
    u = t - T0
    if u < 3.8: q = skia.Surface(F.W, 110); q.getCanvas().clear(0); q.getCanvas().drawImage(F._maerkat(), 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=float(np.clip(min((3.8 - u) / .2, (u - .10) / .12), 0, 1)))); q = q.toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(F.f32) / 255; y = 1236 if i else 1492; O_[y:y + 110] = O_[y:y + 110] * (1 - q[..., 3:]) + q[..., :3]      # under FLOUS i første scene
    v = F._vand() * .30; O_[1410:1470] = O_[1410:1470] * (1 - v) + .52 * v; return F.ud8(O_)
if __name__ == '__main__': import f16; f16.koer(billede, N)
