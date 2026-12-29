"""et foto som 64 x 100 vinduer: personen klippet fri, saa resten af hotellet er moerkt.   net(foto, fri, x, y, bredde) -> (100, 64) 0-1"""
import cv2, numpy as np
f32 = np.float32
def net(foto, fri, x0, y0, b, gamma=1.0, hvid=97, sort=2, alfa=2.2, fyld=None, skarp=.6, ned=0.):
    I = cv2.imread(foto).astype(f32) / 255; I = I.mean(2) ** 2.2; a = np.clip(cv2.imread(fri, -1)[..., 3].astype(f32) / 255 * alfa, 0, 1) if fri else np.ones_like(I)
    if fyld is not None: m = np.zeros_like(a); cv2.fillPoly(m, [np.int32(fyld)], 1.); a = np.maximum(a, cv2.GaussianBlur(m, (0, 0), 6))
    a = cv2.GaussianBlur(a, (0, 0), 3); k = b / 64; Q = cv2.GaussianBlur(I * a, (0, 0), k * .45); M = f32([[1 / k, 0, -x0 / k], [0, 1 / k, -y0 / k]]); Q = cv2.warpAffine(Q, M, (64, 100), flags=cv2.INTER_LINEAR); A = cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), k * .45), M, (64, 100), flags=cv2.INTER_LINEAR)
    v = Q[A > .6]; lo, hi = np.percentile(v, (sort, hvid)); Q = np.clip((Q - lo * A) / (hi - lo), 0, 1.15) ** gamma; Q = Q + skarp * (Q - cv2.GaussianBlur(Q, (0, 0), 2.2)); return np.clip(Q, 0, 1.25)
