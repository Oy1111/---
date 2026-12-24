"""08 PROJEKTOREN (efter Gadepenge): kort klip af lys/projektor/eksempel/lamin.py. De sidste 20 slag (5 takter), så det begynder og slutter på HUNDREDE PROCENT. Lamin - 100 %
ROD/../v er mappen med yt_lamin/ og lamin_ord.json (se lamin.py). Skal et andet stykke klippes ud: find to huller i sangen med et helt antal takter imellem, ret N0 og start-scenen."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)) + '/../projektor/eksempel']; os.environ['ROD'] = os.environ.get('FILMROD', os.environ['ROD'] + '/../v')
import lamin as F
N0, N = 619, 281; T0 = N0 / 30; F.SC = [(T0, F.s11)] + [q for q in F.SC if q[0] > F.t_(F.O11) + .3]; f32 = F.f32
def billede(n):
    n = n % N; t = (N0 + n) / 30 + 1e-4; i = max(j for j, (a, _) in enumerate(F.SC) if a <= t); a, f = F.SC[i]; L, o, px, hk = f(t); u = t - a; z = F.SC[i + 1][0] if i + 1 < len(F.SC) else F.T; hurtig = z - a < .4; ss, np = F.ss, F.np
    if u < .12 and i and not hurtig: v = 1 - F.ud(u / .12); L = F.film(L, -90 * v * (1 if i % 2 else -1), 46 * v)
    k = (.9 if not hurtig else .35) * np.exp(-u / .22) + .07; e = max(0, 1 - (z - t) / .12); st = (1 - .55 * e) if not hurtig else 1.; k += (.9 if z == F.T else .35) * e * (not hurtig); q = ss(F.T - .24, F.T - .03, t); st = 1 - .995 * q if z == F.T else st; L = F.film(L, -70 * q, 40 * q) if z == F.T and q > 0 else L
    if i == 0 and u < .3: st *= .07 + .93 * ss(0, .3, u)
    O = F.faerdig(L, o, t, F.T, (px, k), hk, st, n=n)
    if t - T0 < 3.6: mk = min(1, (3.6 - t + T0) / .2, (t - T0 + .03) / .16); q, al = F._maerkat(); y0 = 1660; O[y0:y0 + 110] = O[y0:y0 + 110] * (1 - al * mk) + q * mk
    m = F._vand()[..., None]; return F.ud8(O * (1 - .16 * m) + .16 * m * .75)
if __name__ == '__main__': import f16; f16.koer(billede, N)
