"""python3 start.py ud.jpg      et lille papirsted om dagen og om natten: det korteste, der viser hele motoren. Skift ordet og tingen, og du har en ny scene.
Kraever papiret i $LYS_ROD/hent/t (python3 ../hent.py: Paper001, Paper002, Paper003)."""
from verden import *
def sted(t, nat_):
    T = Teg(); T.klip(kasse(-60, -60, W + 120, H + 120), (34, 32, 31) if nat_ else (222, 214, 201), 0, 0)
    for i in range(5): X = -60 + 250 * i; hh = (420, 300, 520, 360, 460)[i]; f = (58, 55, 52) if nat_ else LYS; T.klip(sti((X, 1520), (X, 1500 - hh), (X + 110, 1410 - hh), (X + 220, 1500 - hh), (X + 220, 1520)), f, 50 + 6 * i, 7); [(T.klip(q, (250, 150, 66) if nat_ and (a + b + i) % 3 == 0 else ton(f, .5), 44, 0), nat_ and (a + b + i) % 3 == 0 and T.glo(q, OR, .6)) for a in range(2) for b in range(2) for q in [kasse(X + 44 + 86 * a, 1540 - hh + 120 * b, 46, 66, 2)]]
    T.klip(kasse(-60, 1500, W + 120, 500, 4), MOERK, 74, 9); figur(T, 540, 1640, 92, 'haette', (((-.7, -.4), (-1.0, -1.5)), ((.35, 1.0), (.15, 2.0))), .15, OR, KUL, 150)
    orange_ark(T, t, 800, 900, 120, 30, 40, 20); T.ord('PAPIR', 540, 560, 380, t, .2, CREME if nat_ else (40, 37, 35), 200, 900)
    return vandmaerke(fremkald(lys(T, pulje=.66 if nat_ else .40, styrke=.98 if nat_ else 1.08), t, eks=1.42, gloed=.07, graense=.82, korn=.036, vig=.62, sort=.014))
cv2.imwrite(sys.argv[1], np.hstack([(np.clip(sted(1.2, n), 0, 1)[..., ::-1] * 255).astype(np.uint8)[::2, ::2] for n in (0, 1)]))
