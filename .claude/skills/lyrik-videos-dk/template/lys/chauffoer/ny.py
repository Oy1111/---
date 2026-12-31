"""DEN NYE CHAUFFØR: et foto-ægte billede af en mand bag rattet i brugerens Mercedes. Gaden udenfor er en rigtig optagelse (Pexels 3554563), og stjernen på rattet er den ægte fra brugerens foto.
klargoer(): laver npl/ny.png (RGBA, ruderne skåret ud), npl/ny_glas.png (genskin i ruden) og vf/lygter/ (gaden ude af fokus). Køres én gang.
Hent først: pl/ch_b.png er plader/ch_b.jpg, og stk/w/3554563.mp4 er https://videos.pexels.com/video-files/3554563/3554563-hd_1920_1080_30fps.mp4
Bevægelsen er fysik på et foto, ikke AI-video: hovedet synker, skuldrene løftes, hænderne retter rattet, og gadelygterne stryger hen over ham."""
import cv2, numpy as np, os, subprocess
S = os.path.dirname(os.path.abspath(__file__)) + '/'; f32 = np.float32; BW, BH = 704, 1232; Q = 2          # pladen gemmes i dobbelt mål
ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(np.clip((x - a) / (b - a), 0, 1))
SIDE = [(344, 573), (350, 570.5), (366, 567), (384, 560.5), (379, 549), (370, 535), (357, 517), (347, 507), (360, 507), (400, 512), (430, 520), (460, 537), (490, 557), (520, 575), (560, 600), (590, 625), (620, 650), (640, 668), (650, 684), (625, 688), (606, 693), (598, 685), (580, 676), (560, 671), (530, 670), (500, 676), (480, 684), (465, 694), (450, 704), (443, 702), (437, 684), (430, 671), (420, 665.5), (400, 665), (372, 668), (358, 674), (350, 690), (345, 704), (324, 702), (327, 690), (330, 670), (336.5, 655), (337.5, 645), (334.5, 630), (331.5, 612), (329, 600), (329, 590), (340, 581), (346, 578)]
FOR = [(521, 490), (535, 482), (580, 467), (640, 452), (675, 445), (704, 436), (712, 436), (712, 656), (690, 636), (660, 610), (620, 573), (580, 535), (550, 513), (530, 500)]
def pol(P, bl): m = np.zeros((BH * Q, BW * Q), np.uint8); cv2.fillPoly(m, [np.round(f32(P) * Q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), bl).astype(f32) / 255
def klargoer():
    I = cv2.imread(S + 'pl/ch_b.png'); D_ = cv2.fastNlMeansDenoisingColored(I, None, 3, 5, 5, 15); m = ss(40, 110, cv2.GaussianBlur(I, (0, 0), 3).max(2).astype(f32))[..., None]; I = np.uint8(D_ * (1 - m) + (I * .7 + D_ * .3) * m);          # kun mørket får støjen væk, huden beholder porer og skægstubbe
    I = cv2.resize(I, (BW * Q, BH * Q), interpolation=cv2.INTER_LANCZOS4)[..., ::-1].astype(f32) / 255
    I += .22 * (I - cv2.GaussianBlur(I, (0, 0), 2.2))          # skarpheden tilbage efter støjfjernelsen
    yy, xx = np.mgrid[0:BH * Q, 0:BW * Q].astype(f32) / Q; lum = lambda I: (I @ f32([.3, .59, .11]))[..., None]
    # det opdigtede mærke ud, den ægte stjerne ind (fra brugerens foto), i rattets egen vinkel
    e = np.exp(-(np.hypot((xx - 506.5) / 25, (yy - 808) / 24)) ** 8)[..., None]; I = I * (1 - e) + (cv2.GaussianBlur(I, (0, 0), 26) * .55 + .012) * e
    F = cv2.imread(S + 'pl2/amg.png')[..., ::-1].astype(f32) / 255; b = F[485 * 2:553 * 2, 248 * 2:316 * 2]; h, w = b.shape[:2]; r = 25.5; c, s_ = np.cos(np.radians(-5)), np.sin(np.radians(-5)); d = lambda x, y: ((506.5 + (x * .86 * c - y * s_) * r) * Q, (808 + (x * .86 * s_ + y * c - .10 * x) * r) * Q)
    T = cv2.getPerspectiveTransform(f32([[0, 0], [w, 0], [w, h], [0, h]]), f32([d(-1.12, -1.12), d(1.12, -1.12), d(1.12, 1.12), d(-1.12, 1.12)])); B = cv2.warpPerspective(b, T, (BW * Q, BH * Q), flags=cv2.INTER_AREA); m = np.zeros((h, w), f32); cv2.circle(m, (w // 2, h // 2), int(w * .455), 1., -1, cv2.LINE_AA); m = cv2.warpPerspective(m, T, (BW * Q, BH * Q)); st = (ss(.38, .72, lum(B)[..., 0]) * m)[..., None]
    st = cv2.GaussianBlur(st, (0, 0), .8)[..., None]; I = I * (1 - st) + (B * .62 + np.array([.03, .015, .02], f32)) * st
    a = np.maximum(pol(SIDE, 1.5), pol(FOR, 2.0)); l = lum(I)
    # genskinnet på glasset bliver, men haven bag det gør ikke
    gl = cv2.GaussianBlur(I, (0, 0), 30) * np.array([1., .80, .62], f32) * .34; gl = gl * a[..., None]; ren = I * (1 - a[..., None])
    u = lambda x: (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8); cv2.imwrite(S + 'npl/ny.png', u(np.dstack([ren[..., ::-1], 1 - a]))); cv2.imwrite(S + 'npl/ny_glas.jpg', u(gl[..., ::-1]), [1, 95])
    # gaden: 60 % hurtigere, spejlvendt (så vejen løber til højre), ude af fokus med runde lyspletter
    os.makedirs(S + 'vf/lygter', exist_ok=True); w_, h_ = 1200, 500
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '12.0', '-t', '3.4', '-i', S + 'stk/w/3554563.mp4', '-vf', f'setpts=PTS/1.6,fps=30,crop={w_}:{h_}:720:92,hflip,scale=720:300', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; V = np.frombuffer(raw, np.uint8).reshape(-1, 300, 720, 3); R_ = 7; k = np.zeros((2 * R_ + 1,) * 2, f32); cv2.circle(k, (R_, R_), R_, 1., -1, cv2.LINE_AA); k /= k.sum(); xk = np.linspace(0, 1, 720, dtype=f32)[None, :, None]
    for i, f in enumerate(V):
        l = np.clip((f.astype(f32) / 255) @ f32([.3, .59, .11]) - .13, 0, 1)[..., None] / .8; li = l ** 2.4 * 2.6 + .012 * l; li = cv2.filter2D(li, -1, k)[..., None]; g = np.clip(li, 0, 1.2) ** (1 / 2.2); hl = ss(.45, 1.0, g)
        far = np.array([1.0, .66, .34], f32) * (1 - xk) + np.array([1.0, .58, .62], f32) * xk; O = g * (far * (1 - hl) + np.array([1., .90, .74], f32) * hl); cv2.imwrite(S + f'vf/lygter/{i + 1:04d}.jpg', u(O[..., ::-1]), [1, 95])
    print('ok', len(V))
if __name__ == '__main__': klargoer()
