"""python3 start.py ud.jpg      et færdigt skilt uden andre filer end motoren: manden graver på A39 i forlygter. Byt figuren i f(), og så har du en ny scene.
LYS_ROD skal pege på en arbejdsmappe. Ligger w/bag_nat.npy der (python3 bag.py nat), bruges den som baggrund, ellers en mørk aften."""
import sys
from tavler import *
from tavler import _T
ud_, t = sys.argv[1], 1.2
p = _T('proeve', advarsel(True), lambda c, t: graver(c, t, bh=80), seed=2)
K = Kam(0, 0, 1.02); ly = Lys((.050, .058, .078), (.34, .24, .10), (-.6, -.25, .75), lygte=(60, 60, 520, 1.1, (1, .96, .86)), glans=.04, bund=(.03, .025, .02)); f = f'{ROD}/w/bag_nat.npy'
if os.path.exists(f): I = np.load(f, mmap_mode='r')[30]; L = lin(cv2.resize(I, (W, H), interpolation=cv2.INTER_CUBIC))
else: y = np.linspace(0, 1, H)[:, None, None]; L = (f32((.012, .016, .03)) * (1 - y) + f32((.05, .035, .02)) * y) * np.ones((H, W, 3), f32)
stolpe(L, ly, K, 540, 700, 2300); tegn(L, p, t, ly, K, 540, 1052, yaw=-5, s=.94); tegn(L, under('HELE DAGEN'), t, ly, K, 540, 1556)
I = np.ascontiguousarray(fremkald(np.ascontiguousarray(L).astype(f32), t, eks=1.12, gloed=.10, graense=.80, korn=.027, vig=.70).astype(f32)); I = skrift(I, stak(218, dict(ord=[('JEG', .1), ('HAR', .2)], st=112, til=9), dict(ord=[('KNOKLET', .4)], st=300, til=9, ind='slag')), t, skygge=.85, papir=.7); I = vandmaerke(I); cv2.imwrite(ud_, (np.clip(I, 0, 1) * 255).astype(np.uint8)[..., ::-1])
