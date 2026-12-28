import OpenEXR, numpy as np
def laes(f):
    with OpenEXR.File(f) as e:
        c=e.channels()
        for k in ('RGB','RGBA'):
            if k in c: return np.asarray(c[k].pixels)[...,:3].astype(np.float32)
        ks=[k for k in c if k.split('.')[-1] in 'RGB']; ks.sort(key=lambda k:'RGB'.index(k.split('.')[-1])); return np.stack([c[k].pixels for k in ks],-1).astype(np.float32)
