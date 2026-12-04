import React from "react";

/**
 * To originale, semi-realistiske figurer set forfra (fødder i (0,0), højde ~1000 world units).
 * HAM: mørk jakke, åben hvid skjorte, guldkæde, kort fade + skæg.
 * HENDE: lang krøllet hårpragt, creoler, rød satinkjole, glossy læber, vintage-kamera.
 */

type P = [number, number];
const hexMix = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const f = (v: number) => Math.max(0, Math.min(255, Math.round(k >= 0 ? v + (255 - v) * k : v * (1 + k))));
  return `rgb(${f((n >> 16) & 255)},${f((n >> 8) & 255)},${f(n & 255)})`;
};

/** kapsel mellem to punkter (lem) */
export const capsule = (a: P, b: P, r1: number, r2: number) => {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const L = Math.hypot(dx, dy) || 1;
  const nx = -dy / L, ny = dx / L;
  return `M${a[0] + nx * r1},${a[1] + ny * r1} L${b[0] + nx * r2},${b[1] + ny * r2} A${r2},${r2} 0 0 1 ${b[0] - nx * r2},${b[1] - ny * r2} L${a[0] - nx * r1},${a[1] - ny * r1} A${r1},${r1} 0 0 1 ${a[0] + nx * r1},${a[1] + ny * r1}Z`;
};

/** to-leds arm fra skulder til hånd med albue bøjet til siden (bend = ±1) */
const elbowOf = (s: P, h: P, len: number, bend: number): P => {
  const mx = (s[0] + h[0]) / 2, my = (s[1] + h[1]) / 2;
  const d = Math.hypot(h[0] - s[0], h[1] - s[1]);
  const off = Math.sqrt(Math.max(0, len * len - (d / 2) * (d / 2)));
  const nx = -(h[1] - s[1]) / (d || 1), ny = (h[0] - s[0]) / (d || 1);
  return [mx + nx * off * bend, my + ny * off * bend];
};

const Limb: React.FC<{ a: P; b: P; c: P; r: [number, number, number]; fill: string; shade: string; light: string }> = ({ a, b, c, r, fill, shade, light }) => (
  <g>
    <path d={`M${a[0]},${a[1]} L${b[0]},${b[1]}`} stroke={fill} strokeWidth={(r[0] + r[1])} strokeLinecap="round" />
    <path d={`M${b[0]},${b[1]} L${c[0]},${c[1]}`} stroke={fill} strokeWidth={(r[1] + r[2])} strokeLinecap="round" />
    <path d={`M${a[0]},${a[1]} L${b[0]},${b[1]} L${c[0]},${c[1]}`} stroke={light} strokeWidth={r[1] * 0.6} strokeLinecap="round" strokeLinejoin="round" fill="none" opacity={0.16} transform={`translate(${-r[1] * 0.4},0)`} />
    <path d={`M${a[0]},${a[1]} L${b[0]},${b[1]} L${c[0]},${c[1]}`} stroke={shade} strokeWidth={r[1] * 0.7} strokeLinecap="round" strokeLinejoin="round" fill="none" opacity={0.3} transform={`translate(${r[1] * 0.45},0)`} />
  </g>
);

const Hand: React.FC<{ p: P; skin: string; r?: number; open?: boolean; rot?: number }> = ({ p, skin, r = 20, open = false, rot = 0 }) => {
  const d = hexMix(skin, -0.3), l = hexMix(skin, 0.2);
  return (
    <g transform={`translate(${p[0]},${p[1]}) rotate(${rot})`}>
      {open ? (
        <g>
          <ellipse cx={0} cy={0} rx={r * 0.95} ry={r * 1.1} fill={skin} />
          {[-0.6, -0.2, 0.2, 0.6].map((k, i) => (
            <path key={i} d={capsule([k * r, -r * 0.6], [k * r * 1.25, -r * (1.75 - Math.abs(k) * 0.4)], r * 0.2, r * 0.17)} fill={skin} />
          ))}
          <path d={capsule([-r * 0.8, r * 0.1], [-r * 1.45, -r * 0.55], r * 0.24, r * 0.18)} fill={skin} />
          <ellipse cx={-r * 0.2} cy={-r * 0.1} rx={r * 0.5} ry={r * 0.6} fill={l} opacity={0.3} />
          <path d={`M${-r * 0.5},${r * 0.3} Q0,${r * 0.55} ${r * 0.5},${r * 0.2}`} stroke={d} strokeWidth={r * 0.08} fill="none" opacity={0.6} />
        </g>
      ) : (
        <g>
          <ellipse cx={0} cy={0} rx={r} ry={r * 1.15} fill={skin} />
          <path d={`M${-r * 0.8},${r * 0.2} Q0,${r * 0.6} ${r * 0.8},${r * 0.2}`} stroke={d} strokeWidth={r * 0.1} fill="none" />
          <path d={`M${-r * 0.4},${-r * 0.2} L${-r * 0.4},${r * 0.45} M0,${-r * 0.25} L0,${r * 0.5} M${r * 0.4},${-r * 0.2} L${r * 0.4},${r * 0.45}`} stroke={d} strokeWidth={r * 0.07} opacity={0.5} />
          <ellipse cx={-r * 0.3} cy={-r * 0.35} rx={r * 0.45} ry={r * 0.35} fill={l} opacity={0.35} />
        </g>
      )}
    </g>
  );
};

/** Ansigtstræk (fælles). cx = vandret forskydning af trækkene (drejning). */
const Eyes: React.FC<{ y: number; dx: number; sp: number; w: number; iris: string; lash: boolean; squint: number; look: number; blink: number }> = ({ y, dx, sp, w, iris, lash, squint, look, blink }) => {
  const open = Math.max(0.08, (1 - squint * 0.8) * (1 - blink));
  return (
    <g>
      {[-1, 1].map((s) => {
        const ex = dx + s * sp;
        const h = w * 0.42 * open;
        return (
          <g key={s}>
            <path d={`M${ex - w},${y} Q${ex},${y - h * 1.6} ${ex + w},${y} Q${ex},${y + h * 1.1} ${ex - w},${y}Z`} fill="#f3ece4" />
            <clipPath id={`eye${s}${Math.round(ex)}${Math.round(y)}`}>
              <path d={`M${ex - w},${y} Q${ex},${y - h * 1.6} ${ex + w},${y} Q${ex},${y + h * 1.1} ${ex - w},${y}Z`} />
            </clipPath>
            <g clipPath={`url(#eye${s}${Math.round(ex)}${Math.round(y)})`}>
              <circle cx={ex + look * w * 0.35} cy={y - h * 0.1} r={w * 0.52} fill={iris} />
              <circle cx={ex + look * w * 0.35} cy={y - h * 0.1} r={w * 0.26} fill="#0a0604" />
              <circle cx={ex + look * w * 0.35 - w * 0.18} cy={y - h * 0.35} r={w * 0.13} fill="#fff" />
              <path d={`M${ex - w},${y - h * 1.6} L${ex + w},${y - h * 1.6} L${ex + w},${y - h * 0.4} Q${ex},${y - h * 1.2} ${ex - w},${y - h * 0.4}Z`} fill="#000" opacity={0.25} />
            </g>
            {/* øvre øjenlåg-linje */}
            <path d={`M${ex - w * 1.05},${y + 1} Q${ex},${y - h * 1.7} ${ex + w * 1.08},${y - 1}`} stroke="#120806" strokeWidth={lash ? w * 0.22 : w * 0.13} fill="none" strokeLinecap="round" />
            {lash && (
              <path d={`M${ex + s * w * 0.95},${y - h * 0.3} l${s * w * 0.45},${-w * 0.35} M${ex + s * w * 0.6},${y - h * 0.9} l${s * w * 0.3},${-w * 0.45}`} stroke="#120806" strokeWidth={w * 0.1} strokeLinecap="round" />
            )}
            {/* lille fold under øjet */}
            <path d={`M${ex - w * 0.7},${y + h * 0.9 + w * 0.15} Q${ex},${y + h * 1.2 + w * 0.2} ${ex + w * 0.7},${y + h * 0.9 + w * 0.15}`} stroke="#000" strokeWidth={w * 0.06} fill="none" opacity={0.25} />
          </g>
        );
      })}
    </g>
  );
};


/** ærme/arm efter tøjtype: t-shirt = bare underarme (evt. tatoveret), varsity = mørk manchet */
const Arm: React.FC<{ st: ManStyle; a: P; b: P; c: P }> = ({ st, a, b, c }) => {
  const top = st.top, dJ = hexMix(top, -0.5), lJ = hexMix(top, 0.22);
  const skin = st.skin, dS = hexMix(skin, -0.35), lS = hexMix(skin, 0.22);
  const bw = st.build ?? 1;
  const r: [number, number, number] = [34 * bw, 29 * bw, 24 * bw];
  if (st.topKind === "tee") {
    const m: P = [a[0] + (b[0] - a[0]) * 0.62, a[1] + (b[1] - a[1]) * 0.62];
    return (
      <g>
        <Limb a={a} b={b} c={c} r={[r[0] * 0.9, r[1] * 0.92, r[2] * 0.85]} fill={skin} shade={dS} light={lS} />
        {st.armTat && <g opacity={0.55}>
          <path d={`M${m[0]},${m[1]} L${b[0]},${b[1]} L${c[0]},${c[1]}`} stroke="#22303e" strokeWidth={r[1] * 0.75} strokeDasharray="18 5 6 9 12 4 3 7" fill="none" strokeLinejoin="round" opacity={0.7} />
          <path d={`M${b[0]},${b[1]} L${c[0]},${c[1]}`} stroke="#22303e" strokeWidth={3} strokeDasharray="22 10" fill="none" transform="translate(-12,0)" />
          <circle cx={(b[0] + c[0]) / 2} cy={(b[1] + c[1]) / 2} r={11} fill="none" stroke="#22303e" strokeWidth={4} />
        </g>}
        <path d={`M${a[0]},${a[1]} L${m[0]},${m[1]}`} stroke={top} strokeWidth={r[0] * 1.95} strokeLinecap="round" />
        <path d={`M${a[0]},${a[1]} L${m[0]},${m[1]}`} stroke={lJ} strokeWidth={r[0] * 0.6} strokeLinecap="round" opacity={0.18} transform={`translate(${-r[0] * 0.5},0)`} />
      </g>
    );
  }
  const k: P = [b[0] + (c[0] - b[0]) * 0.8, b[1] + (c[1] - b[1]) * 0.8];
  return (
    <g>
      <path d={`M${a[0]},${a[1]} L${b[0]},${b[1]} L${c[0]},${c[1]}`} stroke={hexMix(top, -0.45)} strokeWidth={r[1] * 2 + 7} strokeLinecap="round" strokeLinejoin="round" fill="none" opacity={0.85} />
      <Limb a={a} b={b} c={c} r={r} fill={top} shade={dJ} light={lJ} />
      {st.topKind === "varsity" && <path d={`M${k[0]},${k[1]} L${c[0] + (k[0] - c[0]) * 0.3},${c[1] + (k[1] - c[1]) * 0.3}`} stroke="#18181c" strokeWidth={r[2] * 2.1} strokeLinecap="butt" />}
      {st.topKind === "varsity" && <path d={`M${k[0]},${k[1]} L${c[0] + (k[0] - c[0]) * 0.3},${c[1] + (k[1] - c[1]) * 0.3}`} stroke="#e8e2d4" strokeWidth={r[2] * 2.1} strokeDasharray="3 9" strokeLinecap="butt" opacity={0.5} />}
    </g>
  );
};

/** halstatovering (ornamentik) */
const NeckTat: React.FC<{ x: number; y0: number; y1: number; w: number }> = ({ x, y0, y1, w }) => {
  const my = (y0 + y1) / 2;
  return (
    <g stroke="#1e2a38" fill="none" opacity={0.62}>
      <circle cx={x} cy={my} r={12} strokeWidth={3.5} />
      {Array.from({ length: 8 }).map((_, i) => {
        const a = (i / 8) * Math.PI * 2;
        return <path key={i} d={`M${x + Math.cos(a) * 12},${my + Math.sin(a) * 12} Q${x + Math.cos(a + 0.4) * 24},${my + Math.sin(a + 0.4) * 22} ${x + Math.cos(a) * 26},${my + Math.sin(a) * 24}`} strokeWidth={2.5} />;
      })}
      {[-1, 1].map((sd) => <g key={sd}>
        <path d={`M${x + sd * 20},${y0} C${x + sd * (w + 6)},${my - 10} ${x + sd * 14},${my + 6} ${x + sd * (w + 4)},${y1}`} strokeWidth={4} />
        <path d={`M${x + sd * (w - 4)},${y0 + 4} q${sd * 10},12 0,22 q${-sd * 10},10 0,22`} strokeWidth={3} />
        <circle cx={x + sd * (w - 6)} cy={my + 8} r={5} fill="#1e2a38" />
      </g>)}
      <path d={`M${x - 14},${y1 - 6} Q${x},${y1 - 18} ${x + 14},${y1 - 6}`} strokeWidth={3} />
    </g>
  );
};

// ---------------------------------------------------------------- DETALJE-HOVED (portrætfigurer)
const DetailHead: React.FC<{ st: ManStyle; cid: string; smile: number; squint: number; look: number; blink: number; turn: number }> = ({ st, cid, smile, squint, look, blink, turn }) => {
  const skin = st.skin, d = hexMix(skin, -0.3), dd = hexMix(skin, -0.52), l = hexMix(skin, 0.3);
  const W = 54 * (st.faceW ?? 1);
  const f = turn * 16;
  const hairC = st.hairC ?? "#141110", hD = hexMix(hairC, -0.45), hL = hexMix(hairC, 0.4);
  const brow = st.browC ?? hairC;
  const bald = st.hair === "bald";
  const top = bald ? -106 : -92;
  const face = `M${-W},-14 C${-W - 2},${top + 22} ${-W * 0.6},${top} 0,${top} C${W * 0.6},${top} ${W + 2},${top + 22} ${W},-14 C${W - 1},30 ${W * 0.7},66 0,76 C${-W * 0.7},66 ${-W + 1},30 ${-W},-14Z`;
  const jaw = `M${-W},-2 C${-W + 2},34 ${-W * 0.7},66 0,76 C${W * 0.7},66 ${W - 2},34 ${W},-2 C${W * 0.6},26 ${W * 0.3},22 0,24 C${-W * 0.3},22 ${-W * 0.6},26 ${-W},-2Z`;
  const sq = Math.min(0.9, squint + (st.lids ?? 0));
  const nw = st.nose ?? 1;
  const lip = st.lipC ?? hexMix(skin, -0.25);
  const bw = st.browW ?? 7;
  const sm = smile;
  const hairShort = `M${-W - 1},-38 C${-W - 4},${top - 8} ${-W * 0.5},${top - 20} 0,${top - 20} C${W * 0.5},${top - 20} ${W + 4},${top - 8} ${W + 1},-38 C${W - 4},-56 ${W * 0.55},-62 14,-66 L0,-58 L-14,-66 C${-W * 0.55},-62 ${-W + 4},-56 ${-W - 1},-38Z`;
  const hairFringe = `M${-W - 2},-36 C${-W - 6},${top - 12} ${-W * 0.5},${top - 26} 0,${top - 26} C${W * 0.5},${top - 26} ${W + 6},${top - 12} ${W + 2},-36 L${W - 6},-48 ${Array.from({ length: 11 }).map((_, i) => `L${W - 10 - i * ((2 * W - 20) / 10)},${-50 - (i % 2) * 4 + Math.sin(i * 1.7) * 2}`).join(" ")} L${-W + 6},-48Z`;
  const beardFull = `M${-W - 2},-12 C${-W + 2},44 ${-W * 0.8},104 0,118 C${W * 0.8},104 ${W - 2},44 ${W + 2},-12 C${W - 6},6 ${W * 0.7},14 ${W * 0.5},14 C${W * 0.3},16 ${f + 26},22 ${f + 26},24 C${f + 14},20 ${f - 14},20 ${f - 26},24 C${-W * 0.3},16 ${-W * 0.5},14 ${-W * 0.5},14 C${-W * 0.7},14 ${-W + 6},6 ${-W - 2},-12Z`;
  const age = st.beardKind === "full" ? 0.45 : 0.18;
  const strands = (n: number, x0: number, x1: number, y0: number, y1: number, len: number, col: string, op: number, wdt = 2.5) =>
    Array.from({ length: n }).map((_, i) => {
      const x = x0 + ((i * 37) % n) / n * (x1 - x0);
      const y = y0 + ((i * 53) % n) / n * (y1 - y0);
      const a = Math.sin(i * 2.3) * 0.35;
      return <path key={i} d={`M${x},${y} q${a * len},${len * 0.5} ${a * len * 0.6},${len}`} stroke={col} strokeWidth={wdt} opacity={op} fill="none" strokeLinecap="round" />;
    });
  return (
    <g>
      <defs>
        <clipPath id={`${cid}-dface`}><path d={face} /></clipPath>
        <clipPath id={`${cid}-hair`}><path d={st.hair === "fringe" ? hairFringe : hairShort} /></clipPath>
        <clipPath id={`${cid}-beard`}><path d={beardFull} /></clipPath>
        <radialGradient id={`${cid}-dskin`} cx="0.36" cy="0.34" r="0.78">
          <stop offset="0" stopColor={l} />
          <stop offset="0.5" stopColor={skin} />
          <stop offset="1" stopColor={d} />
        </radialGradient>
      </defs>
      {/* ører */}
      {[-1, 1].map((sd) => (
        <g key={sd}>
          <ellipse cx={sd * (W + 3)} cy={-6} rx={12} ry={23} fill={sd < 0 ? skin : d} />
          <path d={`M${sd * (W + 5)},-22 Q${sd * (W + 12)},-6 ${sd * (W + 4)},10`} stroke={dd} strokeWidth={3} fill="none" opacity={0.55} />
          <ellipse cx={sd * (W + 2)} cy={-4} rx={4} ry={9} fill={dd} opacity={0.4} />
        </g>
      ))}
      <path d={face} fill={`url(#${cid}-dskin)`} />
      <g clipPath={`url(#${cid}-dface)`}>
        <ellipse cx={W * 0.85} cy={0} rx={W * 0.42} ry={100} fill={dd} opacity={0.3} filter="url(#fBlur6)" />
        <ellipse cx={f - 4} cy={top + 36} rx={W * 0.55} ry={18} fill={l} opacity={0.35} filter="url(#fBlur6)" />
        <ellipse cx={-W * 0.45 + f} cy={10} rx={17} ry={11} fill={l} opacity={0.35} filter="url(#fBlur2)" />
        <ellipse cx={W * 0.45 + f} cy={12} rx={15} ry={10} fill={hexMix(skin, -0.1)} opacity={0.35} filter="url(#fBlur2)" />
        {/* øjenhuler */}
        {[-1, 1].map((sd) => <ellipse key={sd} cx={f + sd * 24} cy={-18} rx={20} ry={11} fill={dd} opacity={0.22} filter="url(#fBlur2)" />)}
        {/* næse-mund-linjer */}
        <path d={`M${f - 18},14 Q${f - 30},30 ${f - 26},46 M${f + 18},14 Q${f + 30},30 ${f + 26},46`} stroke={d} strokeWidth={2.5} fill="none" opacity={age} />
        {/* skaldet isse: skygge + glans */}
        {bald && <g>
          <path d={`M${-W - 4},-46 C${-W},${top - 14} ${W},${top - 14} ${W + 4},-46 C${W * 0.7},-70 ${-W * 0.7},-70 ${-W - 4},-46Z`} fill="#4a3a36" opacity={0.13} />
          <ellipse cx={-16} cy={top + 20} rx={22} ry={11} fill="#fff" opacity={0.4} filter="url(#fBlur2)" />
          <path d={`M${-24},${top + 46} Q0,${top + 40} 22,${top + 46}`} stroke={d} strokeWidth={2} fill="none" opacity={0.35} />
        </g>}
        {/* stubbe */}
        {st.beardKind === "goatee" && <path d={jaw} fill={hairC} opacity={0.2} />}
      </g>
      {/* ---- hår ---- */}
      {st.hair === "short" && <g>
        {/* fade i siderne */}
        {[-1, 1].map((sd) => <path key={sd} d={`M${sd * (W + 1)},-14 L${sd * (W + 2)},-56 L${sd * (W - 16)},-62 L${sd * (W - 6)},-20Z`} fill={hairC} opacity={0.42} />)}
        <path d={hairShort} fill={hairC} />
        <g clipPath={`url(#${cid}-hair)`}>{strands(40, -W + 6, W - 6, top - 22, -64, 12, hL, 0.3, 2)}</g>
        <path d={`M${-W * 0.5},${top - 12} Q0,${top - 22} ${W * 0.55},${top - 10}`} stroke={hL} strokeWidth={4} fill="none" opacity={0.35} />
      </g>}
      {st.hair === "fringe" && <g>
        {[-1, 1].map((sd) => <path key={sd} d={`M${sd * (W + 1)},-14 L${sd * (W + 3)},-60 L${sd * (W - 14)},-60 L${sd * (W - 4)},-20Z`} fill={hD} opacity={0.4} />)}
        <path d={hairFringe} fill={hairC} />
        <g clipPath={`url(#${cid}-hair)`}>
          {strands(44, -W + 4, W - 4, top - 30, -56, 18, hD, 0.4, 2.5)}
          {strands(30, -W + 10, W - 10, top - 26, -60, 16, hL, 0.45, 2)}
        </g>
        <path d={`M${-W * 0.6},${top - 14} Q0,${top - 28} ${W * 0.5},${top - 16}`} stroke="#fff4d0" strokeWidth={5} fill="none" opacity={0.3} />
        <path d={`M${-W + 8},-49 L${W - 8},-49`} stroke={hD} strokeWidth={3} opacity={0.45} />
      </g>}
      {/* ---- skæg ---- */}
      {st.beardKind === "full" && (() => {
        const bc = st.beardC ?? "#6a4428", bD = hexMix(bc, -0.45), bL = hexMix(bc, 0.35);
        return <g>
          <path d={beardFull} fill={bc} />
          <g clipPath={`url(#${cid}-beard)`}>
          <path d={`M${W * 0.2},20 C${W * 0.7},20 ${W},10 ${W + 2},-16 C${W - 2},44 ${W * 0.78},100 0,116 C${W * 0.4},96 ${W * 0.4},50 ${W * 0.2},20Z`} fill={bD} opacity={0.45} />
          {strands(60, -W + 4, W - 4, 0, 96, 18, bD, 0.55, 2.5)}
          {strands(36, -W + 8, W * 0.3, 4, 90, 16, bL, 0.4, 2)}
          </g>
          {/* mundhul i skægget */}
          <path d={`M${f - 22},40 Q${f},${50 + sm * 6} ${f + 22},40 Q${f},${60} ${f - 22},40Z`} fill={hexMix(skin, -0.35)} opacity={0.6} />
        </g>;
      })()}
      {/* ---- mund ---- */}
      <path d={`M${f - 20},${38 - sm * 3} Q${f - 8},33 ${f},35 Q${f + 8},33 ${f + 20},${38 - sm * 3} Q${f},${40} ${f - 20},${38 - sm * 3}Z`} fill={lip} />
      <path d={`M${f - 18},${39 - sm * 3} Q${f},${50 + sm * 4} ${f + 18},${39 - sm * 3} Q${f},${42 + sm * 3} ${f - 18},${39 - sm * 3}Z`} fill={hexMix(lip, 0.15)} />
      {sm > 0.6 && <path d={`M${f - 14},${39} Q${f},${44 + sm * 2} ${f + 14},${39}`} stroke="#f4efe6" strokeWidth={4} fill="none" />}
      <path d={`M${f - 21},${38 - sm * 3} Q${f},${40 + sm * 4} ${f + 21},${38 - sm * 3}`} stroke="#3a1810" strokeWidth={2.5} fill="none" />
      <ellipse cx={f - 4} cy={45 + sm * 2} rx={6} ry={2.5} fill="#fff" opacity={0.25} />
      {/* overskæg + fipskæg */}
      {st.beardKind === "full" && <path d={`M${f - 34},40 Q${f - 18},20 ${f},28 Q${f + 18},20 ${f + 34},40 Q${f + 16},32 ${f},34 Q${f - 16},32 ${f - 34},40Z`} fill={hexMix(st.beardC ?? "#6a4428", -0.15)} />}
      {st.beardKind === "goatee" && <g fill={hairC}>
        <path d={`M${f - 24},34 Q${f - 12},24 ${f},28 Q${f + 12},24 ${f + 24},34 Q${f + 12},30 ${f},31 Q${f - 12},30 ${f - 24},34Z`} />
        <path d={`M${f - 4},50 L${f + 4},50 L${f + 3},58 L${f - 3},58Z`} />
        <path d={`M${f - 15},62 Q${f},58 ${f + 15},62 Q${f + 11},72 ${f},74 Q${f - 11},72 ${f - 15},62Z`} opacity={0.85} />
      </g>}
      {/* ---- næse ---- */}
      <path d={`M${f + 5},-14 C${f + 9},2 ${f + 15 * nw},10 ${f + 12 * nw},18`} stroke={d} strokeWidth={3.5} fill="none" />
      <path d={`M${f - 4},-12 L${f - 5},6`} stroke={l} strokeWidth={4} opacity={0.4} strokeLinecap="round" />
      <ellipse cx={f} cy={14} rx={12 * nw} ry={8} fill={d} opacity={0.4} />
      <ellipse cx={f - 3} cy={9} rx={5} ry={4} fill={l} opacity={0.6} />
      {[-1, 1].map((sd) => <ellipse key={sd} cx={f + sd * 9 * nw} cy={19} rx={5 * nw} ry={3} fill={dd} opacity={0.75} />)}
      {/* ---- øjne + bryn ---- */}
      {[-1, 1].map((sd) => <path key={sd} d={`M${f + sd * 12},-27 Q${f + sd * 24},${-33 + sq * 4} ${f + sd * 37},-25`} stroke={dd} strokeWidth={2} fill="none" opacity={0.55} />)}
      <Eyes y={-14} dx={f} sp={23} w={13} iris={st.iris ?? "#3a2212"} lash={false} squint={sq} look={look} blink={blink} />
      {[-1, 1].map((sd) => (
        <path key={sd} d={`M${f + sd * 7},${-33 + sq * 6} Q${f + sd * 22},${-44 + sq * 4} ${f + sd * 42},${-36 + sq * 2}`} stroke={brow} strokeWidth={bw} fill="none" strokeLinecap="round" />
      ))}
      {[-1, 1].map((sd) => (
        <path key={sd} d={`M${f + sd * 10},${-34 + sq * 6} l${sd * 8},-4 m${sd * 6},-2 l${sd * 8},-1 m${sd * 6},0 l${sd * 8},2`} stroke={hexMix(brow, -0.3)} strokeWidth={1.5} fill="none" opacity={0.6} />
      ))}
    </g>
  );
};

// ---------------------------------------------------------------- HAM
export type ManPose = "stand" | "sit" | "stop" | "fall" | "reach" | "talk" | "dance" | "offer" | "hype" | "jump" | "dj" | "down" | "toast";
export type ManStyle = {
  skin: string; top: string; topKind: "suit" | "hoodie" | "tee" | "varsity" | "longsleeve"; hat: "none" | "cap" | "beanie"; hatC?: string; pants?: string; beard?: boolean; print?: string;
  // portræt-detaljer (giver DetailHead)
  hair?: "short" | "fringe" | "bald"; hairC?: string; beardKind?: "full" | "goatee" | "none"; beardC?: string; browC?: string; browW?: number;
  iris?: string; faceW?: number; build?: number; neckTat?: boolean; armTat?: boolean; chain?: "tag" | "coin"; lids?: number; nose?: number; lipC?: string;
};
export const SUIT: ManStyle = { skin: "#82543a", top: "#1b1d26", topKind: "suit", hat: "none", beard: true };
export const Man: React.FC<{
  id: string;
  x: number;
  y: number;
  s?: number;
  pose?: ManPose;
  t?: number;
  k?: number; // pose-fremdrift 0..1
  turn?: number; // -1..1 hoveddrejning
  squint?: number;
  smile?: number;
  look?: number;
  reachTo?: P; // lokal koordinat hvor højre hånd skal være
  rim?: string;
  flip?: boolean;
  st?: ManStyle;
  glow?: number; // hjerte der gløder gennem tøjet
  holdL?: React.ReactNode; // ting i venstre hånd (lokale koord. omkring hånden)
  holdR?: React.ReactNode;
}> = ({ id, x, y, s = 1, pose = "stand", t = 0, k = 1, turn = 0, squint = 0, smile = 0.3, look = 0, reachTo, rim = "#ffcf8a", flip = false, st = SUIT, glow = 0, holdL, holdR }) => {
  const skin = st.skin, dSkin = hexMix(skin, -0.35), lSkin = hexMix(skin, 0.22);
  const jacket = st.top, dJ = hexMix(st.top, -0.5), lJ = hexMix(st.top, 0.22);
  const pantsC = st.pants ?? "#15161d";
  const sit = pose === "sit" || pose === "stop" || pose === "fall" || pose === "down";
  const fallK = pose === "fall" ? k : 0;
  const sway = pose === "dance" ? Math.sin(t * 3.1) * 10 : 0;
  const breath = Math.sin(t * 1.9) * 2.5;
  // kropsakse
  const hipY = sit ? -270 : -500;
  const shY = (sit ? -580 : -810) + breath + fallK * 60;
  const lean = fallK * -30 + sway * 0.5;
  const downK = pose === "down" ? k : 0;
  const headC: P = [lean * 1.6 + turn * 6, shY - 120 + downK * 46];
  const bw = st.build ?? 1;
  const shL: P = [-98 * bw + lean, shY + 10], shR: P = [98 * bw + lean, shY + 10];
  // hænder
  let hL: P = [-118, hipY + 10], hR: P = [118, hipY + 10];
  if (sit) {
    hL = [-70, hipY - 20];
    hR = [70, hipY - 20];
  }
  if (pose === "stop") hR = [70, shY + 60 - k * 50];
  if (pose === "fall") { hL = [-190, shY + 80]; hR = [190, shY + 80]; }
  if (pose === "talk") hR = [150 + Math.sin(t * 4) * 12, hipY - 30 + Math.cos(t * 3) * 10];
  if (pose === "dance") { const pm = Math.sin(t * 6.75); hL = [-62, shY + 50 + pm * 45]; hR = [70, shY + 50 - pm * 45]; }
  if (pose === "offer") hR = [130 + k * 70, shY + 190 - k * 40];
  if (pose === "hype") hR = [130 + Math.sin(t * 8) * 10, shY - 250 + Math.abs(Math.sin(t * 8)) * 30];
  if (pose === "jump") { hL = [-170, shY - 220]; hR = [170, shY - 220]; }
  if (pose === "dj") { hL = [-100 + Math.sin(t * 6) * 8, hipY - 90]; hR = [110, hipY - 100 + Math.sin(t * 8.6) * 14]; }
  if (pose === "down") { hL = [-40, shY + 120]; hR = [40, shY + 120]; }
  if (pose === "toast") hR = [140, shY - 120];
  if (reachTo) hR = reachTo;
  const elL = elbowOf(shL, hL, 165, 1);
  const elR = elbowOf(shR, hR, 165, pose === "stop" ? 1 : -1);
  const suit = st.topKind === "suit";
  const torso = `M${shL[0] + 6},${shY - 6} C${-40 + lean},${shY - 22} ${40 + lean},${shY - 22} ${shR[0] - 6},${shY - 6} C${shR[0] + 16},${shY + 30} ${shR[0] + 6},${shY + 140} ${78 * bw},${hipY + 10} L${-78 * bw},${hipY + 10} C${shL[0] - 6},${shY + 140} ${shL[0] - 16},${shY + 30} ${shL[0] + 6},${shY - 6}Z`;
  const hx = headC[0], hy = headC[1];
  const face = `M${hx - 54},${hy - 12} C${hx - 56},${hy - 70} ${hx - 30},${hy - 86} ${hx},${hy - 86} C${hx + 30},${hy - 86} ${hx + 56},${hy - 70} ${hx + 54},${hy - 12} C${hx + 52},${hy + 30} ${hx + 36},${hy + 66} ${hx},${hy + 74} C${hx - 36},${hy + 66} ${hx - 52},${hy + 30} ${hx - 54},${hy - 12}Z`;
  const fx = hx + turn * 16; // ansigtstræk forskydes ved drejning
  const cid = `man-${id}`;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
      <defs>
        <clipPath id={`${cid}-face`}><path d={face} /></clipPath>
        <clipPath id={`${cid}-torso`}><path d={torso} /></clipPath>
        <linearGradient id={`${cid}-skin`} x1="0" y1="0" x2="1" y2="0.2">
          <stop offset="0" stopColor={lSkin} />
          <stop offset="0.45" stopColor={skin} />
          <stop offset="1" stopColor={dSkin} />
        </linearGradient>
      </defs>
      {/* slagskygge */}
      <ellipse cx={0} cy={4} rx={sit ? 190 : 130} ry={22} fill="#000" opacity={0.45} filter="url(#fBlur6)" />
      {/* ben */}
      {sit ? (
        <g>
          {/* lår mod kameraet (forkortet) + skinneben */}
          {[-1, 1].map((sd) => (
            <g key={sd}>
              <path d={`M${sd * 52},${hipY + 30} L${sd * 62},-40`} stroke={pantsC} strokeWidth={72} strokeLinecap="round" />
              <path d={capsule([sd * 52, hipY + 30], [sd * 62, -40], 14, 12)} fill="#2e3242" opacity={0.6} transform={`translate(${-sd * 10},0)`} />
              <ellipse cx={sd * 54} cy={hipY + 26} rx={58} ry={46} fill="#1a1c25" />
              <ellipse cx={sd * 46} cy={hipY + 10} rx={34} ry={18} fill="#3a3f55" opacity={0.5} />
              {/* sko */}
              <path d={`M${sd * 62 - 44},-6 C${sd * 62 - 44},-40 ${sd * 62 + 44},-40 ${sd * 62 + 44},-6 L${sd * 62 + 44},6 L${sd * 62 - 44},6Z`} fill="#0b0b0d" />
              <path d={`M${sd * 62 - 30},-26 Q${sd * 62},-36 ${sd * 62 + 30},-26`} stroke="#5a5a66" strokeWidth={4} fill="none" opacity={0.6} />
            </g>
          ))}
        </g>
      ) : (
        <g>
          {[-1, 1].map((sd) => {
            const sw = pose === "dance" ? Math.sin(t * 3.1 + sd) * 8 : 0;
            return (
              <g key={sd}>
                <path d={`M${sd * 44},${hipY} L${sd * 46 + sw},-250 L${sd * 48},-30`} stroke={pantsC} strokeWidth={74} strokeLinecap="round" strokeLinejoin="round" fill="none" />
                <path d={capsule([sd * 40, hipY], [sd * 44, -40], 10, 8)} fill="#323646" opacity={0.6} transform={`translate(${-sd * 12},0)`} />
                <path d={`M${sd * 48 - 40},-4 C${sd * 48 - 40},-44 ${sd * 48 + 46},-40 ${sd * 48 + 52},-8 L${sd * 48 + 52},6 L${sd * 48 - 40},6Z`} fill="#0b0b0d" />
                <path d={`M${sd * 48 - 26},-28 Q${sd * 48 + 4},-38 ${sd * 48 + 34},-24`} stroke="#5a5a66" strokeWidth={4} fill="none" opacity={0.6} />
              </g>
            );
          })}
        </g>
      )}
      {/* venstre arm bag (ærme) */}
      <Arm st={st} a={shL} b={elL} c={hL} />
      <Hand p={hL} skin={skin} r={21} />
      {holdL && <g transform={`translate(${hL[0]},${hL[1]})`}>{holdL}</g>}
      {/* hals */}
      <path d={`M${hx - 24 * bw},${hy + 40} L${hx - 28 * bw},${shY + 6} L${hx + 28 * bw},${shY + 6} L${hx + 24 * bw},${hy + 40}Z`} fill={st.hair ? skin : dSkin} />
      {st.hair && <path d={`M${hx - 24 * bw},${hy + 40} L${hx + 24 * bw},${hy + 40} L${hx + 26 * bw},${hy + 74} Q${hx},${hy + 92} ${hx - 26 * bw},${hy + 74}Z`} fill={dSkin} opacity={0.55} />}
      {st.neckTat && <NeckTat x={hx} y0={hy + (st.beardKind === "full" ? 100 : 80)} y1={shY + 6} w={24 * bw} />}
      {/* torso */}
      <path d={torso} fill={jacket} />
      <g clipPath={`url(#${cid}-torso)`}>
        {suit && <g>
        {/* åben skjorte (V) + bryst */}
        <path d={`M${-46 + lean},${shY - 14} L${lean},${shY + 150} L${46 + lean},${shY - 14}Z`} fill="#efe9de" />
        <path d={`M${-26 + lean},${shY - 10} L${lean},${shY + 110} L${26 + lean},${shY - 10}Z`} fill={skin} />
        <path d={`M${-22 + lean},${shY - 6} L${lean},${shY + 90} L${22 + lean},${shY - 6}Z`} fill={dSkin} opacity={0.4} />
        {/* guldkæde */}
        <path d={`M${-30 + lean},${shY - 8} Q${lean},${shY + 70} ${30 + lean},${shY - 8}`} stroke="url(#gGold)" strokeWidth={7} fill="none" strokeDasharray="7 3" />
        <circle cx={lean} cy={shY + 46} r={4} fill="#fff6d8" opacity={0.9} />
        {/* revers */}
        <path d={`M${-50 + lean},${shY - 16} L${-6 + lean},${shY + 170} L${-30 + lean},${shY + 150} L${-70 + lean},${shY + 30}Z`} fill={lJ} opacity={0.55} />
        <path d={`M${50 + lean},${shY - 16} L${6 + lean},${shY + 170} L${30 + lean},${shY + 150} L${70 + lean},${shY + 30}Z`} fill={dJ} opacity={0.7} />
        {/* knap + lommer */}
        <circle cx={lean + 4} cy={shY + 200} r={6} fill="#2b2d38" />
        <rect x={-92} y={hipY - 60} width={56} height={6} fill={dJ} />
        <rect x={36} y={hipY - 60} width={56} height={6} fill={dJ} />
        <rect x={40} y={shY + 70} width={40} height={5} fill={dJ} />
        <path d={`M${lean - 6},${shY + 6} L${lean - 6},${hipY + 10}`} stroke={dJ} strokeWidth={3} />
        </g>}
        {st.topKind === "hoodie" && <g>
          <path d={`M${-70 + lean},${hipY - 120} L${70 + lean},${hipY - 120} L${84 + lean},${hipY - 20} L${-84 + lean},${hipY - 20}Z`} fill={dJ} opacity={0.45} />
          <path d={`M${-70 + lean},${hipY - 120} L${70 + lean},${hipY - 120}`} stroke={lJ} strokeWidth={3} opacity={0.6} />
          <path d={`M${-16 + lean},${shY + 2} L${-20 + lean},${shY + 130} M${16 + lean},${shY + 2} L${20 + lean},${shY + 126}`} stroke="#eee6d8" strokeWidth={5} strokeLinecap="round" />
          <rect x={-120} y={hipY - 10} width={240} height={30} fill={dJ} opacity={0.6} />
          <path d={`M${-50 + lean},${shY + 2} Q${lean},${shY + 40} ${50 + lean},${shY + 2}`} stroke={dJ} strokeWidth={10} fill="none" />
        </g>}
        {st.topKind === "varsity" && <g>
          <path d={`M${-42 + lean},${shY - 14} L${-36 + lean},${hipY + 10} L${36 + lean},${hipY + 10} L${42 + lean},${shY - 14}Z`} fill="#121216" />
          <path d={`M${-30 + lean},${shY - 10} Q${lean},${shY + 22} ${30 + lean},${shY - 10}`} stroke="#2c2c32" strokeWidth={7} fill="none" />
          {[-1, 1].map((sd) => <path key={sd} d={`M${sd * 42 + lean},${shY - 14} L${sd * 36 + lean},${hipY + 10}`} stroke={dJ} strokeWidth={5} opacity={0.6} />)}
          {[0, 1, 2, 3].map((i) => <g key={i}><circle cx={-48 + lean} cy={shY + 50 + i * 66} r={7} fill="#d8d2c4" stroke="#8a8478" strokeWidth={2} /><circle cx={-49 + lean} cy={shY + 48 + i * 66} r={2.5} fill="#fff" /></g>)}
          {[-1, 1].map((sd) => <g key={sd}>
            <path d={`M${sd * 92 + lean},${shY - 4} Q${sd * 52 + lean},${shY - 30} ${sd * 44 + lean},${shY + 40}`} stroke="#18181c" strokeWidth={18} fill="none" />
            <path d={`M${sd * 90 + lean},${shY + 4} Q${sd * 58 + lean},${shY - 18} ${sd * 52 + lean},${shY + 40}`} stroke="#e8e2d4" strokeWidth={3} fill="none" opacity={0.8} />
          </g>)}
          <text x={-128 + lean} y={hipY - 60} fontFamily="Playfair" fontStyle="italic" fontWeight="bold" fontSize={50} fill="#18181c" transform={`rotate(-14 ${-128 + lean} ${hipY - 60})`}>club</text>
          <text x={46 + lean} y={hipY - 74} fontFamily="Playfair" fontStyle="italic" fontWeight="bold" fontSize={48} fill="#18181c" transform={`rotate(-12 ${46 + lean} ${hipY - 74})`}>Ltd</text>
          <ellipse cx={74 + lean} cy={shY + 74} rx={30} ry={17} fill="#18181c" stroke="#d8d0c0" strokeWidth={2.5} />
          <text x={74 + lean} y={shY + 80} textAnchor="middle" fontFamily="Anton" fontSize={15} fill="#f4efe4">CLUB</text>
          <rect x={-150} y={hipY - 18} width={300} height={28} fill="#18181c" />
          {[0, 1].map((i) => <rect key={i} x={-150} y={hipY - 12 + i * 10} width={300} height={3} fill="#e8e2d4" opacity={0.7} />)}
          {/* stoffolder */}
          <path d={`M${-90 + lean},${shY + 120} q30,40 10,90 M${92 + lean},${shY + 140} q-24,30 -6,80`} stroke={dJ} strokeWidth={4} fill="none" opacity={0.25} />
        </g>}
        {st.topKind === "longsleeve" && <g>
          <path d={`M${-36 + lean},${shY - 12} Q${lean},${shY + 26} ${36 + lean},${shY - 12}`} stroke={hexMix(st.top, -0.2)} strokeWidth={9} fill="none" />
          <path d={`M${-34 + lean},${shY - 14} Q${lean},${shY + 18} ${34 + lean},${shY - 14} Q${lean},${shY + 8} ${-34 + lean},${shY - 14}Z`} fill={skin} />
          {[-1, 1].map((sd) => <path key={sd} d={`M${sd * 84 + lean},${shY + 130} Q${sd * 40 + lean},${shY + 150} ${sd * 6 + lean},${shY + 112}`} stroke={dJ} strokeWidth={4} fill="none" opacity={0.12} />)}
          <path d={`M${lean},${shY + 150} L${lean},${hipY - 30} M${-40 + lean},${shY + 230} q40,10 80,0 M${-36 + lean},${shY + 280} q36,8 72,0`} stroke={dJ} strokeWidth={3} fill="none" opacity={0.07} />
          <circle cx={62 + lean} cy={shY + 66} r={10} fill="none" stroke={dJ} strokeWidth={2.5} opacity={0.5} />
          <path d={`M${56 + lean},${shY + 66} l6,-6 l6,6 l-6,6Z`} fill={dJ} opacity={0.45} />
          <rect x={-150} y={hipY - 12} width={300} height={22} fill={dJ} opacity={0.2} />
        </g>}
        {st.chain === "tag" && <g>
          <path d={`M${-34 + lean},${shY - 8} Q${lean},${shY + 120} ${34 + lean},${shY - 8}`} stroke="url(#gGold)" strokeWidth={5} fill="none" strokeDasharray="5 2" />
          <rect x={lean - 9} y={shY + 56} width={18} height={34} rx={3} fill="url(#gGold)" stroke="#8a6a20" strokeWidth={1.5} />
          <rect x={lean - 4} y={shY + 62} width={4} height={20} fill="#fff6d8" opacity={0.7} />
        </g>}
        {st.chain === "coin" && <g>
          <path d={`M${-30 + lean},${shY - 10} Q${lean},${shY + 160} ${30 + lean},${shY - 10}`} stroke="url(#gGold)" strokeWidth={4} fill="none" strokeDasharray="4 2" />
          <circle cx={lean} cy={shY + 92} r={15} fill="url(#gGold)" stroke="#8a6a20" strokeWidth={2} />
          <circle cx={lean} cy={shY + 92} r={9} fill="none" stroke="#8a6a20" strokeWidth={1.5} />
          <circle cx={lean - 5} cy={shY + 87} r={3} fill="#fff6d8" opacity={0.8} />
        </g>}
        {st.topKind === "tee" && <g>
          <path d={`M${-34 + lean},${shY - 10} Q${lean},${shY + 24} ${34 + lean},${shY - 10}`} stroke={dJ} strokeWidth={8} fill="none" />
          {st.print && <text x={lean} y={shY + 140} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#f4f1ea" opacity={0.9}>{st.print}</text>}
          {!st.hair && <path d={`M${-30 + lean},${shY - 8} Q${lean},${shY + 70} ${30 + lean},${shY - 8}`} stroke="url(#gGold)" strokeWidth={7} fill="none" strokeDasharray="7 3" />}
          {st.hair && <path d={`M${-80 + lean},${shY + 60} q20,60 0,140 M${82 + lean},${shY + 70} q-18,50 0,120`} stroke={dJ} strokeWidth={4} fill="none" opacity={0.5} />}
        </g>}
        {glow > 0 && <g>
          <circle cx={lean - 26} cy={shY + 110} r={160} fill="url(#rRed)" opacity={glow} />
          <path transform={`translate(${lean - 26},${shY + 104}) scale(${1 + Math.sin(t * 9) * 0.08})`} d="M0,26 C-40,-6 -40,-40 -18,-40 C-6,-40 0,-30 0,-24 C0,-30 6,-40 18,-40 C40,-40 40,-6 0,26Z" fill="#ffd0d4" opacity={glow} />
        </g>}
        {/* lys fra venstre / mørk højre side */}
        <rect x={-140} y={shY - 40} width={280} height={hipY - shY + 80} fill="url(#gShadeR)" />
      </g>
      <path d={torso} fill="none" stroke={rim} strokeWidth={4} opacity={0.35} transform="translate(-3,0)" />
      {st.hair ? (
        <g transform={`translate(${hx},${hy})`}>
          <DetailHead st={st} cid={cid} smile={smile} squint={squint} look={look} blink={(t * 0.37) % 1 < 0.025 ? 1 : 0} turn={turn} />
        </g>
      ) : (<g>
      {/* hoved */}
      <ellipse cx={hx - 55} cy={hy - 4} rx={11} ry={20} fill={dSkin} />
      <ellipse cx={hx + 55} cy={hy - 4} rx={11} ry={20} fill={dSkin} />
      <path d={face} fill={`url(#${cid}-skin)`} />
      <g clipPath={`url(#${cid}-face)`}>
        {/* kæbe-skygge og kindben */}
        <ellipse cx={hx + 40} cy={hy + 10} rx={30} ry={70} fill="#000" opacity={0.18} filter="url(#fBlur6)" />
        <ellipse cx={fx - 26} cy={hy + 8} rx={16} ry={10} fill={lSkin} opacity={0.35} filter="url(#fBlur2)" />
        {/* skæg */}
        {st.beard !== false && <path d={`M${hx - 56},${hy + 2} C${hx - 50},${hy + 50} ${hx - 26},${hy + 80} ${hx},${hy + 82} C${hx + 26},${hy + 80} ${hx + 50},${hy + 50} ${hx + 56},${hy + 2} C${hx + 46},${hy + 30} ${hx + 30},${hy + 36} ${fx + 18},${hy + 34} C${fx + 8},${hy + 26} ${fx - 8},${hy + 26} ${fx - 18},${hy + 34} C${hx - 30},${hy + 36} ${hx - 46},${hy + 30} ${hx - 56},${hy + 2}Z`} fill="#140d09" opacity={0.88} />}
        <path d={`M${fx - 22},${hy + 24} Q${fx},${hy + 18} ${fx + 22},${hy + 24}`} stroke="#140d09" strokeWidth={8} fill="none" strokeLinecap="round" />
      </g>
      {/* hår: kort fade */}
      <path d={`M${hx - 56},${hy - 24} C${hx - 60},${hy - 86} ${hx - 26},${hy - 98} ${hx + 4},${hy - 98} C${hx + 36},${hy - 98} ${hx + 60},${hy - 82} ${hx + 56},${hy - 24} C${hx + 50},${hy - 50} ${hx + 40},${hy - 64} ${hx + 6},${hy - 68} C${hx - 30},${hy - 66} ${hx - 48},${hy - 50} ${hx - 56},${hy - 24}Z`} fill="#0f0a07" />
      <path d={`M${hx - 30},${hy - 88} Q${hx},${hy - 96} ${hx + 32},${hy - 86}`} stroke="#3a2a20" strokeWidth={3} fill="none" opacity={0.6} />
      {st.hat === "cap" && <g>
        <path d={`M${hx - 60},${hy - 30} C${hx - 62},${hy - 100} ${hx + 58},${hy - 104} ${hx + 60},${hy - 30} L${hx + 60},${hy - 24} L${hx - 60},${hy - 24}Z`} fill={st.hatC ?? "#14161e"} />
        <path d={`M${hx - 66},${hy - 30} Q${fx},${hy - 44} ${hx + 66},${hy - 30} L${hx + 70},${hy - 18} Q${fx},${hy - 30} ${hx - 70},${hy - 18}Z`} fill={hexMix(st.hatC ?? "#14161e", -0.4)} />
        <circle cx={hx} cy={hy - 96} r={6} fill={hexMix(st.hatC ?? "#14161e", 0.3)} />
        <path d={`M${hx - 40},${hy - 80} Q${hx},${hy - 98} ${hx + 40},${hy - 80}`} stroke="#fff" strokeWidth={3} fill="none" opacity={0.25} />
      </g>}
      {st.hat === "beanie" && <g>
        <path d={`M${hx - 60},${hy - 26} C${hx - 64},${hy - 120} ${hx + 64},${hy - 120} ${hx + 60},${hy - 26}Z`} fill={st.hatC ?? "#6a1a1a"} />
        <rect x={hx - 62} y={hy - 46} width={124} height={26} rx={8} fill={hexMix(st.hatC ?? "#6a1a1a", -0.3)} />
        {Array.from({ length: 9 }).map((_, i) => <path key={i} d={`M${hx - 52 + i * 13},${hy - 46} L${hx - 52 + i * 13},${hy - 20}`} stroke={hexMix(st.hatC ?? "#6a1a1a", -0.5)} strokeWidth={3} />)}
      </g>}
      {/* bryn */}
      <path d={`M${fx - 40},${hy - 34 + squint * 4} Q${fx - 24},${hy - 42} ${fx - 8},${hy - 34 + squint * 6}`} stroke="#0f0a07" strokeWidth={7} fill="none" strokeLinecap="round" />
      <path d={`M${fx + 8},${hy - 34 + squint * 6} Q${fx + 24},${hy - 42} ${fx + 40},${hy - 34 + squint * 4}`} stroke="#0f0a07" strokeWidth={7} fill="none" strokeLinecap="round" />
      <Eyes y={hy - 14} dx={fx} sp={23} w={13} iris="#3a2212" lash={false} squint={squint} look={look} blink={(t * 0.37) % 1 < 0.025 ? 1 : 0} />
      {/* næse */}
      <path d={`M${fx + 4},${hy - 10} C${fx + 8},${hy + 6} ${fx + 14},${hy + 12} ${fx + 10},${hy + 16}`} stroke={dSkin} strokeWidth={3.5} fill="none" />
      <ellipse cx={fx} cy={hy + 16} rx={14} ry={7} fill={dSkin} opacity={0.55} />
      <ellipse cx={fx - 3} cy={hy + 10} rx={6} ry={5} fill={lSkin} opacity={0.5} />
      {/* mund */}
      <path d={`M${fx - 18},${hy + 38 - smile * 4} Q${fx},${hy + 40 + smile * 8} ${fx + 18},${hy + 38 - smile * 4}`} stroke="#3a1610" strokeWidth={4} fill={smile > 0.5 ? "#f2ede4" : "none"} />
      <path d={`M${fx - 12},${hy + 44 + smile * 3} Q${fx},${hy + 50 + smile * 4} ${fx + 12},${hy + 44 + smile * 3}`} stroke="#6a3426" strokeWidth={4} fill="none" opacity={0.7} />
      </g>)}
      {/* højre arm foran */}
      <Arm st={st} a={shR} b={elR} c={hR} />
      {st.topKind !== "tee" && <path d={capsule(elR, hR, 6, 5)} fill={lJ} opacity={0.25} transform="translate(-10,0)" />}
      <Hand p={hR} skin={skin} r={pose === "stop" ? 30 : 21} open={pose === "stop" || pose === "offer"} rot={pose === "stop" ? -8 : 0} />
      {holdR && <g transform={`translate(${hR[0]},${hR[1]})`}>{holdR}</g>}
      {/* ur på håndled */}
      {!st.hair && <rect x={hL[0] - 14} y={hL[1] - 34} width={28} height={10} rx={3} fill="url(#gGold)" />}
    </g>
  );
};

// ---------------------------------------------------------------- HENDE
export type WomanPose = "stand" | "camera" | "wave" | "lead" | "hold" | "dance" | "look" | "jump" | "up";
export const Woman: React.FC<{
  id: string;
  x: number;
  y: number;
  s?: number;
  pose?: WomanPose;
  t?: number;
  k?: number;
  turn?: number;
  smile?: number;
  look?: number;
  handTo?: P; // lokal position for venstre hånd (fx i hans hånd)
  flash?: number; // blitz på kameraet
  hairWind?: number;
  rim?: string;
  flip?: boolean;
  dressC?: string;
  skinC?: string;
  hold?: React.ReactNode;
}> = ({ id, x, y, s = 1, pose = "stand", t = 0, k = 1, turn = 0, smile = 0.6, look = 0, handTo, flash = 0, hairWind = 0, rim = "#ffd29a", flip = false, dressC = "#a3182c", skinC = "#c48d66", hold }) => {
  const skin = skinC, dSkin = hexMix(skin, -0.3), lSkin = hexMix(skin, 0.25);
  const dress = dressC, dD = hexMix(dressC, -0.55), lD = hexMix(dressC, 0.4);
  const sway = pose === "dance" ? Math.sin(t * 3.1 + 1) * 12 : Math.sin(t * 1.3) * 3;
  const breath = Math.sin(t * 1.9) * 2;
  const shY = -760 + breath;
  const hipY = -520;
  const lean = sway * 0.6;
  const hx = lean * 1.4 + turn * 4, hy = shY - 108;
  const shL: P = [-68 + lean, shY + 8], shR: P = [68 + lean, shY + 8];
  let hL: P = [-86, hipY + 40], hR: P = [86, hipY + 40];
  const camAt: P = [lean + 10, shY + 120];
  if (pose === "camera") { hL = [camAt[0] - 52, camAt[1] + 18]; hR = [camAt[0] + 58, camAt[1] + 14]; }
  if (pose === "wave") { hR = [150 + Math.sin(t * 14) * 26, shY - 150]; hL = [camAt[0] - 52, camAt[1] + 18]; }
  if (pose === "lead") hL = [-200 - k * 40, shY + 90];
  if (pose === "hold") hL = [-150, hipY + 10];
  if (pose === "jump") { hL = [-150, shY - 200]; hR = [150, shY - 200]; }
  if (pose === "up") hR = [110, shY - 230];
  if (pose === "dance") { hR = [120 + Math.sin(t * 3.1) * 15, shY + 150]; hL = [-120, shY + 150 + Math.cos(t * 3.1) * 15]; }
  if (handTo) hL = handTo;
  const elL = elbowOf(shL, hL, 150, 1);
  const elR = elbowOf(shR, hR, 150, -1);
  const face = `M${hx - 46},${hy - 10} C${hx - 48},${hy - 64} ${hx - 26},${hy - 80} ${hx},${hy - 80} C${hx + 26},${hy - 80} ${hx + 48},${hy - 64} ${hx + 46},${hy - 10} C${hx + 44},${hy + 26} ${hx + 26},${hy + 58} ${hx},${hy + 64} C${hx - 26},${hy + 58} ${hx - 44},${hy + 26} ${hx - 46},${hy - 10}Z`;
  const fx = hx + turn * 14;
  const cid = `wom-${id}`;
  const wind = hairWind + Math.sin(t * 2.2) * 0.15;
  // hår: krøller som lag af cirkler
  const curls: [number, number, number][] = [];
  for (let i = 0; i < 34; i++) {
    const a = (i / 34) * Math.PI * 2;
    const rr = 92 + ((i * 37) % 11) * 2;
    const cy = hy - 6 + Math.sin(a) * rr * 1.05 + (Math.sin(a) > 0.2 ? Math.sin(a) * 120 : 0);
    curls.push([hx + Math.cos(a) * rr * 1.08 + wind * 30 * Math.max(0, Math.sin(a)), cy, 34 + ((i * 13) % 7) * 2]);
  }
  const skirt = `M${-56 + lean},${hipY - 30} C${-70 + lean},${hipY + 60} ${-100},${hipY + 160} ${-108 + sway},${-300} Q${sway * 0.5},${-282} ${108 + sway},${-300} C${100},${hipY + 160} ${70 + lean},${hipY + 60} ${56 + lean},${hipY - 30}Z`;
  const bodice = `M${-62 + lean},${shY + 40} C${-40 + lean},${shY + 26} ${40 + lean},${shY + 26} ${62 + lean},${shY + 40} C${60 + lean},${shY + 120} ${48 + lean},${hipY - 60} ${56 + lean},${hipY - 20} L${-56 + lean},${hipY - 20} C${-48 + lean},${hipY - 60} ${-60 + lean},${shY + 120} ${-62 + lean},${shY + 40}Z`;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
      <defs>
        <clipPath id={`${cid}-face`}><path d={face} /></clipPath>
        <clipPath id={`${cid}-dress`}><path d={bodice + skirt} /></clipPath>
        <linearGradient id={`${cid}-skin`} x1="0" y1="0" x2="1" y2="0.2">
          <stop offset="0" stopColor={lSkin} />
          <stop offset="0.5" stopColor={skin} />
          <stop offset="1" stopColor={dSkin} />
        </linearGradient>
        <linearGradient id={`${cid}-satin`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor={lD} />
          <stop offset="0.18" stopColor={dress} />
          <stop offset="0.42" stopColor={dD} />
          <stop offset="0.6" stopColor={dress} />
          <stop offset="0.72" stopColor="#d8354a" />
          <stop offset="1" stopColor={dD} />
        </linearGradient>
      </defs>
      <ellipse cx={0} cy={4} rx={120} ry={20} fill="#000" opacity={0.45} filter="url(#fBlur6)" />
      {/* hår bagved */}
      <g>
        {curls.map(([cx, cy, r], i) => (
          <circle key={i} cx={cx} cy={cy} r={r} fill={i % 3 ? "#1a0f0a" : "#2a1810"} />
        ))}
        <path d={`M${hx - 110},${hy} C${hx - 130},${hy + 120} ${hx - 120 + wind * 20},${hy + 230} ${hx - 80 + wind * 30},${hy + 250} L${hx + 80 + wind * 40},${hy + 250} C${hx + 130 + wind * 30},${hy + 220} ${hx + 130},${hy + 110} ${hx + 110},${hy}Z`} fill="#1a0f0a" />
        {curls.filter((_, i) => i % 4 === 0).map(([cx, cy, r], i) => (
          <path key={i} d={`M${cx - r * 0.5},${cy - r * 0.2} Q${cx},${cy - r * 0.8} ${cx + r * 0.5},${cy - r * 0.2}`} stroke="#6a4028" strokeWidth={4} fill="none" opacity={0.5} />
        ))}
      </g>
      {/* ben */}
      {[-1, 1].map((sd) => (
        <g key={sd}>
          <path d={`M${sd * 30 + sway * 0.6},-330 L${sd * 27},-190 L${sd * 26},-40`} stroke={skin} strokeWidth={40} strokeLinecap="round" strokeLinejoin="round" fill="none" />
          <path d={capsule([sd * 30 + sway * 0.6, -330], [sd * 26, -40], 8, 5)} fill={lSkin} opacity={0.35} transform="translate(-8,0)" />
          {/* hæle */}
          <path d={`M${sd * 26 - 20},-46 L${sd * 26 + 22},-46 L${sd * 26 + 30},-4 L${sd * 26 + 2},-4 L${sd * 26 - 4},-24 L${sd * 26 - 18},-4 L${sd * 26 - 22},-4Z`} fill="#0d0a0b" />
          <path d={`M${sd * 26 - 16},-40 L${sd * 26 + 16},-40`} stroke="#c9a25a" strokeWidth={3} />
        </g>
      ))}
      {/* venstre arm (bag) */}
      <Limb a={shL} b={elL} c={hL} r={[19, 16, 12]} fill={skin} shade={dSkin} light={lSkin} />
      <Hand p={hL} skin={skin} r={15} />
      {/* armbånd */}
      <ellipse cx={hL[0]} cy={hL[1] - 22} rx={14} ry={5} fill="none" stroke="url(#gGold)" strokeWidth={4} />
      {/* hals + skuldre + bryst (hud) */}
      <path d={`M${hx - 18},${hy + 48} L${hx - 20},${shY} L${hx + 20},${shY} L${hx + 18},${hy + 48}Z`} fill={dSkin} />
      <path d={`M${shL[0] - 4},${shY + 14} C${shL[0] + 10},${shY - 8} ${-20 + lean},${shY - 4} ${lean},${shY - 4} C${20 + lean},${shY - 4} ${shR[0] - 10},${shY - 8} ${shR[0] + 4},${shY + 14} L${shR[0] - 4},${shY + 60} L${shL[0] + 4},${shY + 60}Z`} fill={`url(#${cid}-skin)`} />
      <path d={`M${-26 + lean},${shY + 8} Q${lean},${shY + 24} ${26 + lean},${shY + 8}`} stroke={dSkin} strokeWidth={3} fill="none" opacity={0.6} />
      {/* halskæde */}
      <path d={`M${-24 + lean},${shY - 2} Q${lean},${shY + 30} ${24 + lean},${shY - 2}`} stroke="url(#gGold)" strokeWidth={3} fill="none" />
      <circle cx={lean} cy={shY + 22} r={5} fill="#fff6e0" />
      {/* kjole */}
      <path d={skirt} fill={`url(#${cid}-satin)`} />
      <path d={bodice} fill={`url(#${cid}-satin)`} />
      <g clipPath={`url(#${cid}-dress)`}>
        <path d={`M${-30 + lean},${hipY} Q${-50 + sway},${-420} ${-60 + sway},${-300}`} stroke={lD} strokeWidth={10} fill="none" opacity={0.35} />
        <path d={`M${20 + lean},${hipY} Q${30 + sway},${-420} ${40 + sway},${-300}`} stroke={dD} strokeWidth={14} fill="none" opacity={0.5} />
        <path d={`M${-56 + lean},${hipY - 22} Q${lean},${hipY - 8} ${56 + lean},${hipY - 22}`} stroke={dD} strokeWidth={6} fill="none" opacity={0.7} />
      </g>
      {/* stropper */}
      <path d={`M${-44 + lean},${shY + 40} L${-50 + lean},${shY + 4} M${44 + lean},${shY + 40} L${50 + lean},${shY + 4}`} stroke={dress} strokeWidth={5} />
      <path d={bodice} fill="none" stroke={rim} strokeWidth={3} opacity={0.3} transform="translate(-2,0)" />
      {/* ansigt */}
      <path d={face} fill={`url(#${cid}-skin)`} />
      <g clipPath={`url(#${cid}-face)`}>
        <ellipse cx={hx + 36} cy={hy + 10} rx={24} ry={60} fill="#000" opacity={0.14} filter="url(#fBlur6)" />
        <ellipse cx={fx - 24} cy={hy + 14} rx={14} ry={9} fill="#e0707a" opacity={0.28} filter="url(#fBlur2)" />
        <ellipse cx={fx + 24} cy={hy + 14} rx={14} ry={9} fill="#e0707a" opacity={0.22} filter="url(#fBlur2)" />
        <ellipse cx={fx - 22} cy={hy + 4} rx={10} ry={6} fill="#fff" opacity={0.18} filter="url(#fBlur2)" />
      </g>
      {/* forreste hår (pandehår/lokker der rammer ansigtet) */}
      <path d={`M${hx - 50},${hy + 30} C${hx - 58},${hy - 40} ${hx - 40},${hy - 92} ${hx + 6},${hy - 90} C${hx + 50},${hy - 90} ${hx + 60},${hy - 40} ${hx + 50},${hy + 30} C${hx + 44},${hy - 20} ${hx + 30},${hy - 56} ${hx + 4},${hy - 62} C${hx - 24},${hy - 58} ${hx - 42},${hy - 24} ${hx - 50},${hy + 30}Z`} fill="#1c100b" />
      <path d={`M${hx - 24},${hy - 78} Q${hx + 10},${hy - 90} ${hx + 36},${hy - 70}`} stroke="#7a4a2a" strokeWidth={4} fill="none" opacity={0.6} />
      {/* bryn */}
      <path d={`M${fx - 36},${hy - 28} Q${fx - 22},${hy - 38} ${fx - 8},${hy - 30}`} stroke="#1a0f0a" strokeWidth={4.5} fill="none" strokeLinecap="round" />
      <path d={`M${fx + 8},${hy - 30} Q${fx + 22},${hy - 38} ${fx + 36},${hy - 28}`} stroke="#1a0f0a" strokeWidth={4.5} fill="none" strokeLinecap="round" />
      <Eyes y={hy - 10} dx={fx} sp={21} w={12} iris="#5a3418" lash={true} squint={0} look={look} blink={(t * 0.31 + 0.5) % 1 < 0.025 ? 1 : 0} />
      {/* næse */}
      <path d={`M${fx + 3},${hy - 4} C${fx + 6},${hy + 8} ${fx + 9},${hy + 12} ${fx + 6},${hy + 15}`} stroke={dSkin} strokeWidth={2.5} fill="none" />
      <ellipse cx={fx} cy={hy + 15} rx={10} ry={5} fill={dSkin} opacity={0.45} />
      {/* læber (glossy) – glans på underlæben, inden for læben */}
      {(() => {
        const my = hy + 33, w = 17 + smile * 3, up = smile * 5;
        return (
          <g>
            <path d={`M${fx - w},${my - up} C${fx - 8},${my - 10} ${fx - 3},${my - 7} ${fx},${my - 5} C${fx + 3},${my - 7} ${fx + 8},${my - 10} ${fx + w},${my - up} C${fx + 8},${my - 1} ${fx - 8},${my - 1} ${fx - w},${my - up}Z`} fill="#a8263a" />
            {smile > 0.45 && <path d={`M${fx - w + 4},${my - up + 1} C${fx - 6},${my + 1} ${fx + 6},${my + 1} ${fx + w - 4},${my - up + 1} C${fx + 6},${my + 6} ${fx - 6},${my + 6} ${fx - w + 4},${my - up + 1}Z`} fill="#f5efe6" />}
            <path d={`M${fx - w},${my - up} C${fx - 8},${my + 14} ${fx + 8},${my + 14} ${fx + w},${my - up} C${fx + 8},${my + 4} ${fx - 8},${my + 4} ${fx - w},${my - up}Z`} fill="#c2304a" />
            <ellipse cx={fx - 2} cy={my + 6} rx={6} ry={2.2} fill="#fff" opacity={0.7} />
          </g>
        );
      })()}
      {/* creoler */}
      <circle cx={hx - 47} cy={hy + 26} r={15} fill="none" stroke="url(#gGold)" strokeWidth={4} />
      <circle cx={hx + 47} cy={hy + 26} r={15} fill="none" stroke="url(#gGold)" strokeWidth={4} />
      <circle cx={hx - 54} cy={hy + 18} r={2.5} fill="#fff" />
      {/* kamera foran brystet */}
      {(pose === "camera" || pose === "wave") && (
        <g transform={`translate(${camAt[0]},${camAt[1]})`}>
          <rect x={-70} y={-34} width={140} height={78} rx={10} fill="#121214" />
          <rect x={-70} y={-34} width={140} height={22} rx={8} fill="url(#gChrome)" />
          <rect x={-58} y={-58} width={44} height={26} rx={4} fill="#1d1d22" />
          <rect x={-54} y={-55} width={36} height={18} rx={3} fill={flash > 0.05 ? "#fffef8" : "#cfd6e6"} />
          {flash > 0.02 && <circle cx={-36} cy={-46} r={160 * flash} fill="url(#rHot)" opacity={flash} />}
          <circle cx={10} cy={8} r={30} fill="#0a0a0c" stroke="url(#gChrome)" strokeWidth={5} />
          <circle cx={10} cy={8} r={18} fill="#1a2440" />
          <circle cx={3} cy={1} r={6} fill="#bcd0ff" opacity={0.7} />
          <rect x={44} y={-28} width={16} height={8} rx={3} fill="#c8202e" />
          <path d={`M-70,-4 L-70,34`} stroke="#000" strokeWidth={3} />
        </g>
      )}
      {/* højre arm (foran) */}
      <Limb a={shR} b={elR} c={hR} r={[19, 16, 12]} fill={skin} shade={dSkin} light={lSkin} />
      <Hand p={hR} skin={skin} r={15} open={pose === "wave"} />
      {hold && <g transform={`translate(${hR[0]},${hR[1]})`}>{hold}</g>}
      {(pose === "camera" || pose === "wave") && <Hand p={hL} skin={skin} r={15} />}
      {/* ringe/neglelak-glimt */}
      <circle cx={hR[0] - 4} cy={hR[1] - 6} r={3} fill="#ffe7a8" />
    </g>
  );
};
