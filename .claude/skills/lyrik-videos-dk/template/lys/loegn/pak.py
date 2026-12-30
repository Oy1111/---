"""lyspladerne fra Blender i lille størrelse: python3 pak.py ind ud/ plader/   (npy -> jpg/png)      python3 pak.py ud plader/ ud/   (jpg/png -> npy)
Lyset er gemt med en blød kurve (K) i 8 bit med pladens egen top i navnet. Det er nok, fordi filmen lægger korn på."""
import sys, os, glob, cv2, numpy as np
K = 3.4; vej, fra, til = sys.argv[1:4]; os.makedirs(til, exist_ok=True)
if vej == 'ind':
    for f in sorted(glob.glob(os.path.join(fra, '*.npy'))):
        n = os.path.basename(f)[:-4]; a = np.load(f).astype(np.float32); al = a[..., 3] if a.shape[2] == 4 else None; q = a[..., :3]; top = float(max(1e-3, q.max())); g = np.clip(q / top, 0, 1) ** (1 / K) * (65535 if n.startswith('pen_') else 255)
        if n.startswith('pen_'): cv2.imwrite(os.path.join(til, '%s@%.5g.png' % (n, top)), np.dstack([g[..., ::-1], al * 65535]).astype(np.uint16), [cv2.IMWRITE_PNG_COMPRESSION, 9])
        else: cv2.imwrite(os.path.join(til, '%s@%.5g.jpg' % (n, top)), g[..., ::-1].astype(np.uint8), [1, 95, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
else:
    for f in sorted(glob.glob(os.path.join(fra, '*@*'))):
        b = os.path.basename(f); n, top = b.rsplit('.', 1)[0].split('@'); a = cv2.imread(f, -1).astype(np.float32); m = 65535. if f.endswith('png') else 255.; q = (a[..., 2::-1] / m) ** K * float(top); al = a[..., 3:] / m if a.shape[2] == 4 else np.ones((*q.shape[:2], 1), np.float32); np.save(os.path.join(til, n + '.npy'), np.dstack([q, al]).astype(np.float16))
