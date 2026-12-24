#!/usr/bin/env python3
"""Træk en palet ud af et albumcover / referencebillede.

Brug:  python3 palette.py BILLEDE.jpg [UD.png] [--k 8]
Skriver JSON til stdout: farver sorteret fra mørk til lys med andel (%), luminans og
foreslåede roller (bg, mid, ink, accent, glow), plus et swatch-ark (UD.png).
Brug rollerne direkte som CSS-variabler / konstanter i scenen.
"""
import sys, json, colorsys
import numpy as np
from PIL import Image, ImageDraw

args = [a for a in sys.argv[1:] if not a.startswith("--")]
k = int(sys.argv[sys.argv.index("--k") + 1]) if "--k" in sys.argv else 8
if "--k" in sys.argv:
    args = [a for a in args if a != str(k)]
im = Image.open(args[0]).convert("RGB")
im.thumbnail((300, 300))
px = np.array(im).reshape(-1, 3).astype(np.float32)
rng = np.random.default_rng(0)
cent = px[rng.choice(len(px), k, replace=False)]
for _ in range(25):
    lab = ((px[:, None] - cent[None]) ** 2).sum(-1).argmin(1)
    for j in range(k):
        if (lab == j).any():
            cent[j] = px[lab == j].mean(0)
share = np.bincount(lab, minlength=k) / len(px)


def info(c, s):
    r, g, b = c / 255
    h, l, sat = colorsys.rgb_to_hls(r, g, b)
    return {"hex": "#%02x%02x%02x" % tuple(int(v) for v in c), "andel": round(float(s) * 100, 1),
            "lum": round(float(.299 * r + .587 * g + .114 * b), 3), "mætning": round(float(sat), 2), "hue": round(float(h) * 360)}


cols = sorted([info(c, s) for c, s in zip(cent, share) if s > .005], key=lambda d: d["lum"])
roles = {}
roles["bg"] = max(cols[: max(2, len(cols) // 2)], key=lambda d: d["andel"])["hex"]
roles["ink"] = cols[-1]["hex"] if cols[-1]["lum"] > .6 else "#f4ede0"
# accent: led efter små, mættede pletter (rød dør, gul lampe) som k-means ellers drukner i gråt
mx, mn = px.max(1), px.min(1)
hsv_s = (mx - mn) / np.maximum(mx, 1)
vivid = px[(hsv_s > .45) & (mx > 60)]
acc = []
if len(vivid) > len(px) * .004:
    kk = min(3, len(vivid))
    cv = vivid[rng.choice(len(vivid), kk, replace=False)]
    for _ in range(15):
        lb = ((vivid[:, None] - cv[None]) ** 2).sum(-1).argmin(1)
        for j in range(kk):
            if (lb == j).any():
                cv[j] = vivid[lb == j].mean(0)
    cnt = np.bincount(lb, minlength=kk)
    acc = [info(cv[j], cnt[j] / len(px)) for j in np.argsort(-cnt)]
if acc:
    roles["accent"] = acc[0]["hex"]
    roles["glow"] = acc[1]["hex"] if len(acc) > 1 else acc[0]["hex"]
else:
    roles["accent"] = roles["glow"] = "#ff4a2e"  # gråt billede: vælg selv en accent
roles["accenter_fundet"] = [a["hex"] for a in acc]
roles["mid"] = cols[len(cols) // 2]["hex"]
print(json.dumps({"farver": cols, "roller": roles}, ensure_ascii=False, indent=1))

if len(args) > 1:
    W = 120
    sh = Image.new("RGB", (W * len(cols), 200), "#000")
    d = ImageDraw.Draw(sh)
    for i, c in enumerate(cols):
        d.rectangle([i * W, 0, (i + 1) * W, 150], fill=c["hex"])
        d.text((i * W + 6, 158), c["hex"], fill="#fff")
        d.text((i * W + 6, 176), f'{c["andel"]}%', fill="#aaa")
    sh.save(args[1])
