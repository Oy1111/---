#!/usr/bin/env python3
"""Foto af en person -> udklip -> stiliserede karakter-versioner til en lyric-video.

Brug:
  python3 character.py FOTO.jpg UDMAPPE [--looks all|projector,duotone,...]
                       [--tint "#ff3030"] [--dark "#120a08"] [--light "#f3e6cf"]
                       [--model u2net_human_seg|birefnet-portrait|isnet-general-use]

Laver (PNG med alpha, 1:1 i forhold til udklippet):
  cutout.png     rent udklip (rembg)
  projector.png  sort/hvid med hårde skygger og høj kontrast: til "projektor"-stilen (lyskegle + tint i scenen)
  duotone.png    to farver (--dark -> --light), med valgfri --tint i højlyset
  cel.png        tegneserie/flat cel-shading: mean-shift + k-means (12 farver) + blæk-kanter
  poster.png     3-4 flade toner i paletten (plakat/graphic novel, som "Rød dør"-stilen)
  ink.png        kun streg: lyse linjer på transparent (navy line-art / blæk-stil)
  halftone.png   rasterprikker (avis/zine/riso)
  sticker.png    cel-version med tyk hvid kant + skygge (Y2K/collage-stil)
  mask.png       alpha-masken alene (til rim light, skygger, dobbelteksponering)
  contact.jpg    alle looks side om side til hurtig kontrol

Installér første gang:  pip install --break-system-packages rembg onnxruntime opencv-python-headless
"""
import argparse, os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

try:
    import cv2
except ImportError:
    sys.exit("Mangler opencv: pip install --break-system-packages opencv-python-headless")

LOOKS = ["projector", "duotone", "cel", "poster", "ink", "halftone", "sticker"]


def hx(c):
    c = c.lstrip("#")
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def cutout(img, model):
    try:
        from rembg import remove, new_session
    except ImportError:
        sys.exit("Mangler rembg: pip install --break-system-packages rembg onnxruntime")
    out = remove(img, session=new_session(model))
    a = np.array(out)
    ys, xs = np.where(a[:, :, 3] > 10)
    if len(xs) == 0:
        sys.exit("Fandt ingen person i billedet - prøv --model isnet-general-use")
    pad = 12
    x0, x1 = max(xs.min() - pad, 0), min(xs.max() + pad, a.shape[1])
    y0, y1 = max(ys.min() - pad, 0), min(ys.max() + pad, a.shape[0])
    return Image.fromarray(a[y0:y1, x0:x1])


def upscale(im, min_h=1400):
    if im.height >= min_h:
        return im
    k = min_h / im.height
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


def with_alpha(rgb, alpha):
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), alpha]))


def luma(rgb):
    return (rgb[:, :, 0] * .299 + rgb[:, :, 1] * .587 + rgb[:, :, 2] * .114)


def contrast_curve(l, lo, hi, gamma=1.0):
    return np.clip((l - lo) / max(hi - lo, 1), 0, 1) ** gamma


def kmeans_quant(rgb, alpha, k, iters=12, seed=1):
    m = alpha > 40
    px = rgb[m].reshape(-1, 3).astype(np.float32)
    rng = np.random.default_rng(seed)
    sample = px[rng.choice(len(px), min(len(px), 40000), replace=False)]
    cent = sample[rng.choice(len(sample), k, replace=False)]
    for _ in range(iters):
        d = ((sample[:, None, :] - cent[None]) ** 2).sum(-1)
        lab = d.argmin(1)
        for j in range(k):
            if (lab == j).any():
                cent[j] = sample[lab == j].mean(0)
    flat = rgb.reshape(-1, 3).astype(np.float32)
    out = np.empty_like(flat)
    for s in range(0, len(flat), 200000):
        d = ((flat[s:s + 200000, None, :] - cent[None]) ** 2).sum(-1)
        out[s:s + 200000] = cent[d.argmin(1)]
    return out.reshape(rgb.shape), cent


def edges(rgb, thick=2):
    g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    g = cv2.bilateralFilter(g, 9, 40, 40)
    e = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 5)
    e = 255 - e
    if thick > 1:
        e = cv2.dilate(e, np.ones((thick, thick), np.uint8))
    e = cv2.morphologyEx(e, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    return e


def look_projector(rgb, a, o):
    l = luma(rgb)
    lo, hi = np.percentile(l[a > 40], [6, 97])
    v = contrast_curve(l, lo, hi, 1.25)
    v = cv2.GaussianBlur(v, (0, 0), .6)
    g = (v * 255)[:, :, None].repeat(3, 2)
    return with_alpha(g, a)


def look_duotone(rgb, a, o):
    l = luma(rgb)
    lo, hi = np.percentile(l[a > 40], [4, 98])
    v = contrast_curve(l, lo, hi)[:, :, None]
    dark, light = hx(o.dark), hx(o.light)
    out = dark + (light - dark) * v
    if o.tint:
        t = hx(o.tint)
        hl = np.clip((v - .55) / .45, 0, 1)
        out = out * (1 - hl * .35) + t * hl * .35
    return with_alpha(out, a)


def look_cel(rgb, a, o):
    sm = cv2.pyrMeanShiftFiltering(rgb.astype(np.uint8), 12, 28)
    q, _ = kmeans_quant(sm, a, 12)
    e = edges(rgb, 2)
    q[e > 0] = q[e > 0] * .25
    return with_alpha(q, a)


def look_poster(rgb, a, o):
    l = luma(cv2.bilateralFilter(rgb.astype(np.uint8), 9, 60, 60).astype(np.float32))
    lo, hi = np.percentile(l[a > 40], [5, 97])
    v = contrast_curve(l, lo, hi)
    tones = [hx(o.dark), hx(o.dark) * .5 + hx(o.light) * .5, hx(o.light)]
    if o.tint:
        tones.insert(2, hx(o.tint))
    n = len(tones)
    idx = np.clip((v * n).astype(int), 0, n - 1)
    out = np.stack(tones)[idx]
    return with_alpha(out, a)


def look_ink(rgb, a, o):
    """Blæk-streg: konturer + skraveret skygge (lyse linjer på transparent)."""
    g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    g = cv2.bilateralFilter(g, 9, 50, 50)
    hi = np.percentile(g[a > 40], 70)
    e = cv2.Canny(g, hi * .25, hi * .6)
    e = cv2.dilate(e, np.ones((2, 2), np.uint8))
    # skravering i de mørkeste 30 %: diagonale linjer hver 9. px
    h, w = g.shape
    yy, xx = np.mgrid[0:h, 0:w]
    dark = g < np.percentile(g[a > 40], 30)
    hatch = (((xx + yy) % 9) < 2) & dark
    am = cv2.erode(a, np.ones((3, 3), np.uint8))
    outline = cv2.dilate(a, np.ones((5, 5), np.uint8)) - am
    lines = np.maximum(np.maximum(e, hatch * 200) * (am > 0), (outline > 60) * 255).astype(np.uint8)
    col = np.zeros(rgb.shape, np.float32) + hx(o.light)
    return with_alpha(col, lines)


def look_halftone(rgb, a, o):
    l = luma(rgb)
    lo, hi = np.percentile(l[a > 40], [5, 97])
    v = contrast_curve(l, lo, hi)
    h, w = v.shape
    cell = max(6, w // 90)
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            dark = 1 - v[min(y + cell // 2, h - 1), min(x + cell // 2, w - 1)]
            r = cell * .62 * dark ** .8
            if r > .4:
                cx, cy = x + cell / 2, y + cell / 2
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    dots = np.array(im).astype(np.float32) / 255
    paper, ink = hx(o.light), hx(o.dark)
    out = paper + (ink - paper) * dots[:, :, None]
    return with_alpha(out, a)


def look_sticker(rgb, a, o, cel_img=None):
    base = cel_img if cel_img is not None else look_cel(rgb, a, o)
    b = 18
    W, H = base.width + b * 4, base.height + b * 4
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    m = base.split()[3]
    big = Image.new("L", (W, H), 0)
    big.paste(m, (b * 2, b * 2))
    border = big.filter(ImageFilter.MaxFilter(b * 2 + 1))
    shadow = border.filter(ImageFilter.GaussianBlur(10)).point(lambda p: p * .45)
    canvas.paste((0, 0, 0, 255), (8, 12), shadow)
    canvas.paste((255, 255, 255, 255), (0, 0), border)
    canvas.alpha_composite(base, (b * 2, b * 2))
    return canvas


def main():
    p = argparse.ArgumentParser()
    p.add_argument("photo")
    p.add_argument("out")
    p.add_argument("--looks", default="all")
    p.add_argument("--tint", default="")
    p.add_argument("--dark", default="#120d0b")
    p.add_argument("--light", default="#f1e6d2")
    p.add_argument("--model", default="u2net_human_seg")
    p.add_argument("--no-cutout", action="store_true", help="billedet har allerede alpha")
    o = p.parse_args()
    os.makedirs(o.out, exist_ok=True)
    src = Image.open(o.photo).convert("RGBA")
    cut = src if o.no_cutout else cutout(src, o.model)
    cut = upscale(cut)
    cut.save(f"{o.out}/cutout.png")
    arr = np.array(cut)
    rgb, a = arr[:, :, :3].astype(np.float32), arr[:, :, 3]
    Image.fromarray(a).save(f"{o.out}/mask.png")
    looks = LOOKS if o.looks == "all" else o.looks.split(",")
    made, cel_img = [], None
    for name in looks:
        if name == "sticker":
            im = look_sticker(rgb, a, o, cel_img)
        else:
            im = globals()["look_" + name](rgb, a, o)
        if name == "cel":
            cel_img = im
        im.save(f"{o.out}/{name}.png")
        made.append(im)
        print("ok", name)
    th = 640
    tiles = [cut] + made
    sheet = Image.new("RGB", (sum(round(t.width * th / t.height) for t in tiles), th), "#3a3a3a")
    x = 0
    for t in tiles:
        r = t.resize((round(t.width * th / t.height), th))
        sheet.paste(r, (x, 0), r)
        x += r.width
    sheet.save(f"{o.out}/contact.jpg", quality=85)
    print("kontaktark:", f"{o.out}/contact.jpg")


if __name__ == "__main__":
    main()
