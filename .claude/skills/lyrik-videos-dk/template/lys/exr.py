"""læser en EXR fra Blender som lineært lys (h, b, 3)"""
import OpenEXR, numpy as np
def laes(f):
    with OpenEXR.File(f) as x:
        C = x.channels(); k = list(C); I = np.asarray(C[k[0]].pixels, np.float32)[..., :3] if len(k) == 1 else np.stack([np.asarray(C[c].pixels, np.float32) for c in 'RGB'], 2)
    return np.maximum(I, 0)
