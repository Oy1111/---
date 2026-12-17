// ============ cyanotypi-pass pr. pixel ============
// papir (pC) + belægning/blokering (mC) + tilstand (xF: eksponeret, vasket, vådt) -> farve; træ hvor der ikke er papir;
// ting i farver (objC) ovenpå; skygger (sF) og lys (kF) til sidst; vandglans på våde ark.
// Teksturer slås op i VERDENSkoordinater (de sidder fast på bordet), undtagen tekst-strimler (mC.B >= 100: skærmkoordinater).
const LATENT = .2; // svagt latent billede før eksponering (som på rigtigt cyanotypi-papir)
function cyanPass(cam) {
  const pD = pctx.getImageData(0, 0, RW, RH).data, mD = mctx.getImageData(0, 0, RW, RH).data, oD = objctx.getImageData(0, 0, RW, RH).data;
  xfctx.setTransform(1, 0, 0, 1, 0, 0); xfctx.imageSmoothingEnabled = true; xfctx.clearRect(0, 0, RW, RH); xfctx.drawImage(xC, 0, 0, RW, RH);
  kfctx.setTransform(1, 0, 0, 1, 0, 0); kfctx.imageSmoothingEnabled = true; kfctx.drawImage(kC, 0, 0, RW, RH);
  sfctx.setTransform(1, 0, 0, 1, 0, 0); sfctx.imageSmoothingEnabled = true; sfctx.drawImage(shC, 0, 0, RW, RH);
  const xD = xfctx.getImageData(0, 0, RW, RH).data, kD = kfctx.getImageData(0, 0, RW, RH).data, sD = sfctx.getImageData(0, 0, RW, RH).data;
  const out = oImg.data;
  const iz = 1 / (cam.z * SCALE), co = Math.cos(cam.r || 0), si = Math.sin(cam.r || 0), cx = RW / 2, cy = RH / 2;
  const isc = 1 / SCALE;
  const [cr, cg, cb] = RGB.coat, [er, eg, eb] = RGB.expo, [pr, pg, pb] = RGB.prus, [dr, dg, db] = RGB.deep;
  for (let py = 0; py < RH; py++) {
    const dy = (py - cy) * iz;
    let wx = cam.x + co * (-cx * iz) - si * dy, wy = cam.y + si * (-cx * iz) + co * dy;
    const sx = co * iz, sy = si * iz;
    for (let px = 0; px < RW; px++, wx += sx, wy += sy) {
      const i = (py * RW + px) * 4;
      let r, g, b;
      // træ
      const tx = ((wx % WT) + WT) % WT | 0, ty = ((wy % WT) + WT) % WT | 0, ti = (ty * WT + tx) * 3;
      const wr = WOOD[ti], wg = WOOD[ti + 1], wb = WOOD[ti + 2];
      const a = pD[i + 3] / 255;
      if (a < .004) { r = wr; g = wg; b = wb; }
      else {
        const scr = mD[i + 2] >= 100; // tekst: skærmkoordinater
        const ux = scr ? px * isc : wx, uy = scr ? py * isc : wy;
        const qx = ((ux % PT) + PT) % PT | 0, qy = ((uy % PT) + PT) % PT | 0, qi = qy * PT + qx;
        const gr = PAP[qi], br = BRU[qi];
        let sr = pD[i], sg = pD[i + 1], sb = pD[i + 2]; // getImageData er ikke præmultipliceret
        const coat = mD[i + 1] / 255;
        if (coat > .003) {
          const blk = mD[i] / 255, e = xD[i] / 255, wsh = xD[i + 1] / 255;
          const ee = (LATENT + (1 - LATENT) * e) * (1 - blk);
          // før skyl: grøngul -> gråblå (bronze-agtig) ; efter skyl: papir -> preussisk -> dyb
          const k1 = clamp(ee * 1.15) , tk = .9 + .16 * br;
          const r1 = lerp(cr * tk, er, k1), g1 = lerp(cg * tk, eg, k1), b1 = lerp(cb * tk, eb, k1);
          const d = clamp(Math.pow(ee, 1.25) * (.8 + .28 * br) * (.55 + .45 * coat));
          const d2 = clamp((d - .55) / .45);
          const r2 = d < .55 ? lerp(sr, pr, d / .55) : lerp(pr, dr, d2), g2 = d < .55 ? lerp(sg, pg, d / .55) : lerp(pg, dg, d2), b2 = d < .55 ? lerp(sb, pb, d / .55) : lerp(pb, db, d2);
          const rr_ = lerp(r1, r2, wsh), gg_ = lerp(g1, g2, wsh), bb_ = lerp(b1, b2, wsh);
          const cv_ = clamp(coat * 1.25);
          sr = lerp(sr, rr_, cv_); sg = lerp(sg, gg_, cv_); sb = lerp(sb, bb_, cv_);
        }
        sr *= gr; sg *= gr; sb *= gr;
        r = lerp(wr, sr, a); g = lerp(wg, sg, a); b = lerp(wb, sb, a);
      }
      // ting i farver
      const oa = oD[i + 3] / 255;
      if (oa > 0) { r = lerp(r, oD[i], oa); g = lerp(g, oD[i + 1], oa); b = lerp(b, oD[i + 2], oa); }
      // skygge + lys
      const sh = sD[i] / 255;
      const lr = kD[i] / 128, lg = kD[i + 1] / 128, lb = kD[i + 2] / 128;
      r *= sh * lr; g *= sh * lg; b *= sh * lb;
      // vandglans på våde ark
      const wet = xD[i + 2] / 255;
      if (wet > .01 && a > .5) {
        const hx = ((wx * .12 % ST) + ST) % ST | 0, hy = ((wy * .12 % ST) + ST) % ST | 0;
        const L_ = (lr + lg) * .5, sp = SHEEN[hy * ST + hx] * wet * Math.max(0, L_ - .7) * 90;
        r = r * (1 - .08 * wet) + sp; g = g * (1 - .08 * wet) + sp; b = b * (1 - .05 * wet) + sp * 1.04;
      }
      out[i] = r; out[i + 1] = g; out[i + 2] = b; out[i + 3] = 255;
    }
  }
  octx.putImageData(oImg, 0, 0);
}
// bloom: kun det lyseste (solblus, hvidt papir i solen)
const bl1 = mk(Math.ceil(RW / 8), Math.ceil(RH / 8)), bl1x = bl1.getContext('2d');
const bl2 = mk(Math.ceil(RW / 24), Math.ceil(RH / 24)), bl2x = bl2.getContext('2d');
function bloom(dst, a1 = .32, a2 = .4) {
  for (const [c, x] of [[bl1, bl1x], [bl2, bl2x]]) {
    x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = 'copy'; x.filter = 'brightness(1.0) contrast(3.2) brightness(.55)'; x.drawImage(oC, 0, 0, c.width, c.height); x.filter = 'none';
  }
  dst.save(); dst.setTransform(1, 0, 0, 1, 0, 0); dst.globalCompositeOperation = 'screen'; dst.imageSmoothingEnabled = true;
  dst.globalAlpha = a1; dst.filter = `blur(${4 * SCALE}px)`; dst.drawImage(bl1, 0, 0, RW, RH);
  dst.globalAlpha = a2; dst.filter = `blur(${10 * SCALE}px)`; dst.drawImage(bl2, 0, 0, RW, RH);
  dst.restore();
}
