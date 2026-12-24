// Kobberstik-motor: S-lag (tone/vinkel/mønster) -> graverede linjer oven på U-lag (papir + undertryk).
// S-kanaler: R = tone (255 = intet blæk) · G = linjevinkel 0..180° · B = mønster<<6 | lag<<4 | param
// Mønstre: 0 lige linjer · 1 bølgelinjer (guilloche) · 2 ringe om centrum[param] · 3 prikker (stipling)

export type EngLayer = {inv: number[]; period: number; px: number};

const COS = new Float32Array(256), SIN = new Float32Array(256), COS2 = new Float32Array(256), SIN2 = new Float32Array(256);
for (let i = 0; i < 256; i++) {
  const a = (i / 255) * Math.PI;
  COS[i] = Math.cos(a); SIN[i] = Math.sin(a);
  COS2[i] = Math.cos(a + Math.PI / 3); SIN2[i] = Math.sin(a + Math.PI / 3);
}

export const toneCss = (tone: number, angDeg: number, pat = 0, layer = 0, prm = 0) => {
  const r = Math.max(0, Math.min(255, Math.round(tone * 255)));
  const g = Math.round(((((angDeg % 180) + 180) % 180) / 180) * 255);
  const b = ((pat & 3) << 6) | ((layer & 3) << 4) | (prm & 15);
  return `rgb(${r},${g},${b})`;
};

export function engrave(
  sImg: ImageData, uImg: ImageData, out: ImageData,
  layers: EngLayer[], centers: number[][], ink: number[], inkAlpha: number,
) {
  const W = out.width, H = out.height;
  const s = sImg.data, u = uImg.data, o = out.data;
  const ir = ink[0], ig = ink[1], ib = ink[2];
  const L = layers.map((l) => ({a: l.inv[0], b: l.inv[1], c: l.inv[2], d: l.inv[3], e: l.inv[4], f: l.inv[5], P: l.period, aa: Math.max(0.04, l.px / l.period)}));
  while (L.length < 4) L.push(L[0]);
  const C = centers;
  for (let y = 0; y < H; y++) {
    let i = y * W * 4;
    for (let x = 0; x < W; x++, i += 4) {
      const R = s[i];
      if (R >= 250) { o[i] = u[i]; o[i + 1] = u[i + 1]; o[i + 2] = u[i + 2]; o[i + 3] = 255; continue; }
      const dk = 1 - R / 255;
      const G = s[i + 1], B = s[i + 2];
      const pat = B >> 6, li = (B >> 4) & 3, prm = B & 15;
      const l = L[li];
      const wx = l.a * x + l.c * y + l.e, wy = l.b * x + l.d * y + l.f;
      const P = l.P, aa = l.aa;
      const cs = COS[G], sn = SIN[G];
      let ink = 0;
      if (pat === 3) {
        // stipling: prikker i et drejet gitter, radius efter tone
        const uu = (wx * cs + wy * sn) / P, vv = (-wx * sn + wy * cs) / P;
        const fu = uu - Math.floor(uu) - 0.5, fv = vv - Math.floor(vv) - 0.5;
        const r = Math.sqrt(fu * fu + fv * fv);
        const rad = Math.sqrt(dk / 3.14159) * 1.05;
        ink = (rad - r) / aa + 0.5;
      } else {
        let ph: number;
        if (pat === 2) {
          const c = C[prm] || [0, 0];
          const dx = wx - c[0], dy = wy - c[1];
          ph = Math.sqrt(dx * dx + dy * dy) / P;
        } else {
          ph = (-wx * sn + wy * cs) / P;
          if (pat === 1) ph += (0.35 + prm * 0.08) * Math.sin(((wx * cs + wy * sn) / P) * (0.32 - prm * 0.012));
        }
        const f = ph - Math.floor(ph);
        const dist = f > 0.5 ? f - 0.5 : 0.5 - f;
        const w1 = dk < 0.62 ? dk * 0.85 : 0.527 + (dk - 0.62) * 0.75;
        ink = (w1 * 0.5 - dist) / aa + 0.5;
        if (dk > 0.6) {
          const ph2 = (-wx * SIN2[G] + wy * COS2[G]) / (P * 1.1);
          const f2 = ph2 - Math.floor(ph2);
          const d2 = f2 > 0.5 ? f2 - 0.5 : 0.5 - f2;
          const w2 = (dk - 0.6) * 1.3;
          const k2 = (w2 * 0.5 - d2) / aa + 0.5;
          if (k2 > ink) ink = k2;
        }
      }
      if (ink <= 0) { o[i] = u[i]; o[i + 1] = u[i + 1]; o[i + 2] = u[i + 2]; o[i + 3] = 255; continue; }
      if (ink > 1) ink = 1;
      const k = ink * inkAlpha, q = 1 - k;
      o[i] = u[i] * q + ir * k; o[i + 1] = u[i + 1] * q + ig * k; o[i + 2] = u[i + 2] * q + ib * k; o[i + 3] = 255;
    }
  }
}
