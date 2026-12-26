import sys; from plader import *
def ark(D, ud, kol=4, f=440):
    R = []
    sol = Sol(140, 34, styrke=2.4, amb=(.28, .32, .40)); D = list(D.items())
    for i in range(0, len(D), kol):
        r = np.full((f, f * kol, 3), .20, f32) * f32((.7, .8, .9)); AM = np.empty((H_, W, 3), f32); AM[:] = f32((.10, .11, .12)); SO = np.empty((H_, W, 3), f32); SO[:] = f32((.42, .36, .27)); q = []
        for j, (n, T_) in enumerate(D[i:i + kol]):
            A, S = AM.copy(), SO.copy(); b = 400 * min(1, T_.w / T_.h); laeg_ting((A, S), None, sol, T_, 540, 960, b, skaerm=True, z=20); I = (fremkald(A + S, 0, eks=1.1, vig=0, korn=.01) * 255).astype(np.uint8)[960 - f // 2:960 + f // 2, 540 - f // 2:540 + f // 2, ::-1].copy(); cv2.putText(I, n, (8, 22), 0, .6, (80, 255, 255), 1, cv2.LINE_AA); q.append(I)
        while len(q) < kol: q.append(q[0] * 0)
        R.append(np.hstack(q))
    cv2.imwrite(ud, np.vstack(R))
if __name__ == '__main__':
    D = {f'zk{n}': zk(n) for n in (1, 2, 3)}; D.update({f'sky {n}': sky(n) for n in 'abcdghi'}); D['mørk a'] = sky('a', 1.); D['sol'] = solen(); D['smil'] = solen(ansigt=lambda c, m, R: smil(c, m, R)); D['brille'] = solen(ansigt=lambda c, m, R: smil(c, m, R, brille=1)); F_ = flag(4); D['flag0'] = F_[0]; D['flag2'] = F_[2]; D['seddel'] = seddel_(1); D['mønt'] = moent_('20kr'); D['skilt'] = skilt(700, 300, lambda c: skriv(c, 'HEDEFRI', 350, 215, 190, hx_(SO_)), GR); ark(D, sys.argv[1])
