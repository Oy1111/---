"""gemmer studiets billeder småt, så de kan bruges igen uden Blender: sprite/NAVN.webp = [himmel | sol | sol +90 ...], lyset i roden 2,2 og delt med 4
python3 gem_sprites.py [px]"""
import sti, sys, os, glob, numpy as np, cv2
px = int(sys.argv[1]) if len(sys.argv) > 1 else 640; os.makedirs(sti.HER + '/sprite', exist_ok=True)
for f in sorted(glob.glob(sti.ROD + '/st/*.npz')):
    n = os.path.basename(f)[:-4]; z = np.load(f); a = np.clip(z['a'].astype('f4'), 0, 1)[..., None]; L = [z['him']] if z['him'].ndim == 3 else list(z['him']); L += list(z['sol']) if 'sol' in z.files else []; U = []
    for l in L: q = np.dstack([l.astype('f4'), a]); q = cv2.resize(q, (px, px), interpolation=cv2.INTER_AREA); c = np.clip(q[..., :3] / np.maximum(q[..., 3:], 1e-3) / 4, 0, 1) ** (1 / 2.2); U.append(np.dstack([c[..., ::-1], q[..., 3:]]) * 255)
    cv2.imwrite(f'{sti.HER}/sprite/{n}.webp', (np.hstack(U) + .5).clip(0, 255).astype('u1'), [cv2.IMWRITE_WEBP_QUALITY, 88])
