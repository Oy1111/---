import React from "react";
import { random } from "remotion";
import { Cam, proj, mix, shade, clipZ, NEAR, vpX } from "./proj";
import { pal, Seg, T, tempAt } from "./Light";
import { RW, zCar } from "./Motion";

type Pal = ReturnType<typeof pal>;
export type Item = { z: number; el: React.ReactNode };
type V3 = [number, number, number];

const FAR = 520;

const pth = (c: Cam, pts: V3[]) =>
  pts
    .map((p, i) => {
      const q = proj(c, p[0], p[1], p[2]);
      return `${i ? "L" : "M"}${q.X.toFixed(1)},${q.Y.toFixed(1)}`;
    })
    .join(" ") + "Z";

/** affin matrix der lægger et lokalt (w×h) tekstfelt på en firkant i 3D (o, ox langs bredden, oy langs højden) */
const affine = (c: Cam, o: V3, ox: V3, oy: V3, w: number, h: number) => {
  const a = proj(c, ...o), b = proj(c, ...ox), d = proj(c, ...oy);
  return `matrix(${(b.X - a.X) / w},${(b.Y - a.Y) / w},${(d.X - a.X) / h},${(d.Y - a.Y) / h},${a.X},${a.Y})`;
};

/* ------------------------------------------------------------------ HIMMEL */
export const Sky: React.FC<{ cam: Cam; p: Pal; t: number; seg: Seg }> = ({ cam, p, t, seg }) => {
  const hy = cam.hy;
  const sunX = vpX(cam) + 40;
  const sunY = hy - p.sunY * cam.f;
  const sunR = p.sunR * cam.f;
  const night = p.night;
  return (
    <g>
      <defs>
        <linearGradient id="gSky" gradientUnits="userSpaceOnUse" x1="0" y1={hy - 1500} x2="0" y2={hy + 4}>
          <stop offset="0" stopColor={p.top} />
          <stop offset="0.62" stopColor={p.mid} />
          <stop offset="1" stopColor={p.hor} />
        </linearGradient>
        <radialGradient id="gSun">
          <stop offset="0" stopColor="#fffbe8" />
          <stop offset="0.5" stopColor={p.sunC} />
          <stop offset="1" stopColor={p.sunC} stopOpacity={0.9} />
        </radialGradient>
        <radialGradient id="gSunGlow">
          <stop offset="0" stopColor={p.sunC} stopOpacity={0.75} />
          <stop offset="0.3" stopColor={p.haze} stopOpacity={0.35} />
          <stop offset="1" stopColor={p.haze} stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect x={-50} y={-50} width={1180} height={hy + 60} fill="url(#gSky)" />
      {/* stjerner */}
      {night > 0.3 &&
        Array.from({ length: 70 }).map((_, i) => {
          const x = random(`sx${i}`) * 1080, y = hy - 200 - random(`sy${i}`) * 1500;
          const tw = 0.5 + 0.5 * Math.sin(t * 2 + i);
          return <circle key={i} cx={x} cy={y} r={0.8 + random(`sr${i}`) * 1.6} fill="#fff" opacity={(night - 0.3) * 0.8 * tw} />;
        })}
      {/* måne */}
      {night > 0.5 && (
        <g opacity={night}>
          <circle cx={820} cy={hy - 0.55 * cam.f} r={cam.f * 0.03 + 30} fill="#fff4e0" opacity={0.08} />
          <circle cx={820} cy={hy - 0.55 * cam.f} r={cam.f * 0.012} fill="#fff6e6" />
          <circle cx={820 + cam.f * 0.004} cy={hy - 0.55 * cam.f - cam.f * 0.002} r={cam.f * 0.011} fill={p.top} opacity={0.85} />
        </g>
      )}
      {/* sol */}
      {p.sunY > -0.05 && sunY > -400 && (
        <g>
          <circle cx={sunX} cy={sunY} r={sunR * 9} fill="url(#gSunGlow)" />
          <circle cx={sunX} cy={sunY} r={sunR} fill="url(#gSun)" />
          {seg === "beach" && <ellipse cx={sunX} cy={sunY} rx={sunR * 14} ry={sunR * 0.25} fill={p.sunC} opacity={0.25} />}
        </g>
      )}
      {/* skyer: bløde striber lyst af solen */}
      {[0, 1, 2, 3, 4].map((i) => {
        const y = hy - (0.05 + i * 0.055) * cam.f - i * 40;
        const x = ((i * 397 + t * (6 + i * 3)) % 1700) - 300;
        return <ellipse key={i} cx={x} cy={y} rx={260 + i * 60} ry={14 + i * 4} fill={mix(p.haze, "#ffffff", 0.3 - night * 0.3)} opacity={0.22 - night * 0.12} filter="url(#fBlur8)" />;
      })}
      {/* dis i horisonten */}
      <rect x={-50} y={hy - 140} width={1180} height={150} fill={p.haze} opacity={0.25} filter="url(#fBlur8)" />
    </g>
  );
};

/* ------------------------------------------------------------------ JORD + VEJ */
export const Ground: React.FC<{ cam: Cam; p: Pal; seg: Seg; t: number }> = ({ cam, p, seg, t }) => {
  const rw = RW[seg];
  const zn = cam.z - NEAR * 1.5, zf = cam.z - FAR * 2;
  const road = mix("#4a4850", p.ground, 0.4);
  const walk = mix("#8a8478", p.ground, 0.45);
  const night = p.night;
  const els: React.ReactNode[] = [];
  // grund
  els.push(<rect key="g" x={-50} y={cam.hy - 1} width={1180} height={2000} fill={seg === "beach" || seg === "coast" ? mix("#4f6a3a", p.ground, 0.55) : mix("#5a5650", p.ground, 0.5)} />);
  // hav til venstre (kyst + strand)
  if (seg === "coast" || seg === "beach") {
    const xs = seg === "beach" ? -15 : -7.5;
    const a = proj(cam, xs, 0, zn), b = proj(cam, xs, 0, zf);
    els.push(
      <g key="sea">
        <defs>
          <linearGradient id="gSea" gradientUnits="userSpaceOnUse" x1="0" y1={cam.hy} x2="0" y2={cam.hy + 900}>
            <stop offset="0" stopColor={mix(p.hor, "#ffffff", 0.2)} />
            <stop offset="0.08" stopColor={mix(p.mid, "#1a4a7a", 0.5)} />
            <stop offset="1" stopColor={mix("#0e2a4a", p.top, 0.4)} />
          </linearGradient>
        </defs>
        <path d={`M${a.X},${a.Y} L${b.X},${b.Y} L-60,${cam.hy} L-60,${Math.max(a.Y, 2000)}Z`} fill="url(#gSea)" />
        {/* solens glimmervej på vandet */}
        {Array.from({ length: 26 }).map((_, i) => {
          const d = 6 + i * i * 0.9;
          const y = cam.hy + (cam.f * cam.y) / (d * 8 + 40);
          const w = 30 + 600 / (1 + i * 0.4);
          const ph = Math.sin(t * 3 + i * 1.7);
          return y < (a.Y || 2000) + 400 ? <rect key={i} x={vpX(cam) + 40 - w / 2 + ph * 8} y={y} width={w * (0.5 + 0.5 * Math.abs(ph))} height={2 + 8 / (1 + i * 0.3)} fill={p.sunC} opacity={(0.5 - night * 0.4) * (1 - i / 30)} /> : null;
        })}
        {/* bølgelinjer */}
        {Array.from({ length: 14 }).map((_, i) => {
          const zz = cam.z - 4 - i * i * 1.6 - ((t * 3) % 6);
          const q1 = proj(cam, xs, 0, zz), q2 = proj(cam, xs - 300, 0, zz);
          return <line key={`w${i}`} x1={q1.X} y1={q1.Y} x2={q2.X} y2={q2.Y} stroke="#ffffff" strokeOpacity={0.12} strokeWidth={Math.max(0.5, 3 - i * 0.2)} />;
        })}
      </g>,
    );
    if (seg === "beach") {
      els.push(<path key="sand" d={pth(cam, [[-rw - 3, 0, zn], [-15, 0, zn], [-15, 0, zf], [-rw - 3, 0, zf]])} fill={mix("#e8c890", p.haze, 0.35)} />);
      els.push(<path key="sand2" d={pth(cam, [[-15, 0, zn], [-16, 0, zn], [-16, 0, zf], [-15, 0, zf]])} fill="#ffffff" opacity={0.35} />);
    } else {
      // kystmur
      els.push(<path key="mur" d={pth(cam, [[-rw - 3, 0, zn], [-7.5, 0, zn], [-7.5, 0, zf], [-rw - 3, 0, zf]])} fill={walk} />);
      els.push(<path key="mur2" d={pth(cam, [[-7.5, 0.9, zn], [-7.7, 0.9, zn], [-7.7, 0.9, zf], [-7.5, 0.9, zf]])} fill={mix("#d8d0c0", p.ground, 0.4)} />);
      els.push(<path key="mur3" d={pth(cam, [[-7.5, 0, zn], [-7.5, 0.9, zn], [-7.5, 0.9, zf], [-7.5, 0, zf]])} fill={mix("#b8ae9c", p.ground, 0.4)} />);
    }
  }
  // fortov
  const sw = seg === "cityDay" || seg === "cityNight" ? 7 : 3;
  els.push(<path key="sw1" d={pth(cam, [[-rw - sw, 0.12, zn], [-rw, 0.12, zn], [-rw, 0.12, zf], [-rw - sw, 0.12, zf]])} fill={walk} />);
  els.push(<path key="sw2" d={pth(cam, [[rw, 0.12, zn], [rw + sw, 0.12, zn], [rw + sw, 0.12, zf], [rw, 0.12, zf]])} fill={walk} />);
  els.push(<path key="kb1" d={pth(cam, [[-rw, 0, zn], [-rw, 0.12, zn], [-rw, 0.12, zf], [-rw, 0, zf]])} fill={shade(walk, -0.3)} />);
  els.push(<path key="kb2" d={pth(cam, [[rw, 0, zn], [rw, 0.12, zn], [rw, 0.12, zf], [rw, 0, zf]])} fill={shade(walk, -0.3)} />);
  // vej
  els.push(
    <g key="road">
      <defs>
        <linearGradient id="gRoad" gradientUnits="userSpaceOnUse" x1="0" y1={cam.hy} x2="0" y2={1920}>
          <stop offset="0" stopColor={mix(road, p.hor, 0.5)} />
          <stop offset="0.25" stopColor={road} />
          <stop offset="1" stopColor={shade(road, -0.3)} />
        </linearGradient>
      </defs>
      <path d={pth(cam, [[-rw, 0, zn], [rw, 0, zn], [rw, 0, zf], [-rw, 0, zf]])} fill="url(#gRoad)" />
    </g>,
  );
  // varmeflimmer / spejling på asfalten (dag) – vådt skær om natten
  els.push(<path key="sheen" d={pth(cam, [[-rw, 0, cam.z - 30], [rw, 0, cam.z - 30], [rw, 0, zf], [-rw, 0, zf]])} fill={p.hor} opacity={0.18 + night * 0.1} filter="url(#fBlur8)" />);
  // vejstriber
  const dash = (x: number, key: string, solid = false) => {
    const out: React.ReactNode[] = [];
    if (solid) {
      out.push(<path key={key} d={pth(cam, [[x - 0.07, 0.01, zn], [x + 0.07, 0.01, zn], [x + 0.07, 0.01, zf], [x - 0.07, 0.01, zf]])} fill="#e8e4d8" opacity={0.8} />);
      return out;
    }
    const z0 = Math.floor((cam.z - 1) / 9) * 9;
    for (let i = 0; i < 60; i++) {
      const z = z0 - i * 9;
      const r = clipZ(cam, z - 4, z);
      if (!r) continue;
      out.push(<path key={`${key}${i}`} d={pth(cam, [[x - 0.08, 0.01, r[1]], [x + 0.08, 0.01, r[1]], [x + 0.08, 0.01, r[0]], [x - 0.08, 0.01, r[0]]])} fill="#f0ece0" opacity={0.85} />);
    }
    return out;
  };
  if (seg === "cityDay" || seg === "cityNight") {
    els.push(...dash(-0.15, "c1", true), ...dash(0.15, "c2", true), ...dash(-rw / 2, "d1"), ...dash(rw / 2, "d2"));
    // cykelsti-kant
    els.push(...dash(-rw + 1.9, "b1", true), ...dash(rw - 1.9, "b2", true));
  } else {
    els.push(...dash(0, "c"));
    els.push(...dash(-rw + 0.3, "e1", true), ...dash(rw - 0.3, "e2", true));
  }
  return <g>{els}</g>;
};

/* ------------------------------------------------------------------ GENSTANDE */
const H = (s: string) => random(s);

const facade = (c: Cam, p: Pal, side: number, x: number, z0: number, z1: number, h: number, color: string, seed: string, t: number, opts: { shop?: string; shopC?: string; mansard?: boolean; streetSign?: string; neon?: number }) => {
  const r = clipZ(c, z0, z1);
  if (!r) return null;
  const [a, b] = r;
  const night = p.night;
  const base = mix(color, mix("#1a1830", p.ground, 0.3), night * 0.72);
  const lit = mix(color, p.rim, 0.25);
  const els: React.ReactNode[] = [];
  els.push(
    <path key="f" d={pth(c, [[x, 0, a], [x, h, a], [x, h, b], [x, 0, b]])} fill={base} />,
  );
  // varm sol på øverste del af facaden (dag) – mørkere nede
  els.push(<path key="fs" d={pth(c, [[x, 0, a], [x, h * 0.45, a], [x, h * 0.45, b], [x, 0, b]])} fill="#000" opacity={0.18 + night * 0.1} />);
  if (night < 0.5) els.push(<path key="fl" d={pth(c, [[x, h * 0.7, a], [x, h, a], [x, h, b], [x, h * 0.7, b]])} fill={lit} opacity={0.25 * (1 - night * 2)} />);
  // gesims
  els.push(<path key="g" d={pth(c, [[x, h - 0.6, a], [x - side * 0.5, h - 0.2, a], [x - side * 0.5, h - 0.2, b], [x, h - 0.6, b]])} fill={shade(base, 0.15)} />);
  // mansardtag
  if (opts.mansard) els.push(<path key="m" d={pth(c, [[x - side * 0.5, h, a], [x + side * 2.2, h + 3.2, a], [x + side * 2.2, h + 3.2, b], [x - side * 0.5, h, b]])} fill={mix("#5a6470", "#101420", night * 0.7)} />);
  // vinduer
  const near = proj(c, x, h * 0.5, b);
  const s = near.s;
  const floors = Math.max(2, Math.floor((h - 4) / 3.2));
  const showWin = s > 6;
  if (showWin) {
    for (let fl = 0; fl < floors; fl++) {
      const y0 = 4.2 + fl * 3.2;
      for (let zz = z0 + 1.6; zz < z1 - 1.4; zz += 3.3) {
        if (zz + 1.3 > b || zz < a) continue;
        const key = `${seed}-${fl}-${Math.round(zz)}`;
        const on = H(key) < 0.25 + night * 0.4 && night > 0.3;
        const warm = H(key + "c") < 0.8;
        const fill = on ? (warm ? "#ffc874" : "#c8d8ff") : mix(mix("#2a3448", p.mid, 0.45), "#0a0c18", night * 0.8);
        els.push(<path key={key} d={pth(c, [[x - side * 0.02, y0, zz], [x - side * 0.02, y0 + 1.7, zz], [x - side * 0.02, y0 + 1.7, zz + 1.3], [x - side * 0.02, y0, zz + 1.3]])} fill={fill} />);
        if (!on && night < 0.6) els.push(<path key={key + "r"} d={pth(c, [[x - side * 0.03, y0 + 1.0, zz], [x - side * 0.03, y0 + 1.7, zz], [x - side * 0.03, y0 + 1.7, zz + 0.5], [x - side * 0.03, y0 + 1.2, zz]])} fill="#fff" opacity={0.18} />);
        if (s > 14) els.push(<path key={key + "s"} d={pth(c, [[x - side * 0.03, y0 - 0.15, zz - 0.1], [x - side * 0.25, y0 - 0.1, zz - 0.1], [x - side * 0.25, y0 - 0.1, zz + 1.4], [x - side * 0.03, y0 - 0.15, zz + 1.4]])} fill={shade(base, 0.2)} />);
      }
    }
    // stueetage: butiksruder
    for (let zz = z0 + 1; zz < z1 - 3; zz += 4.2) {
      if (zz + 3 > b || zz < a) continue;
      const key = `${seed}-shop-${Math.round(zz)}`;
      const glow = night > 0.3 ? (H(key) < 0.75 ? "#ffd8a0" : "#ffb0d8") : mix("#1a2030", p.mid, 0.3);
      els.push(<path key={key} d={pth(c, [[x - side * 0.02, 0.5, zz], [x - side * 0.02, 3.1, zz], [x - side * 0.02, 3.1, zz + 3], [x - side * 0.02, 0.5, zz + 3]])} fill={glow} opacity={night > 0.3 ? 0.85 : 1} />);
      if (night > 0.3) els.push(<path key={key + "l"} d={pth(c, [[x - side * 0.1, 0.12, zz - 0.5], [x - side * 4, 0.12, zz - 1], [x - side * 4, 0.12, zz + 4], [x - side * 0.1, 0.12, zz + 3.5]])} fill={glow} opacity={0.16 * night} />);
    }
  }
  // neonskilt (blade-skilt der vender mod kameraet)
  if (opts.shop && s > 3) {
    const zs = Math.min(b - 0.5, z0 + (z1 - z0) * 0.55);
    if (zs > a) {
      const w = 0.8 + opts.shop.length * 0.42;
      const xs = x - side * (0.3 + w / 2);
      const q = proj(c, xs, 4.2, zs);
      const col = opts.shopC ?? "#ff4a8a";
      const fl = opts.neon ?? 1;
      const on = night > 0.3 ? fl : 0.25;
      els.push(
        <g key="neon" transform={`translate(${q.X},${q.Y}) scale(${q.s / 100})`}>
          <rect x={-w * 50} y={-45} width={w * 100} height={90} rx={12} fill="#120a14" stroke={mix(col, "#333", 1 - on)} strokeWidth={4} />
          <text x={0} y={30} fontFamily="Anton" fontSize={78} textAnchor="middle" fill={mix("#3a3038", "#fff", on)} style={{ filter: on > 0.5 ? `drop-shadow(0 0 10px ${col}) drop-shadow(0 0 26px ${col})` : undefined }}>
            {opts.shop}
          </text>
        </g>,
      );
    }
  }
  if (opts.streetSign && s > 4) {
    const zs = z1 - 1.5;
    if (zs < b && zs > a) {
      els.push(
        <g key="ss" transform={affine(c, [x - side * 0.05, 3.9, zs - 5.4], [x - side * 0.05, 3.9, zs], [x - side * 0.05, 3.15, zs - 5.4], 540, 75)}>
          <rect x={0} y={0} width={540} height={75} rx={6} fill="#1a3a8a" stroke="#f4f4f4" strokeWidth={5} />
          <text x={270} y={56} fontFamily="Anton" fontSize={50} textAnchor="middle" fill="#fff" letterSpacing={2}>
            {opts.streetSign}
          </text>
        </g>,
      );
    }
  }
  return <g key={seed}>{els}</g>;
};

/** person som lille figur (1,75 m) med kantlys – fødder i (x,0,z) */
export const Figure: React.FC<{ c: Cam; x: number; z: number; seed: string; t: number; p: Pal; mode: "stand" | "walk" | "dance" | "cheer"; girl?: boolean }> = ({ c, x, z, seed, t, p, mode, girl = false }) => {
  const q = proj(c, x, 0, z);
  if (q.d < 0.5 || q.d > 260) return null;
  const k = q.s / 100; // px pr. cm
  const col = ["#2a2a3a", "#7a2a3a", "#e8e2d2", "#2a4a6a", "#4a3a2a", "#d06a3a", "#1a1a1a"][Math.floor(H(seed) * 7)];
  const skin = ["#a8704c", "#d39a74", "#6a4430", "#e8b894"][Math.floor(H(seed + "s") * 4)];
  const tone = mix(col, "#0a0a14", p.night * 0.55);
  const sk = mix(skin, "#1a1420", p.night * 0.45);
  const ph = t * 4.1 + H(seed + "p") * 6;
  const bob = mode === "dance" || mode === "cheer" ? Math.abs(Math.sin(ph)) * 6 : 0;
  const up = mode === "cheer" ? 1 : mode === "dance" ? 0.5 + 0.5 * Math.sin(ph * 0.5) : 0;
  const sw = mode === "walk" ? Math.sin(ph * 1.6) : 0;
  const arm = (s: number) => {
    const ax = s * 22, ay = -140 + bob;
    const hx = s * (26 + up * 4) + (mode === "dance" ? Math.sin(ph + s) * 10 : 0), hy = -60 - up * 150 + bob + sw * s * 8;
    return <path d={`M${ax},${ay} L${(ax + hx) / 2 + s * 8 * (1 - up)},${(ay + hy) / 2} L${hx},${hy}`} stroke={up > 0.5 ? sk : tone} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" fill="none" />;
  };
  return (
    <g transform={`translate(${q.X},${q.Y}) scale(${k})`}>
      <ellipse cx={0} cy={0} rx={30} ry={6} fill="#000" opacity={0.4} />
      <path d={`M-10,${-84 + bob} L${-12 - sw * 12},0 M10,${-84 + bob} L${12 + sw * 12},0`} stroke={mix(girl ? sk : "#1a1c26", "#05050a", p.night * 0.5)} strokeWidth={girl ? 9 : 14} strokeLinecap="round" />
      {girl && <path d={`M-20,${-70 + bob} L20,${-70 + bob} L15,${-100 + bob} L-15,${-100 + bob}Z`} fill={tone} />}
      <path d={`M-22,${-142 + bob} C-24,${-120 + bob} -18,${-96 + bob} -16,${-84 + bob} L16,${-84 + bob} C18,${-96 + bob} 24,${-120 + bob} 22,${-142 + bob} C10,${-148 + bob} -10,${-148 + bob} -22,${-142 + bob}Z`} fill={tone} />
      {arm(-1)}
      {arm(1)}
      <rect x={-5} y={-156 + bob} width={10} height={14} fill={sk} />
      <ellipse cx={0} cy={-164 + bob} rx={10} ry={12} fill={sk} />
      {girl ? <path d={`M-11,${-168 + bob} C-12,${-182 + bob} 12,${-182 + bob} 11,${-168 + bob} L13,${-140 + bob} L-13,${-140 + bob}Z`} fill={mix("#1a100a", "#000", p.night * 0.4)} /> : <path d={`M-10,${-168 + bob} C-10,${-180 + bob} 10,${-180 + bob} 10,${-168 + bob}Z`} fill="#140c08" />}
      <path d={`M-22,${-142 + bob} C-24,${-120 + bob} -18,${-96 + bob} -16,${-84 + bob}`} stroke={p.rim} strokeOpacity={0.5} strokeWidth={3} fill="none" />
      <ellipse cx={-3} cy={-166 + bob} rx={9} ry={11} fill="none" stroke={p.rim} strokeOpacity={0.45} strokeWidth={2.5} />
    </g>
  );
};

const lampWire = (c: Cam, p: Pal, z: number, xb: number, key: string) => {
  const q = proj(c, 0, 8.6, z);
  if (q.d < 0.6) return null;
  const a = proj(c, -xb, 10.5, z), b = proj(c, xb, 10.5, z);
  const on = p.night;
  return (
    <g key={key}>
      <path d={`M${a.X},${a.Y} Q${q.X},${q.Y + q.s * 0.2} ${b.X},${b.Y}`} stroke="#1a1a20" strokeWidth={Math.max(0.6, q.s * 0.012)} fill="none" />
      <ellipse cx={q.X} cy={q.Y} rx={q.s * 0.35} ry={q.s * 0.13} fill="#2a2a30" />
      <ellipse cx={q.X} cy={q.Y + q.s * 0.08} rx={q.s * 0.25} ry={q.s * 0.06} fill={on > 0.3 ? "#fff2c8" : "#aaa"} />
      {on > 0.3 && (
        <g style={{ mixBlendMode: "screen" }} opacity={on}>
          <circle cx={q.X} cy={q.Y + q.s * 0.1} r={q.s * 1.6} fill="url(#gLampGlow)" />
          {(() => {
            const g = proj(c, 0, 0.02, z);
            return <ellipse cx={g.X} cy={g.Y} rx={g.s * 5} ry={g.s * 1.2} fill="#ffcf80" opacity={0.18} />;
          })()}
        </g>
      )}
    </g>
  );
};

const trafficLight = (c: Cam, x: number, z: number, state: "red" | "green" | "back-red" | "back-green", key: string) => {
  const base = proj(c, x, 0, z), top = proj(c, x, 4.2, z);
  if (base.d < 0.6) return null;
  const k = top.s;
  const front = state === "red" || state === "green";
  const col = state.includes("red") ? "#ff2a2a" : "#2aff7a";
  const lamp = (i: number, on: boolean, cc: string) => <circle cx={top.X} cy={top.Y + k * (0.18 + i * 0.27)} r={k * 0.1} fill={on ? cc : "#1a1a1a"} />;
  return (
    <g key={key}>
      <line x1={base.X} y1={base.Y} x2={top.X} y2={top.Y} stroke="#222" strokeWidth={Math.max(1, k * 0.11)} />
      <rect x={top.X - k * 0.17} y={top.Y} width={k * 0.34} height={k * 0.86} rx={k * 0.05} fill="#141414" />
      {front && (
        <g>
          {lamp(0, state === "red", "#ff3a2a")}
          {lamp(1, false, "#ffa020")}
          {lamp(2, state === "green", "#3aff8a")}
        </g>
      )}
      <g style={{ mixBlendMode: "screen" }}>
        <circle cx={top.X} cy={top.Y + k * (state.includes("red") ? 0.18 : 0.72)} r={k * (front ? 0.9 : 0.55)} fill={col} opacity={front ? 0.35 : 0.22} filter="url(#fBlur8)" />
      </g>
    </g>
  );
};

/** LED-tavle (ur + temperatur) på stang, vender mod kameraet */
const tempSign = (c: Cam, x: number, z: number, txt: string, key: string, hot = 0) => {
  const base = proj(c, x, 0, z), q = proj(c, x, 3.6, z);
  if (base.d < 0.6) return null;
  const k = q.s / 100;
  const col = hot > 0.5 ? "#ff4a2a" : "#ffb020";
  return (
    <g key={key}>
      <line x1={base.X} y1={base.Y} x2={q.X} y2={q.Y} stroke="#2a2a30" strokeWidth={Math.max(1, q.s * 0.09)} />
      <g transform={`translate(${q.X},${q.Y}) scale(${k})`}>
        <rect x={-95} y={-60} width={190} height={84} rx={8} fill="#0c0a0c" stroke="#3a3a40" strokeWidth={5} />
        <text x={0} y={8} fontFamily="SpaceMonoB" fontSize={58} textAnchor="middle" fill={col} style={{ filter: `drop-shadow(0 0 8px ${col})` }}>
          {txt}
        </text>
      </g>
    </g>
  );
};

const villa = (c: Cam, p: Pal, z0: number, seed: string) => {
  const r = clipZ(c, z0, z0 + 14);
  if (!r) return null;
  const x = 13 + H(seed) * 5;
  const [a, b] = r;
  const wall = mix(H(seed + "c") < 0.6 ? "#f2ece0" : "#f0d8a8", "#2a2030", p.night * 0.6);
  const roof = mix("#a8442a", "#1a1018", p.night * 0.6);
  return (
    <g key={seed}>
      <path d={pth(c, [[x, 0, a], [x, 5.5, a], [x, 5.5, b], [x, 0, b]])} fill={wall} />
      <path d={pth(c, [[x - 0.4, 5.5, a], [x + 3, 8.5, a], [x + 3, 8.5, b], [x - 0.4, 5.5, b]])} fill={roof} />
      {[0, 1].map((fl) =>
        [3, 7, 11].map((zz) => (z0 + zz + 1.4 < b && z0 + zz > a ? <path key={`${fl}${zz}`} d={pth(c, [[x - 0.02, 1.2 + fl * 2.4, z0 + zz], [x - 0.02, 2.6 + fl * 2.4, z0 + zz], [x - 0.02, 2.6 + fl * 2.4, z0 + zz + 1.4], [x - 0.02, 1.2 + fl * 2.4, z0 + zz]])} fill={p.night > 0.3 ? "#ffc874" : mix("#3a4a6a", p.mid, 0.4)} /> : null)),
      )}
      {/* hæk */}
      <path d={pth(c, [[RW.coast + 3.2, 0, a], [RW.coast + 3.2, 1.6, a], [RW.coast + 3.2, 1.6, b], [RW.coast + 3.2, 0, b]])} fill={mix("#2a4a22", "#0a1008", p.night * 0.6)} />
      <path d={pth(c, [[RW.coast + 3.2, 1.5, a], [RW.coast + 3.6, 1.65, a], [RW.coast + 3.6, 1.65, b], [RW.coast + 3.2, 1.5, b]])} fill={mix("#4a7a3a", p.rim, 0.25)} />
    </g>
  );
};

const lifeguard = (c: Cam, p: Pal, x: number, z: number, key: string) => {
  const q = proj(c, x, 0, z);
  if (q.d < 1) return null;
  const k = q.s;
  const cab = proj(c, x, 3.2, z);
  const w = k * 1.5, hgt = k * 1.6;
  const dark = p.night * 0.6 + 0.25;
  return (
    <g key={key}>
      {[-1, 1].map((s) => (
        <line key={s} x1={q.X + s * k * 0.7} y1={q.Y} x2={cab.X + s * k * 0.55} y2={cab.Y} stroke={mix("#e8e8e8", "#2a2030", dark)} strokeWidth={Math.max(1, k * 0.09)} />
      ))}
      <line x1={q.X - k * 0.7} y1={q.Y - k * 0.8} x2={q.X + k * 0.7} y2={q.Y - k * 1.8} stroke={mix("#e8e8e8", "#2a2030", dark)} strokeWidth={Math.max(1, k * 0.06)} />
      <rect x={cab.X - w / 2} y={cab.Y - hgt} width={w} height={hgt} fill={mix("#f4f4f4", "#3a2a40", dark)} />
      {[0, 1, 2, 3, 4].map((i) => (i % 2 ? <rect key={i} x={cab.X - w / 2 + (w / 5) * i} y={cab.Y - hgt} width={w / 5} height={hgt} fill={mix("#2a6ab8", "#1a1a40", dark)} /> : null))}
      <rect x={cab.X - w * 0.3} y={cab.Y - hgt * 0.8} width={w * 0.6} height={hgt * 0.35} fill={mix("#1a2a3a", p.sunC, 0.2)} />
      <path d={`M${cab.X - w * 0.65},${cab.Y - hgt} L${cab.X},${cab.Y - hgt * 1.45} L${cab.X + w * 0.65},${cab.Y - hgt}Z`} fill={mix("#2a6ab8", "#1a1a40", dark)} />
      <line x1={cab.X} y1={cab.Y - hgt * 1.45} x2={cab.X} y2={cab.Y - hgt * 2.1} stroke="#ddd" strokeWidth={Math.max(1, k * 0.03)} />
      <path d={`M${cab.X},${cab.Y - hgt * 2.1} l${k * 0.5},${k * 0.12} l${-k * 0.5},${k * 0.12}Z`} fill="#e83a3a" />
      <path d={`M${cab.X - w / 2},${cab.Y - hgt} L${cab.X - w / 2},${cab.Y}`} stroke={p.rim} strokeOpacity={0.6} strokeWidth={Math.max(1, k * 0.05)} />
    </g>
  );
};

const roadSign = (c: Cam, x: number, z: number, txt: string, key: string, arrow = "↑") => {
  const base = proj(c, x, 0, z), q = proj(c, x, 3.1, z);
  if (base.d < 0.8) return null;
  const k = q.s / 100;
  return (
    <g key={key}>
      <line x1={base.X - q.s * 0.6} y1={base.Y} x2={q.X - q.s * 0.6} y2={q.Y} stroke="#8a8a90" strokeWidth={Math.max(1, q.s * 0.06)} />
      <line x1={base.X + q.s * 0.6} y1={base.Y} x2={q.X + q.s * 0.6} y2={q.Y} stroke="#8a8a90" strokeWidth={Math.max(1, q.s * 0.06)} />
      <g transform={`translate(${q.X},${q.Y}) scale(${k})`}>
        <rect x={-150} y={-70} width={300} height={110} rx={10} fill="#1d4fa8" stroke="#fff" strokeWidth={6} />
        <text x={-14} y={8} fontFamily="Anton" fontSize={56} textAnchor="middle" fill="#fff" letterSpacing={2}>
          {txt}
        </text>
        <text x={118} y={10} fontFamily="Anton" fontSize={60} textAnchor="middle" fill="#fff">
          {arrow}
        </text>
      </g>
    </g>
  );
};

/** Bygnings-tårn i det fjerne (rådhus-agtigt, generisk) */
const tower = (c: Cam, p: Pal, x: number, z: number) => {
  const b = proj(c, x, 0, z), tp = proj(c, x, 68, z), sp = proj(c, x, 96, z);
  if (b.d < 5) return null;
  const w = b.s * 9;
  const col = mix("#b8604a", "#1a1424", p.night * 0.7);
  return (
    <g key="tower">
      <rect x={b.X - w / 2} y={tp.Y} width={w} height={b.Y - tp.Y} fill={col} />
      <rect x={b.X - w / 2} y={tp.Y} width={w * 0.3} height={b.Y - tp.Y} fill={p.rim} opacity={0.15 * (1 - p.night)} />
      <path d={`M${b.X - w * 0.55},${tp.Y} L${b.X},${sp.Y} L${b.X + w * 0.55},${tp.Y}Z`} fill={mix("#5a9a7a", "#0a1418", p.night * 0.7)} />
      <circle cx={b.X} cy={tp.Y + w * 0.6} r={w * 0.25} fill={mix("#f0e6c8", "#ffd27a", p.night)} />
      {[0, 1, 2, 3, 4].map((i) => (
        <rect key={i} x={b.X - w * 0.3} y={tp.Y + w * (1.2 + i * 0.9)} width={w * 0.6} height={w * 0.35} fill={p.night > 0.3 ? "#ffc874" : "#2a2a3a"} opacity={0.8} />
      ))}
    </g>
  );
};

/* ------------------------------------------------------------------ SEGMENTER */
export const items = (c: Cam, p: Pal, seg: Seg, t: number, zSegStart: number): Item[] => {
  const out: Item[] = [];
  const zmin = c.z - FAR, zmax = c.z;
  const add = (z: number, el: React.ReactNode) => {
    if (el) out.push({ z, el });
  };
  if (seg === "cityDay" || seg === "cityNight") {
    const night = seg === "cityNight";
    const rw = RW[seg];
    const xb = rw + 7;
    const cols = ["#d8b070", "#c8644a", "#e8d8b8", "#a8b8a0", "#d89868", "#b85a4a", "#e0c890", "#9aa8b8"];
    const shops = night ? ["BAR", "PIZZA", "KIOSK", "CLUB", "24/7", "COCKTAILS", "HOT", "SHAWARMA", "DISCO"] : [];
    const shopC = ["#ff3a8a", "#3ad8ff", "#ffb020", "#b05aff", "#3aff9a"];
    for (const side of [-1, 1]) {
      let z = zSegStart - FAR - 40 + H(`o${side}${seg}`) * 10;
      let n = 0;
      while (z < zmax + 30) {
        const len = 14 + H(`${seg}${side}${n}l`) * 14;
        if (z + len > zmin) {
          const h = 15 + H(`${seg}${side}${n}h`) * 9;
          const col = cols[Math.floor(H(`${seg}${side}${n}c`) * cols.length)];
          const shop = night && H(`${seg}${side}${n}s`) < 0.7 ? shops[Math.floor(H(`${seg}${side}${n}t`) * shops.length)] : undefined;
          const sign = !night && side === -1 && n % 9 === 4 ? "H.C. ANDERSENS BOULEVARD" : undefined;
          add(z + len, facade(c, p, side, side * xb, z, z + len, h, col, `${seg}${side}${n}`, t, { mansard: H(`${seg}${side}${n}m`) < 0.5, shop, shopC: shopC[n % shopC.length], streetSign: sign, neon: 1 }));
        }
        z += len;
        n++;
      }
    }
    // hængelamper over vejen
    for (let z = Math.floor(zmax / 32) * 32; z > zmin; z -= 32) add(z, lampWire(c, p, z, xb, `lw${z}`));
    // fodgængere / dansende på fortovet
    const crowd = night && t > T.natten;
    const nPeople = crowd ? 70 : 16;
    for (let i = 0; i < nPeople; i++) {
      const side = H(`ps${i}`) < 0.5 ? -1 : 1;
      const zz = zSegStart - 60 + H(`pz${i}${seg}`) * (crowd ? 600 : 300) - (crowd ? 0 : 0);
      if (zz > zmax - 0.5 || zz < zmin) continue;
      const x = side * (rw + 1 + H(`px${i}`) * 5);
      const cheer = crowd && t > T.kom && t < T.ved + 0.8;
      add(zz, <Figure key={`p${i}`} c={c} x={x} z={zz} seed={`pp${i}`} t={t} p={p} mode={crowd ? (cheer ? "cheer" : "dance") : H(`pm${i}`) < 0.5 ? "walk" : "stand"} girl={H(`pg${i}`) < 0.5} />);
    }
    // trafiklys i krydsene (natten: grøn bølge på "lad være at stop")
    for (let k = 0; k < 8; k++) {
      const zz = zSegStart - 40 + k * 70;
      if (zz > zmax - 1 || zz < zmin) continue;
      const st = night ? (t > T.stop - 0.25 - k * 0.04 ? "green" : "red") : t < T.green ? "red" : "green";
      add(zz, trafficLight(c, rw + 0.6, zz, st as "red" | "green", `tl${k}`));
      add(zz, trafficLight(c, -rw - 0.6, zz, st as "red" | "green", `tlb${k}`));
    }
    // LED-tavler med temperatur
    for (let k = 0; k < 10; k++) {
      const zz = zSegStart - 20 + k * 45;
      if (zz > zmax - 1 || zz < zmin) continue;
      const tmp = Math.round(tempAt(t));
      add(zz, tempSign(c, rw + 1.2, zz, tmp >= 59 ? "HOT" : `${tmp}°`, `ts${k}`, tmp > 44 ? 1 : 0));
    }
    if (!night) add(zSegStart - 430, tower(c, p, 26, zSegStart - 430));
    if (night) add(zSegStart - 430, tower(c, p, 26, zSegStart - 430));
  }
  if (seg === "coast") {
    for (let z = zSegStart - FAR; z < zmax + 20; z += 22) if (z + 14 > zmin) add(z + 14, villa(c, p, z, `v${Math.round(z)}`));
    for (let z = Math.floor(zmax / 30) * 30; z > zmin; z -= 30) {
      const b = proj(c, RW.coast + 1.2, 0, z), q = proj(c, RW.coast + 1.2, 6, z);
      if (b.d > 0.8) add(z, <g key={`lp${z}`}><line x1={b.X} y1={b.Y} x2={q.X} y2={q.Y} stroke="#3a3a42" strokeWidth={Math.max(1, q.s * 0.08)} /><line x1={q.X} y1={q.Y} x2={q.X - q.s * 1.2} y2={q.Y} stroke="#3a3a42" strokeWidth={Math.max(1, q.s * 0.06)} /></g>);
    }
    for (let k = 0; k < 6; k++) {
      const zz = zSegStart - 30 + k * 40;
      if (zz > zmax - 1 || zz < zmin) continue;
      add(zz, tempSign(c, RW.coast + 1.6, zz, `${Math.round(tempAt(t))}°`, `tsc${k}`));
    }
    // cyklister/gående på fortovet
    for (let i = 0; i < 10; i++) {
      const zz = zSegStart - 80 + H(`cz${i}`) * 200;
      if (zz > zmax - 0.5 || zz < zmin) continue;
      add(zz, <Figure key={`c${i}`} c={c} x={-RW.coast - 1.5} z={zz} seed={`cc${i}`} t={t} p={p} mode="walk" girl={i % 2 === 0} />);
    }
  }
  if (seg === "beach") {
    for (let k = 0; k < 8; k++) {
      const zz = zSegStart - 260 + k * 55;
      if (zz > zmax - 1 || zz < zmin) continue;
      add(zz, lifeguard(c, p, -10.5 - (k % 3) * 1.4, zz, `lg${k}`));
    }
    for (let i = 0; i < 26; i++) {
      const zz = zSegStart - 200 + H(`bz${i}`) * 320;
      if (zz > zmax - 0.5 || zz < zmin) continue;
      add(zz, <Figure key={`b${i}`} c={c} x={-8 - H(`bx${i}`) * 6.5} z={zz} seed={`bb${i}`} t={t} p={p} mode={H(`bm${i}`) < 0.3 ? "walk" : "stand"} girl={i % 2 === 0} />);
    }
    // Bellevue-skilt lige bag bilen når linjen synges
    add(zSegStart - 12, roadSign(c, RW.beach + 1.5, zSegStart - 12, "BELLEVUE", "bs"));
    add(zSegStart + 90, roadSign(c, RW.beach + 1.5, zSegStart + 90, "KØBENHAVN", "ks"));
    // hvid funkis-bygning på skrænten
    const r = clipZ(c, zSegStart - 160, zSegStart - 100);
    if (r) {
      const col = mix("#f4f0e6", "#2a2030", p.night * 0.6);
      add(r[1], <g key="bell"><path d={pth(c, [[24, 0, r[0]], [24, 7, r[0]], [24, 7, r[1]], [24, 0, r[1]]])} fill={col} /><path d={pth(c, [[24, 4.5, r[0]], [23.9, 6, r[0]], [23.9, 6, r[1]], [24, 4.5, r[1]]])} fill={mix("#3a5a8a", p.sunC, 0.3)} opacity={0.8} /></g>);
    }
    for (let z = Math.floor(zmax / 30) * 30; z > zmin; z -= 30) {
      const b = proj(c, RW.beach + 1.2, 0, z), q = proj(c, RW.beach + 1.2, 6, z);
      if (b.d > 0.8) add(z, <g key={`bl${z}`}><line x1={b.X} y1={b.Y} x2={q.X} y2={q.Y} stroke="#3a3a42" strokeWidth={Math.max(1, q.s * 0.08)} /><circle cx={q.X} cy={q.Y} r={q.s * 0.15} fill="#ddd" /></g>);
    }
  }
  return out.sort((a, b) => a.z - b.z);
};

/** fjern by-silhuet ved forsvindingspunktet (skærm-rum) */
export const FarCity: React.FC<{ cam: Cam; p: Pal; seg: Seg }> = ({ cam, p, seg }) => {
  if (seg === "coast" || seg === "beach") {
    // Sverige-kysten i det fjerne
    return <path d={`M-50,${cam.hy} L200,${cam.hy - 6} L420,${cam.hy - 4} L600,${cam.hy - 9} L900,${cam.hy - 3} L1130,${cam.hy - 5} L1130,${cam.hy + 1} L-50,${cam.hy + 1}Z`} fill={mix(p.mid, p.top, 0.3)} opacity={0.5} />;
  }
  const s = cam.f / 1400;
  return (
    <g>
      {Array.from({ length: 30 }).map((_, i) => {
        const w = (14 + random(`fc${i}`) * 26) * s;
        const h = (8 + random(`fh${i}`) * 26) * s;
        const x = vpX(cam) + (i - 15) * 22 * s;
        return <rect key={i} x={x - w / 2} y={cam.hy - h} width={w} height={h + 2} fill={mix(mix(p.mid, "#4a3a4a", 0.4), "#0a0a18", p.night * 0.7)} opacity={0.8} />;
      })}
    </g>
  );
};

export const segStartZ = (seg: Seg) => {
  const t0 = seg === "cityDay" ? 0 : seg === "coast" ? T.coast : seg === "beach" ? T.bellevue : T.whip;
  return zCar(t0);
};
