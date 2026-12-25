"""fælgen fra brugerens Mercedes rettet op, så den står lige: et stykke med to eger gentaget hele vejen rundt -> hjul.png (900 px)"""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)) + '/..']
from verden import *
m = cv2.imread(TING + 'maerker/foto/mercedes.webp', -1)[480:1080, 1240:1600, :3].astype(f32)
P = np.array([(380, 153), (569, 545), (322, 1058), (142, 850)], float) / 2      # fælgkanten: top, højre, bund, venstre
def el(p):   # affin: enhedscirkel -> ellipse gennem fælgkanten, fundet ud fra punkter på kanten
    q = np.array([(380, 153), (490, 245), (545, 380), (569, 545), (545, 760), (480, 915), (400, 1020), (322, 1058), (240, 1010), (180, 920), (142, 850), (236, 325), (290, 185)], f32) / 2; return cv2.fitEllipse(q)
(cx, cy), (a, b), v = el(P); print(cx, cy, a, b, v); r = math.radians(v); M = np.array([[math.cos(r) * a / 2, -math.sin(r) * b / 2], [math.sin(r) * a / 2, math.cos(r) * b / 2]]); N = 900; y, x = np.mgrid[0:N, 0:N]; u, w = (x - 450) / 440., (y - 450) / 440.; Ri = np.array([[math.cos(-r), -math.sin(-r)], [math.sin(-r), math.cos(-r)]]); u, w = u * math.cos(r) + w * math.sin(r), -u * math.sin(r) + w * math.cos(r)
R = np.hypot(u, w); hx, hy = 322 / 2 - cx, 605 / 2 - cy; k = np.clip(1 - R, 0, 1) ** 1.2                     # navet står længere ude: ret det ind mod midten
X = M[0, 0] * u + M[0, 1] * w + cx + hx * k; Y = M[1, 0] * u + M[1, 1] * w + cy + hy * k; I = cv2.remap(m, X.astype(f32), Y.astype(f32), cv2.INTER_CUBIC)
G = 2 * math.pi / 7; a0 = math.radians(75 / 4.); th = np.arctan2(y - 450, x - 450); rr_ = np.hypot(x - 450, y - 450); u = (th - a0) % G
def hent(v): return cv2.remap(I, (450 + rr_ * np.cos(v)).astype(f32), (450 + rr_ * np.sin(v)).astype(f32), cv2.INTER_CUBIC)
k = np.clip((u - G + .10) / .10, 0, 1)[..., None]; J = hent(a0 + u) * (1 - k) + hent(a0 + u - G) * k; q = np.clip((rr_ - 172) / 22, 0, 1)[..., None]; J = I * (1 - q) + J * q
R_ = rr_ / 440.; J = np.where((R_ > .985)[..., None], 14., J); a = np.clip((449 - rr_) / 1.5, 0, 1); cv2.imwrite(ROD + '/hjul.png', np.dstack([np.clip(J, 0, 255), a * 255]).astype(np.uint8))
