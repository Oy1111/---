import React from "react";
import { Cam, proj, mix, shade } from "./proj";
import { Him, Her } from "./People";

/**
 * Lav-polygon 3D-bil (rød 70'er-coupé) set fra kameraet foran. Lokale koordinater i meter:
 * x sideværts (+ = skærm-højre/førersiden), y op, z fremad (mod kameraet). Front ved z = +2.3.
 */
export type CarState = {
  x: number;
  z: number;
  bounce: number; // m
  roll: number; // rad (side til side)
  pitch: number; // rad (+ = næsen op)
  wheelRot: number;
  windowDown: number; // 0..1 passagerruden (hendes side, x < 0)
  fog: number; // 0..1 duggede ruder
  heart: number; // 0..1 hjerte tegnet i duggen
  heads: number; // 0..1 forlygter
  recline: number; // 0..1 sæderne tilbage
};
export type Light = {
  sky: string; // farve der spejles i lak og glas
  rim: string; // varm kantlys bagfra (solen/gadelys)
  amb: string; // dæmpning (multiply) på interiøret
  ambK: number;
  night: number;
  paint: string;
};
export type Cast = {
  him: { smile: number; talk: number; shades: number; look: number; tilt: number; shout: number; leanOut: number };
  her: { seat: number; smile: number; talk: number; wind: number; glitter: number; sweat: number; lean: number; look: number; tilt: number; armsUp: number; sway: number; roof: number };
};

type V3 = [number, number, number];

export const Car: React.FC<{ cam: Cam; t: number; s: CarState; L: Light; cast: Cast; volume: number; dice: number; temp: number; steam: number; herOut?: React.ReactNode }> = ({ cam, t, s, L, cast, volume, dice, temp, steam, herOut }) => {
  const cr = Math.cos(s.roll), sr = Math.sin(s.roll), cp = Math.cos(s.pitch), sp = Math.sin(s.pitch);
  const W = (x: number, y: number, z: number): V3 => {
    const yy = y - 0.55;
    // pitch om bilens midte (z), derefter roll om længdeaksen
    const y1 = yy * cp + z * sp;
    const z1 = z * cp - yy * sp;
    const x2 = x * cr - y1 * sr;
    const y2 = x * sr + y1 * cr;
    return [s.x + x2, y2 + 0.55 + s.bounce, s.z + z1];
  };
  const P = (x: number, y: number, z: number) => {
    const w = W(x, y, z);
    return proj(cam, w[0], w[1], w[2]);
  };
  const path = (pts: V3[]) =>
    pts
      .map((p, i) => {
        const q = P(p[0], p[1], p[2]);
        return `${i ? "L" : "M"}${q.X.toFixed(1)},${q.Y.toFixed(1)}`;
      })
      .join(" ") + "Z";
  const relX = cam.x - s.x;
  const showL = relX < -0.95; // venstre side (x<0) synlig
  const showR = relX > 0.95;

  const paint = L.paint;
  const paintD = shade(paint, -0.55);
  const paintL = shade(paint, 0.25);
  const chrome = mix("#d8dde6", L.sky, 0.35);
  const id = "car";

  // --- geometri ---
  const sideProfile = (k: number): V3[] => [
    [k * 0.92, 0.3, 2.22],
    [k * 0.93, 0.8, 2.26],
    [k * 0.92, 0.93, 0.92],
    [k * 0.92, 0.94, -1.6],
    [k * 0.9, 0.9, -2.2],
    [k * 0.9, 0.3, -2.24],
  ];
  const hood: V3[] = [
    [-0.93, 0.8, 2.27],
    [0.93, 0.8, 2.27],
    [0.88, 0.95, 0.95],
    [-0.88, 0.95, 0.95],
  ];
  const ws: V3[] = [
    [-0.84, 0.96, 0.93],
    [0.84, 0.96, 0.93],
    [0.72, 1.38, 0.2],
    [-0.72, 1.38, 0.2],
  ];
  const roof: V3[] = [
    [-0.73, 1.38, 0.22],
    [0.73, 1.38, 0.22],
    [0.73, 1.4, -1.15],
    [-0.73, 1.4, -1.15],
  ];
  const sideWin = (k: number, down = 0): V3[] => {
    const top = 1.38 - down * 0.42;
    const xt = 0.72 + down * 0.17;
    return [
      [k * 0.9, 0.95, 0.88],
      [k * xt, top, 0.2 + down * 0.3],
      [k * xt, top, -0.42],
      [k * 0.9, 0.95, -0.42],
    ];
  };
  const sideWinFull = (k: number): V3[] => [
    [k * 0.9, 0.95, 0.9],
    [k * 0.72, 1.38, 0.2],
    [k * 0.72, 1.39, -1.1],
    [k * 0.9, 0.95, -1.6],
  ];
  const front: V3[] = [
    [-0.93, 0.3, 2.24],
    [0.93, 0.3, 2.24],
    [0.93, 0.8, 2.28],
    [-0.93, 0.8, 2.28],
  ];

  // --- projicerede nøglepunkter ---
  const wsT = P(0, 1.38, 0.2), wsB = P(0, 0.96, 0.93);
  const hoodF = P(0, 0.8, 2.27);

  // --- bust-placering ---
  const rec = s.recline;
  const bust = (x: number, y: number, z: number) => {
    const p = P(x, y - rec * 0.07, z - rec * 0.12);
    return { X: p.X, Y: p.Y, k: p.s / 100, d: p.d };
  };
  const himP = bust(0.39, 1.2 + cast.him.leanOut * 0.02, -0.12 + cast.him.leanOut * 0.05);
  const herP = bust(-0.39, 1.16, -0.12);
  const roofP = bust(-0.05, 1.98, -0.38);
  const wheelC = P(0.39, 1.0, 0.48);

  // lys der glider over lakken/glasset (gadelys om natten, sol om dagen)
  const sweep = ((t * 0.9) % 1.6) - 0.3;

  const wheel = (k: number, zc: number) => {
    // dæk set forfra/skråt: polygon af cirklen i planet x = k*0.9
    const pts: V3[] = [];
    for (let i = 0; i < 18; i++) {
      const a = (i / 18) * Math.PI * 2;
      pts.push([k * 0.9, 0.33 + Math.sin(a) * 0.33, zc + Math.cos(a) * 0.33]);
    }
    const inner: V3[] = pts.map((p) => [k * 0.94, 0.33 + (p[1] - 0.33) * 0.62, zc + (p[2] - zc) * 0.62]);
    const spokes = [0, 1, 2, 3, 4].map((i) => {
      const a = s.wheelRot + (i / 5) * Math.PI * 2;
      const a1 = P(k * 0.945, 0.33, zc), a2 = P(k * 0.945, 0.33 + Math.sin(a) * 0.19, zc + Math.cos(a) * 0.19);
      return <line key={i} x1={a1.X} y1={a1.Y} x2={a2.X} y2={a2.Y} stroke={chrome} strokeWidth={Math.max(1, a1.s * 0.035)} opacity={0.8} />;
    });
    return (
      <g key={`w${k}${zc}`}>
        <path d={path(pts)} fill="#0c0c0e" />
        <path d={path(inner)} fill={mix("#9aa0aa", L.sky, 0.3)} />
        {spokes}
      </g>
    );
  };
  // dæk set forfra (front-flade af dækket)
  const tireFront = (k: number) => {
    const p: V3[] = [
      [k * 0.66, 0.0, 1.78],
      [k * 0.92, 0.0, 1.78],
      [k * 0.92, 0.42, 1.72],
      [k * 0.66, 0.42, 1.72],
    ];
    return <path key={`tf${k}`} d={path(p)} fill="#0a0a0c" />;
  };

  const lamp = (x: number, y: number, r: number, key: string) => {
    const c = P(x, y, 2.3);
    const R = r * c.s;
    const on = s.heads;
    return (
      <g key={key}>
        <circle cx={c.X} cy={c.Y} r={R * 1.18} fill={chrome} />
        <circle cx={c.X} cy={c.Y} r={R} fill={on > 0.01 ? mix("#c8d2dc", "#fffbe8", on) : "#c8d2dc"} />
        <circle cx={c.X - R * 0.3} cy={c.Y - R * 0.3} r={R * 0.35} fill="#fff" opacity={0.85} />
        <path d={`M${c.X - R * 0.8},${c.Y} L${c.X + R * 0.8},${c.Y} M${c.X},${c.Y - R * 0.8} L${c.X},${c.Y + R * 0.8}`} stroke="#9aa4b0" strokeWidth={R * 0.06} opacity={0.6} />
        {on > 0.01 && (
          <g style={{ mixBlendMode: "screen" }}>
            <circle cx={c.X} cy={c.Y} r={R * 4.2} fill="url(#gLampGlow)" opacity={on} />
            <ellipse cx={c.X} cy={c.Y} rx={R * 16} ry={R * 0.5} fill="url(#gFlare)" opacity={on * 0.7} />
          </g>
        )}
      </g>
    );
  };

  // klip til interiøret: forrude + synlige sideruder + soltag
  const sunroof: V3[] = [
    [-0.42, 1.39, -0.05],
    [0.42, 1.39, -0.05],
    [0.42, 1.4, -0.68],
    [-0.42, 1.4, -0.68],
  ];

  const herK = herP.k, himK = himP.k;
  const roofOn = cast.her.roof;
  // hendes sæde-position fades ud når hun står op i soltaget
  const herInSeat = roofOn < 0.5 && cast.her.seat > 0.5;

  // linjen langs soltagets forkant, forlænget ud til skærmkanterne (klip til hende i soltaget)
  const rf1 = P(-0.42, 1.39, -0.05), rf2 = P(0.42, 1.39, -0.05);
  const slope = (rf2.Y - rf1.Y) / (rf2.X - rf1.X || 1);
  const yAt = (x: number) => rf1.Y + (x - rf1.X) * slope;

  return (
    <g>
      <defs>
        <linearGradient id={`${id}-hood`} x1="0" y1="1" x2="0" y2="0">
          <stop offset="0" stopColor={paintD} />
          <stop offset="0.45" stopColor={paint} />
          <stop offset="0.8" stopColor={mix(paintL, L.sky, 0.45)} />
          <stop offset="1" stopColor={mix(paint, L.sky, 0.7)} />
        </linearGradient>
        <linearGradient id={`${id}-front`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={paintL} />
          <stop offset="0.3" stopColor={paint} />
          <stop offset="1" stopColor={paintD} />
        </linearGradient>
        <linearGradient id={`${id}-side`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={mix(paintL, L.sky, 0.3)} />
          <stop offset="0.35" stopColor={paint} />
          <stop offset="1" stopColor={shade(paint, -0.7)} />
        </linearGradient>
        <linearGradient id={`${id}-glass`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={L.sky} stopOpacity={0.55} />
          <stop offset="0.5" stopColor={L.sky} stopOpacity={0.12} />
          <stop offset="1" stopColor="#000" stopOpacity={0.05} />
        </linearGradient>
        <linearGradient id={`${id}-roof`} x1="0" y1="1" x2="0" y2="0">
          <stop offset="0" stopColor={paint} />
          <stop offset="1" stopColor={mix(paintL, L.rim, 0.5)} />
        </linearGradient>
        <clipPath id={`${id}-int`}>
          <path d={path(ws)} />
          {showL && <path d={path(sideWinFull(-1))} />}
          {showR && <path d={path(sideWinFull(1))} />}
          <path d={path(sunroof)} />
        </clipPath>
        <clipPath id={`${id}-ws`}>
          <path d={path(ws)} />
        </clipPath>
        <clipPath id={`${id}-above`}>
          <path d={`M-3000,${yAt(-3000)} L4000,${yAt(4000)} L4000,-3000 L-3000,-3000Z`} />
        </clipPath>
        <mask id={`${id}-fogmask`}>
          <rect x={-2000} y={-2000} width={6000} height={6000} fill="#fff" />
          {s.heart > 0 && (
            <path
              d={`M${(wsT.X + wsB.X) / 2 - 0},${wsB.Y - (wsB.Y - wsT.Y) * 0.32} c0,0 ${-(wsB.Y - wsT.Y) * 0.45},${-(wsB.Y - wsT.Y) * 0.25} ${-(wsB.Y - wsT.Y) * 0.22},${-(wsB.Y - wsT.Y) * 0.5} c${(wsB.Y - wsT.Y) * 0.12},${-(wsB.Y - wsT.Y) * 0.1} ${(wsB.Y - wsT.Y) * 0.22},0 ${(wsB.Y - wsT.Y) * 0.22},${(wsB.Y - wsT.Y) * 0.12} c0,${-(wsB.Y - wsT.Y) * 0.12} ${(wsB.Y - wsT.Y) * 0.1},${-(wsB.Y - wsT.Y) * 0.22} ${(wsB.Y - wsT.Y) * 0.22},${-(wsB.Y - wsT.Y) * 0.12} c${(wsB.Y - wsT.Y) * 0.23},${(wsB.Y - wsT.Y) * 0.25} ${-(wsB.Y - wsT.Y) * 0.22},${(wsB.Y - wsT.Y) * 0.5} ${-(wsB.Y - wsT.Y) * 0.22},${(wsB.Y - wsT.Y) * 0.5}`}
              stroke="#000"
              strokeWidth={(wsB.Y - wsT.Y) * 0.07}
              fill="none"
              strokeLinecap="round"
              pathLength={1}
              strokeDasharray={`${s.heart} 1`}
            />
          )}
        </mask>
      </defs>

      {/* slagskygge på vejen */}
      <path d={path([[-1.25, 0.005, 2.6], [1.25, 0.005, 2.6], [1.15, 0.005, -2.5], [-1.15, 0.005, -2.5]])} fill="#000" opacity={0.55} filter="url(#fBlur8)" />
      <path d={path([[-1.0, 0.005, 2.3], [1.0, 0.005, 2.3], [0.95, 0.005, -2.2], [-0.95, 0.005, -2.2]])} fill="#000" opacity={0.6} />

      {herOut}
      {/* sider */}
      {showL && (
        <g>
          <path d={path(sideProfile(-1))} fill={`url(#${id}-side)`} />
          {wheel(-1, -1.45)}
          {wheel(-1, 1.45)}
          <path d={path([[-0.93, 0.62, 2.2], [-0.93, 0.6, -2.2]])} stroke={L.rim} strokeOpacity={0.5} strokeWidth={2} fill="none" />
        </g>
      )}
      {showR && (
        <g>
          <path d={path(sideProfile(1))} fill={`url(#${id}-side)`} />
          {wheel(1, -1.45)}
          {wheel(1, 1.45)}
          <path d={path([[0.93, 0.62, 2.2], [0.93, 0.6, -2.2]])} stroke={L.rim} strokeOpacity={0.5} strokeWidth={2} fill="none" />
        </g>
      )}
      {tireFront(-1)}
      {tireFront(1)}

      {/* ---------- INTERIØR (klippet til ruderne) ---------- */}
      <g clipPath={`url(#${id}-int)`}>
        <rect x={-500} y={-500} width={2100} height={3000} fill={mix("#1a1418", L.amb, 0.3)} />
        {/* bagrude: himlen bag bilen */}
        <path d={path([[-0.7, 0.95, -1.75], [0.7, 0.95, -1.75], [0.62, 1.34, -1.2], [-0.62, 1.34, -1.2]])} fill={L.sky} opacity={0.5} />
        {/* nakkestøtter + sæder */}
        {[-1, 1].map((k) => {
          const hr = P(k * 0.39, 1.16 - rec * 0.08, -0.42 - rec * 0.2);
          return (
            <g key={k}>
              <path d={path([[k * 0.39 - 0.25, 0.85, -0.38 - rec * 0.15], [k * 0.39 + 0.25, 0.85, -0.38 - rec * 0.15], [k * 0.39 + 0.22, 1.08 - rec * 0.06, -0.44 - rec * 0.2], [k * 0.39 - 0.22, 1.08 - rec * 0.06, -0.44 - rec * 0.2]])} fill="#3a2a22" />
              <ellipse cx={hr.X} cy={hr.Y} rx={hr.s * 0.13} ry={hr.s * 0.1} fill="#4a362c" />
            </g>
          );
        })}
        {/* hende i sædet */}
        {herInSeat && (
          <g transform={`translate(${herP.X},${herP.Y}) scale(${herK})`} opacity={1 - roofOn * 2}>
            <Her id="her" t={t} smile={cast.her.smile} talk={cast.her.talk} wind={cast.her.wind} glitter={cast.her.glitter} sweat={cast.her.sweat} lean={cast.her.lean} look={cast.her.look} tilt={cast.her.tilt} rim={L.rim} />
          </g>
        )}
        {/* ham ved rattet */}
        <g transform={`translate(${himP.X},${himP.Y}) scale(${himK})`}>
          <Him id="him" t={t} smile={cast.him.smile} talk={cast.him.talk} shades={cast.him.shades} look={cast.him.look} tilt={cast.him.tilt} shout={cast.him.shout} rim={L.rim} />
        </g>
        {/* rat */}
        <ellipse cx={wheelC.X} cy={wheelC.Y} rx={wheelC.s * 0.19} ry={wheelC.s * 0.13} fill="none" stroke="#151215" strokeWidth={wheelC.s * 0.03} />
        <ellipse cx={wheelC.X} cy={wheelC.Y - wheelC.s * 0.005} rx={wheelC.s * 0.19} ry={wheelC.s * 0.13} fill="none" stroke={L.rim} strokeOpacity={0.25} strokeWidth={wheelC.s * 0.006} />
        {/* instrumentbræt */}
        <path d={path([[-0.86, 0.93, 0.9], [0.86, 0.93, 0.9], [0.84, 0.95, 0.6], [-0.84, 0.95, 0.6]])} fill="#120e10" />
        <path d={path([[-0.86, 0.8, 0.9], [0.86, 0.8, 0.9], [0.86, 0.95, 0.9], [-0.86, 0.95, 0.9]])} fill="#0c0a0c" />
        {/* radio-glød på ansigterne (volumen op) */}
        {volume > 0.01 && (
          <g style={{ mixBlendMode: "screen" }}>
            <ellipse cx={P(0, 1.05, 0).X} cy={P(0, 1.05, 0).Y} rx={P(0, 1.05, 0).s * 0.9} ry={P(0, 1.05, 0).s * 0.5} fill="url(#gRadio)" opacity={volume} />
          </g>
        )}
        {/* bakspejl + terninger der svinger */}
        {(() => {
          const m = P(0, 1.3, 0.28);
          const k = m.s;
          const sw = Math.sin(t * 3.1) * 0.25 + dice * Math.sin(t * 11) * 0.5;
          return (
            <g>
              <line x1={m.X} y1={P(0, 1.37, 0.24).Y} x2={m.X} y2={m.Y} stroke="#111" strokeWidth={k * 0.015} />
              <rect x={m.X - k * 0.13} y={m.Y - k * 0.03} width={k * 0.26} height={k * 0.06} rx={k * 0.02} fill="#18161a" />
              <rect x={m.X - k * 0.12} y={m.Y - k * 0.022} width={k * 0.24} height={k * 0.044} rx={k * 0.015} fill={L.sky} opacity={0.6} />
              <g transform={`rotate(${sw * 57},${m.X},${m.Y + k * 0.03})`}>
                <line x1={m.X} y1={m.Y + k * 0.03} x2={m.X} y2={m.Y + k * 0.14} stroke="#ddd" strokeWidth={k * 0.004} />
                <rect x={m.X - k * 0.045} y={m.Y + k * 0.14} width={k * 0.04} height={k * 0.04} rx={k * 0.006} fill="#e8e2d6" transform={`rotate(12,${m.X},${m.Y + k * 0.16})`} />
                <rect x={m.X + k * 0.008} y={m.Y + k * 0.15} width={k * 0.04} height={k * 0.04} rx={k * 0.006} fill="#e03a4a" transform={`rotate(-14,${m.X},${m.Y + k * 0.17})`} />
                <circle cx={m.X - k * 0.025} cy={m.Y + k * 0.16} r={k * 0.004} fill="#111" />
                <circle cx={m.X + k * 0.028} cy={m.Y + k * 0.17} r={k * 0.004} fill="#fff" />
              </g>
            </g>
          );
        })()}
        {/* stemning: dæmpning + glidende lys */}
        <rect x={-500} y={-500} width={2100} height={3000} fill={L.amb} opacity={L.ambK} style={{ mixBlendMode: "multiply" }} />
        <g style={{ mixBlendMode: "screen" }} opacity={0.35 + L.night * 0.35}>
          <rect x={wsB.X - 900 + sweep * 1500} y={wsT.Y - 200} width={90} height={1200} fill={L.night > 0.5 ? "#ffb060" : "#ffe6b0"} opacity={0.35} transform={`skewX(-20)`} filter="url(#fBlur8)" />
        </g>
      </g>

      {/* ---------- GLAS ---------- */}
      <path d={path(ws)} fill={`url(#${id}-glass)`} />
      <g clipPath={`url(#${id}-ws)`} style={{ mixBlendMode: "screen" }}>
        <path d={`M${wsT.X - 300 + sweep * 600},${wsT.Y - 50} l60,0 l-180,${wsB.Y - wsT.Y + 100} l-60,0Z`} fill="#fff" opacity={0.1} />
        <path d={`M${wsT.X - 180 + sweep * 600},${wsT.Y - 50} l22,0 l-180,${wsB.Y - wsT.Y + 100} l-22,0Z`} fill="#fff" opacity={0.12} />
      </g>
      {/* dug */}
      {s.fog > 0.01 && (
        <g mask={`url(#${id}-fogmask)`}>
          <path d={path(ws)} fill="#c8d0e0" opacity={s.fog * 0.82} filter="url(#fFog)" />
          {showL && <path d={path(sideWin(-1, s.windowDown))} fill="#c8d0e0" opacity={s.fog * 0.7} />}
          {showR && <path d={path(sideWin(1))} fill="#c8d0e0" opacity={s.fog * 0.7} />}
        </g>
      )}
      {showL && <path d={path(sideWin(-1, s.windowDown))} fill={`url(#${id}-glass)`} />}
      {showR && <path d={path(sideWin(1))} fill={`url(#${id}-glass)`} />}

      {/* A-stolper, B-stolper, tagkant */}
      {[-1, 1].map((k) => (
        <path key={k} d={path([[k * 0.84, 0.96, 0.93], [k * 0.93, 0.96, 0.92], [k * 0.74, 1.39, 0.2], [k * 0.7, 1.38, 0.2]])} fill={paintD} />
      ))}
      {showL && <path d={path([[-0.91, 0.95, -0.42], [-0.91, 0.95, -0.5], [-0.73, 1.39, -0.5], [-0.73, 1.39, -0.42]])} fill="#0c0a0c" />}
      {showR && <path d={path([[0.91, 0.95, -0.42], [0.91, 0.95, -0.5], [0.73, 1.39, -0.5], [0.73, 1.39, -0.42]])} fill="#0c0a0c" />}

      {/* tag + soltag */}
      <path d={path(roof)} fill={`url(#${id}-roof)`} />
      <path d={path(sunroof)} fill={roofOn > 0.02 ? "#0a0808" : mix("#14121a", L.sky, 0.4)} />
      <path d={path([[-0.73, 1.38, 0.22], [0.73, 1.38, 0.22]])} stroke={L.rim} strokeWidth={2.5} opacity={0.8} />

      {/* hende i soltaget (omkvædet) */}
      {roofOn > 0.02 && (
        <g clipPath={`url(#${id}-above)`} opacity={Math.min(1, roofOn * 1.5)}>
          <g transform={`translate(${roofP.X},${roofP.Y + (1 - roofOn) * roofP.k * 60}) scale(${roofP.k})`}>
            <Her id="her2" t={t} smile={cast.her.smile} talk={cast.her.talk} wind={cast.her.wind} glitter={cast.her.glitter} sweat={cast.her.sweat} look={cast.her.look} tilt={cast.her.tilt} armsUp={cast.her.armsUp} sway={cast.her.sway} rim={L.rim} rimK={0.8} />
          </g>
        </g>
      )}

      {/* motorhjelm */}
      <path d={path(hood)} fill={`url(#${id}-hood)`} />
      <path d={path([[0, 0.8, 2.27], [0, 0.95, 0.95]])} stroke={paintD} strokeWidth={2} opacity={0.5} />
      <path d={path([[-0.88, 0.95, 0.95], [0.88, 0.95, 0.95]])} stroke="#000" strokeWidth={3} opacity={0.4} />
      {/* lys der glider hen over lakken */}
      <g style={{ mixBlendMode: "screen" }}>
        {[0, 1].map((i) => {
          const u = ((t * (L.night > 0.5 ? 1.4 : 0.35) + i * 0.5) % 1) * 2.4 - 1.2;
          return <path key={i} d={path([[u - 0.06, 0.82, 2.2], [u + 0.06, 0.82, 2.2], [u * 0.85 + 0.05, 0.94, 1.0], [u * 0.85 - 0.05, 0.94, 1.0]])} fill={L.night > 0.5 ? "#ffcf8a" : "#fff"} opacity={L.night > 0.5 ? 0.28 : 0.1} />;
        })}
      </g>
      {/* motor-termometer på kølerdækslet (videoens motiv) */}
      {(() => {
        const g = P(0, 0.93, 2.02), bs = P(0, 0.83, 2.05);
        const k = g.s;
        const R = k * 0.095;
        const frac = Math.min(1, (temp - 10) / 50);
        const ang = (-220 + frac * 260) * (Math.PI / 180);
        const hot = temp > 44;
        return (
          <g>
            <path d={`M${bs.X - k * 0.05},${bs.Y} L${g.X - k * 0.03},${g.Y + R} L${g.X + k * 0.03},${g.Y + R} L${bs.X + k * 0.05},${bs.Y}Z`} fill={chrome} />
            <circle cx={g.X} cy={g.Y} r={R * 1.18} fill={chrome} stroke="#6a6e76" strokeWidth={R * 0.04} />
            <circle cx={g.X} cy={g.Y} r={R} fill={hot ? mix("#fff4ea", "#ffb0a0", (temp - 44) / 16) : "#f6f2e8"} />
            <path d={`M${g.X + Math.cos(((-220 + 0.68 * 260) * Math.PI) / 180) * R * 0.86},${g.Y + Math.sin(((-220 + 0.68 * 260) * Math.PI) / 180) * R * 0.86} A${R * 0.86},${R * 0.86} 0 0 1 ${g.X + Math.cos((40 * Math.PI) / 180) * R * 0.86},${g.Y + Math.sin((40 * Math.PI) / 180) * R * 0.86}`} stroke="#e02a2a" strokeWidth={R * 0.14} fill="none" />
            {Array.from({ length: 11 }).map((_, i) => {
              const a2 = ((-220 + i * 26) * Math.PI) / 180;
              return <line key={i} x1={g.X + Math.cos(a2) * R * 0.72} y1={g.Y + Math.sin(a2) * R * 0.72} x2={g.X + Math.cos(a2) * R * 0.9} y2={g.Y + Math.sin(a2) * R * 0.9} stroke="#222" strokeWidth={R * 0.04} />;
            })}
            <text x={g.X} y={g.Y + R * 0.55} fontFamily="Anton" fontSize={R * 0.42} textAnchor="middle" fill={hot ? "#d01a1a" : "#222"}>
              {temp >= 59 ? "HOT" : `${Math.round(temp)}°`}
            </text>
            <line x1={g.X} y1={g.Y} x2={g.X + Math.cos(ang) * R * 0.8} y2={g.Y + Math.sin(ang) * R * 0.8} stroke="#c01010" strokeWidth={R * 0.07} strokeLinecap="round" />
            <circle cx={g.X} cy={g.Y} r={R * 0.1} fill="#222" />
            <ellipse cx={g.X - R * 0.35} cy={g.Y - R * 0.45} rx={R * 0.45} ry={R * 0.18} fill="#fff" opacity={0.7} transform={`rotate(-25,${g.X - R * 0.35},${g.Y - R * 0.45})`} />
            {hot && <circle cx={g.X} cy={g.Y} r={R * 2.2} fill="url(#gHot)" opacity={Math.min(1, (temp - 44) / 10)} style={{ mixBlendMode: "screen" }} />}
            {/* damp fra kølerdækslet */}
            {steam > 0.01 &&
              Array.from({ length: 9 }).map((_, i) => {
                const ph = (t * 0.9 + i / 9) % 1;
                const sx = g.X + Math.sin(i * 2.3 + t * 2) * k * 0.15 * ph;
                const sy = g.Y - R - ph * k * 1.6;
                return <circle key={i} cx={sx} cy={sy} r={k * (0.06 + ph * 0.35)} fill="#f4f0ea" opacity={steam * 0.35 * (1 - ph)} filter="url(#fBlur8)" />;
              })}
          </g>
        );
      })()}
      {/* sidespejle */}
      {[-1, 1].map((k) => (
        <path key={`m${k}`} d={path([[k * 0.93, 1.0, 0.85], [k * 1.12, 1.02, 0.82], [k * 1.12, 1.12, 0.8], [k * 0.95, 1.1, 0.84]])} fill={paintD} stroke={L.rim} strokeOpacity={0.4} />
      ))}

      {/* front */}
      <path d={path(front)} fill={`url(#${id}-front)`} />
      <path d={path([[-0.93, 0.8, 2.28], [0.93, 0.8, 2.28]])} stroke={mix(paintL, L.rim, 0.5)} strokeWidth={Math.max(1.5, hoodF.s * 0.008)} />
      {/* kølergrill */}
      <path d={path([[-0.48, 0.46, 2.29], [0.48, 0.46, 2.29], [0.48, 0.71, 2.29], [-0.48, 0.71, 2.29]])} fill="#0e0e12" />
      {Array.from({ length: 6 }).map((_, i) => {
        const yy = 0.49 + i * 0.04;
        return <path key={i} d={path([[-0.46, yy, 2.295], [0.46, yy, 2.295]])} stroke={chrome} strokeWidth={Math.max(1, hoodF.s * 0.006)} opacity={0.75} />;
      })}
      <path d={path([[-0.49, 0.45, 2.3], [0.49, 0.45, 2.3], [0.49, 0.72, 2.3], [-0.49, 0.72, 2.3]])} fill="none" stroke={chrome} strokeWidth={Math.max(1.5, hoodF.s * 0.012)} />
      {lamp(-0.7, 0.6, 0.105, "l1")}
      {lamp(0.7, 0.6, 0.105, "l2")}
      {/* blinklys */}
      {[-1, 1].map((k) => (
        <path key={`b${k}`} d={path([[k * 0.62, 0.43, 2.29], [k * 0.86, 0.43, 2.29], [k * 0.86, 0.47, 2.29], [k * 0.62, 0.47, 2.29]])} fill="#f0902a" />
      ))}
      {/* kofanger i krom */}
      <path d={path([[-0.98, 0.3, 2.36], [0.98, 0.3, 2.36], [0.98, 0.41, 2.36], [-0.98, 0.41, 2.36]])} fill={chrome} />
      <path d={path([[-0.98, 0.39, 2.361], [0.98, 0.39, 2.361]])} stroke="#fff" strokeWidth={Math.max(1, hoodF.s * 0.01)} opacity={0.8} />
      {/* nummerplade */}
      {(() => {
        const a = P(-0.26, 0.47, 2.37), b = P(0.26, 0.33, 2.37);
        return (
          <g>
            <rect x={a.X} y={a.Y} width={b.X - a.X} height={b.Y - a.Y} fill="#f4f2ec" stroke="#c0202a" strokeWidth={(b.X - a.X) * 0.025} rx={(b.X - a.X) * 0.03} />
            <text x={(a.X + b.X) / 2} y={a.Y + (b.Y - a.Y) * 0.8} fontFamily="Anton" fontSize={(b.Y - a.Y) * 0.78} textAnchor="middle" fill="#111" letterSpacing={(b.X - a.X) * 0.02}>
              HOT 21
            </text>
          </g>
        );
      })()}
      {/* varm kant-lys langs tagets bagkant og siderne (solen bag bilen) */}
      <path d={path([[-0.73, 1.4, -1.15], [0.73, 1.4, -1.15]])} stroke={L.rim} strokeWidth={3} opacity={0.6} filter="url(#fBlur2)" />

      {/* lydbølger ud af vinduet (volumen op) */}
      {volume > 0.01 &&
        [0, 1, 2].map((i) => {
          const c = P(-0.95, 1.15, -0.1);
          const ph = ((t * 2.05 + i / 3) % 1);
          return <circle key={`v${i}`} cx={c.X - ph * c.s * 0.5} cy={c.Y} r={c.s * (0.1 + ph * 0.55)} fill="none" stroke="#ffe2a8" strokeWidth={c.s * 0.012 * (1 - ph)} opacity={volume * (1 - ph)} />;
        })}
    </g>
  );
};
