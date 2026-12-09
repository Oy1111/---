import React from "react";
import { clamp } from "../lib";

/**
 * Benny Jamz som tegnet karakter, tegnet efter brugerens foto.
 * Forfra fra livet og op. Krop-koordinater: origo ≈ midt i ansigtet; hovedet tegnes i hoved-koordinater
 * (translate(0,-14) scale(1.2)). Navy fitted cap med NY-broderi og lyserød underside, lange locs,
 * smilende øjne, bredt smil, spidst hageskæg, denim-lynlåsjakke, hvid T-shirt, sølvkæde, stål-ur.
 * capTip 0..1: venstre hånd op og tager fat i skyggen (uret synligt). wave 0..1: højre hånd gestikulerer (ring).
 */
export type HeroState = {
  t: number;
  talk: number;
  blink: number;
  look: number;
  smile: number;
  dawn: number;
  breath: number;
  tilt: number;
  capTip?: number;
  wave?: number;
};

const SKIN = "#b47a52";
const SKIN_L = "#e3ae84";

export const HeroDefs: React.FC = () => (
  <defs>
    <radialGradient id="hSkin" cx="0.6" cy="0.5" r="0.75">
      <stop offset="0" stopColor="#dca37a" />
      <stop offset="0.5" stopColor={SKIN} />
      <stop offset="1" stopColor="#5e3721" />
    </radialGradient>
    <linearGradient id="hSkinArm" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#7a4a2e" />
      <stop offset="0.5" stopColor="#c58b62" />
      <stop offset="1" stopColor="#8a5536" />
    </linearGradient>
    <linearGradient id="hNeck" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#4a2b1a" />
      <stop offset="0.6" stopColor="#93603f" />
      <stop offset="1" stopColor="#a56d4a" />
    </linearGradient>
    <linearGradient id="hJacket" x1="0" y1="0" x2="1" y2="0.3">
      <stop offset="0" stopColor="#152a46" />
      <stop offset="0.3" stopColor="#274a76" />
      <stop offset="0.65" stopColor="#30578a" />
      <stop offset="1" stopColor="#162b46" />
    </linearGradient>
    <linearGradient id="hSleeve" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#14263f" />
      <stop offset="0.45" stopColor="#3a6398" />
      <stop offset="1" stopColor="#1a3253" />
    </linearGradient>
    <pattern id="hTwill" patternUnits="userSpaceOnUse" width={7} height={7} patternTransform="rotate(35)">
      <rect width={2.5} height={7} fill="#9fc0e8" opacity={0.1} />
    </pattern>
    <linearGradient id="hQuilt" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#5a7aa8" stopOpacity="0.35" />
      <stop offset="0.35" stopColor="#151720" stopOpacity="0" />
      <stop offset="1" stopColor="#000" stopOpacity="0.7" />
    </linearGradient>
    <linearGradient id="hTee" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#f2f0ea" />
      <stop offset="1" stopColor="#a9a59e" />
    </linearGradient>
    <radialGradient id="hIris" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#120804" />
      <stop offset="0.45" stopColor="#3a1f0e" />
      <stop offset="0.85" stopColor="#6e4424" />
      <stop offset="1" stopColor="#1a0d06" />
    </radialGradient>
    <linearGradient id="hCap" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#2a3756" />
      <stop offset="0.45" stopColor="#131a2d" />
      <stop offset="1" stopColor="#070a12" />
    </linearGradient>
    <linearGradient id="hBrimUnder" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#9c7c76" />
      <stop offset="0.6" stopColor="#d9b5a8" />
      <stop offset="1" stopColor="#f0d2c6" />
    </linearGradient>
    <linearGradient id="hSilver" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ffffff" />
      <stop offset="0.4" stopColor="#c9cfdb" />
      <stop offset="0.75" stopColor="#5f6778" />
      <stop offset="1" stopColor="#e8ecf4" />
    </linearGradient>
    <filter id="hSoft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="9" />
    </filter>
    <filter id="hSoft3" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" />
    </filter>
    <filter id="hSoft1" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="1.2" />
    </filter>
    <filter id="hSoft20" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="22" />
    </filter>
    <clipPath id="hHeadClip">
      <path d={HEAD} />
    </clipPath>
    <clipPath id="hBodyClip">
      <path d={BODY} />
    </clipPath>
    <clipPath id="hCapClip">
      <path d={CROWN} />
    </clipPath>
  </defs>
);

const HEAD = "M-90,-46 C-92,-120 -52,-152 0,-152 C52,-152 92,-120 90,-46 C89,14 80,64 56,98 C38,124 -38,124 -56,98 C-80,64 -89,14 -90,-46Z";
const BODY =
  "M-90,168 C-150,176 -222,196 -270,236 C-320,276 -342,350 -352,450 L-374,980 L374,980 L352,450 C342,350 320,276 270,236 C222,196 150,176 90,168Z";
const CROWN = "M-106,-82 C-110,-150 -70,-206 0,-208 C70,-206 110,-150 106,-82 C66,-96 -66,-96 -106,-82Z";

/* ---------- locs ---------- */
type Loc = { x0: number; y0: number; x1: number; y1: number; bend: number; w: number };
const mkLocs = (front: boolean): Loc[] => {
  const out: Loc[] = [];
  let sd = front ? 11 : 29;
  const r = () => {
    sd = (sd * 9301 + 49297) % 233280;
    return sd / 233280;
  };
  for (const side of [-1, 1]) {
    const n = front ? 7 : 6;
    for (let i = 0; i < n; i++) {
      if (front) {
        out.push({
          x0: side * (104 + i * 7 + r() * 5),
          y0: -96 + i * 13,
          x1: side * (112 + i * 17 + r() * 16),
          y1: 330 + r() * 230 - i * 6,
          bend: side * (30 + r() * 30),
          w: 24 + r() * 8,
        });
      } else {
        out.push({ x0: side * (54 + i * 12), y0: -150, x1: side * (150 + i * 22 + r() * 20), y1: 200 + i * 16 + r() * 40, bend: side * 50, w: 26 });
      }
    }
  }
  return out;
};
const FRONT_LOCS = mkLocs(true);
const BACK_LOCS = mkLocs(false);

const bez = (a: number, c: number, b: number, u: number) => (1 - u) * (1 - u) * a + 2 * (1 - u) * u * c + u * u * b;

const Locs: React.FC<{ t: number; front: boolean }> = ({ t, front }) => {
  const L = front ? FRONT_LOCS : BACK_LOCS;
  return (
    <g>
      {L.map((l, i) => {
        const sw = Math.sin(t * 1.6 + i * 0.7) * 7;
        const cx = (l.x0 + l.x1) / 2 + l.bend;
        const cy = (l.y0 + l.y1) / 2 - 30;
        const x1 = l.x1 + sw;
        const d = `M${l.x0},${l.y0} Q${cx},${cy} ${x1},${l.y1}`;
        if (!front) return <path key={i} d={d} stroke="#120a05" strokeWidth={l.w} fill="none" strokeLinecap="round" />;
        const N = 22;
        const beads = Array.from({ length: N }).map((_, j) => {
          const u = j / (N - 1);
          const x = bez(l.x0, cx, x1, u), y = bez(l.y0, cy, l.y1, u);
          const u2 = Math.min(1, u + 0.02);
          const dx = bez(l.x0, cx, x1, u2) - x, dy = bez(l.y0, cy, l.y1, u2) - y;
          const a = (Math.atan2(dy, dx) * 180) / Math.PI;
          const w = l.w * (0.92 + 0.12 * Math.sin(j * 2.3 + i)) * (u > 0.9 ? 0.85 : 1);
          return { x, y, a, w, u };
        });
        const tipCol = i % 2 ? "#3e2716" : "#352112";
        return (
          <g key={i}>
            <path d={d} stroke="#000" strokeWidth={l.w + 8} fill="none" opacity={0.28} strokeLinecap="round" transform="translate(4,8)" filter="url(#hSoft3)" />
            <path d={d} stroke="#1a0f08" strokeWidth={l.w} fill="none" strokeLinecap="round" />
            {beads.map((b, j) => (
              <g key={j} transform={`translate(${b.x},${b.y}) rotate(${b.a})`}>
                <ellipse rx={l.w * 0.62} ry={b.w / 2} fill={b.u > 0.82 ? tipCol : j % 2 ? "#24160c" : "#2e1c0f"} />
                <ellipse cx={-2} cy={-b.w * 0.18 * Math.sign(l.x0)} rx={l.w * 0.4} ry={b.w * 0.16} fill={b.u > 0.82 ? "#6a4a30" : "#5a3d26"} opacity={0.55} />
                <path d={`M${-l.w * 0.55},${-b.w * 0.42} q${l.w * 0.4},${b.w * 0.3} ${l.w * 0.2},${b.w * 0.84}`} stroke="#0e0804" strokeWidth={1.6} fill="none" opacity={0.6} />
              </g>
            ))}
          </g>
        );
      })}
    </g>
  );
};

/* ---------- hænder/arme (krop-koordinater) ---------- */
type P2 = [number, number];
const Seg: React.FC<{ a: P2; b: P2; r: number; fill: string; stroke?: string }> = ({ a, b, r, fill, stroke }) => (
  <g>
    {stroke && <path d={`M${a[0]},${a[1]} L${b[0]},${b[1]}`} stroke={stroke} strokeWidth={r * 2 + 8} strokeLinecap="round" />}
    <path d={`M${a[0]},${a[1]} L${b[0]},${b[1]}`} stroke={fill} strokeWidth={r * 2} strokeLinecap="round" />
  </g>
);

/** Venstre arm (billedets venstre) op til cap'ens skygge – stål-ur på håndleddet, fingre over skyggen */
const CapArm: React.FC<{ k: number; t: number }> = ({ k }) => {
  if (k <= 0) return null;
  const off = (1 - k) * 800;
  const sh: P2 = [-290, 360 + off];
  const el: P2 = [-430, 150 + off];
  const wr: P2 = [-250, -70 + off];
  const ux = wr[0] - el[0], uy = wr[1] - el[1];
  const ang = (Math.atan2(uy, ux) * 180) / Math.PI;
  return (
    <g>
      <Seg a={sh} b={el} r={88} fill="#1e3a60" stroke="#0e1b2e" />
      <Seg a={el} b={wr} r={70} fill="#2b4f7e" stroke="#0e1b2e" />
      <path d={`M${el[0]},${el[1]} L${wr[0]},${wr[1]}`} stroke="#5a84ba" strokeWidth={26} strokeLinecap="round" opacity={0.35} transform="translate(12,10)" />
      {[0.25, 0.45, 0.65].map((u) => (
        <path key={u} d={`M${el[0] + ux * u - 50},${el[1] + uy * u - 20} q40,30 90,20`} stroke="#0e1b2e" strokeWidth={5} fill="none" opacity={0.55} />
      ))}
      {/* manchet */}
      <g transform={`translate(${el[0] + ux * 0.86},${el[1] + uy * 0.86}) rotate(${ang})`}>
        <rect x={-30} y={-74} width={60} height={148} rx={20} fill="#24456f" stroke="#0e1b2e" strokeWidth={5} />
        <path d="M-20,-66 L-20,66" stroke="#d0934e" strokeWidth={2.2} strokeDasharray="6 5" />
        <circle cx={6} cy={50} r={11} fill="url(#gRose)" stroke="#5a3418" strokeWidth={2} />
      </g>
      {/* håndled med stål-ur */}
      <g transform={`translate(${wr[0] + 22},${wr[1] - 30}) rotate(${ang})`}>
        <rect x={-30} y={-44} width={70} height={88} rx={30} fill="url(#hSkinArm)" />
        <rect x={-26} y={-48} width={40} height={96} rx={10} fill="url(#hSilver)" stroke="#3e4452" strokeWidth={2} />
        {[-36, -24, -12, 0, 12, 24, 36].map((y) => (
          <line key={y} x1={-26} y1={y} x2={14} y2={y} stroke="#4a5060" strokeWidth={1.6} />
        ))}
        <line x1={-12} y1={-48} x2={-12} y2={48} stroke="#4a5060" strokeWidth={1.2} />
        <line x1={2} y1={-48} x2={2} y2={48} stroke="#4a5060" strokeWidth={1.2} />
        <path d="M-22,-30 L-22,30" stroke="#fff" strokeWidth={3} opacity={0.6} />
      </g>
      {/* hånd: håndryg mod os, fingrene lagt hen over skyggen */}
      <g transform={`translate(${wr[0] + 70},${wr[1] - 70}) rotate(-38)`}>
        <path d="M-40,40 C-52,10 -44,-24 -14,-34 L38,-38 C56,-34 62,-14 56,6 C50,32 30,54 -2,62 C-22,64 -36,58 -40,40Z" fill="url(#hSkinArm)" />
        <path d="M-20,-20 l2,40 M0,-24 l2,44 M20,-26 l2,40" stroke="#8a5536" strokeWidth={2.4} opacity={0.5} />
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={`translate(${-22 + i * 21},-36) rotate(${-8 + i * 7})`}>
            <rect x={-10} y={-34} width={20} height={42} rx={10} fill={i % 2 ? "#b77d55" : "#c48a62"} />
            <path d="M-6,-14 q6,4 12,0" stroke="#6e4329" strokeWidth={2} fill="none" opacity={0.7} />
            <g transform="translate(0,-30) rotate(70)">
              <rect x={-9} y={-34} width={18} height={40} rx={9} fill={i % 2 ? "#a96f48" : "#b77d55"} />
              <ellipse cx={0} cy={-26} rx={6} ry={4.5} fill="#e9bc9a" opacity={0.8} />
            </g>
          </g>
        ))}
      </g>
    </g>
  );
};

/** Højre hånd gestikulerer ved brystet (sølvring på fingeren) */
const WaveHand: React.FC<{ k: number; t: number }> = ({ k, t }) => {
  if (k <= 0) return null;
  const off = (1 - k) * 600;
  const sw = Math.sin(t * 6) * 10;
  const el: P2 = [380, 600 + off];
  const wr: P2 = [300 + sw * 0.5, 320 + off];
  return (
    <g>
      <Seg a={[400, 1000 + off]} b={el} r={92} fill="#1e3a60" stroke="#0e1b2e" />
      <Seg a={el} b={wr} r={70} fill="#2b4f7e" stroke="#0e1b2e" />
      <g transform={`translate(${wr[0]},${wr[1] - 40}) rotate(${12 + sw})`}>
        <path d="M-40,40 C-50,0 -40,-30 -6,-36 L34,-34 C50,-28 54,-6 48,16 C42,40 22,58 -6,62 C-24,62 -38,56 -40,40Z" fill="url(#hSkinArm)" />
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={`translate(${-22 + i * 20},-36) rotate(${-14 + i * 10 + Math.sin(t * 5 + i) * 6})`}>
            <rect x={-9} y={-64} width={19} height={70} rx={9} fill={i % 2 ? "#b77d55" : "#c48a62"} />
            <ellipse cx={0} cy={-56} rx={6} ry={4} fill="#f0c4a4" opacity={0.8} />
            {i === 2 && <rect x={-12} y={-30} width={25} height={14} rx={6} fill="url(#hSilver)" stroke="#4a5060" strokeWidth={1.5} />}
          </g>
        ))}
        <path d="M-40,20 C-70,4 -76,-22 -58,-30 C-46,-34 -36,-20 -28,-4Z" fill="#a8704a" />
      </g>
    </g>
  );
};

export const Hero: React.FC<{ s: HeroState; rimCold: string; rimWarm: string }> = ({ s, rimCold, rimWarm }) => {
  const { talk, blink, look, smile, dawn, breath } = s;
  const mo = clamp(talk);
  const sm = clamp(smile);
  const eyeOpen = (1 - clamp(blink)) * (0.92 - sm * 0.22);
  const warmA = 0.25 + dawn * 0.75;
  const coldA = 0.85 - dawn * 0.55;

  const eye = (side: -1 | 1) => {
    const cx = side * 38;
    const cy = -10;
    return (
      <g key={side}>
        <ellipse cx={cx} cy={cy - 2} rx={30} ry={18} fill="#3a2010" opacity={0.3} filter="url(#hSoft3)" />
        <g transform={`translate(${cx},${cy}) scale(1,${Math.max(0.06, eyeOpen)})`}>
          <path d="M-21,1 C-13,-12 12,-13 21,-1 C12,8 -12,9 -21,1Z" fill="#f2ebe0" />
          <clipPath id={`hEye${side}`}>
            <path d="M-21,1 C-13,-12 12,-13 21,-1 C12,8 -12,9 -21,1Z" />
          </clipPath>
          <g clipPath={`url(#hEye${side})`}>
            <circle cx={look * 8} cy={-1} r={10.5} fill="url(#hIris)" />
            <circle cx={look * 8} cy={-1} r={5} fill="#050302" />
            <circle cx={look * 8 + 4} cy={-5} r={3} fill="#fff" />
            <circle cx={look * 8 - 3} cy={3} r={1.3} fill="#fff" opacity={0.6} />
            <rect x={-24} y={-14} width={48} height={7} fill="#3a2214" opacity={0.4} />
          </g>
          <path d="M-23,2 C-14,-14 12,-15 23,-1" stroke="#120804" strokeWidth={4.5} fill="none" strokeLinecap="round" />
          {[-14, -6, 2, 10, 17].map((x, i) => (
            <path key={i} d={`M${x},${-10 + Math.abs(x) * 0.08} l${side + (x > 0 ? 3 : -1)},-5`} stroke="#120804" strokeWidth={2} />
          ))}
        </g>
        <path d={`M${cx - 20},${cy + 8} C${cx - 8},${cy + 14 - sm * 4} ${cx + 8},${cy + 14 - sm * 4} ${cx + 20},${cy + 7}`} stroke="#6e4329" strokeWidth={2.4} fill="none" opacity={0.7} />
        <path d={`M${cx - 16},${cy + 16} C${cx - 4},${cy + 22 - sm * 3} ${cx + 8},${cy + 22 - sm * 3} ${cx + 18},${cy + 14}`} stroke="#7a4a2e" strokeWidth={1.6} fill="none" opacity={0.35 + sm * 0.3} />
        <path d={`M${cx + side * 24},${cy - 2} l${side * 9},-4 M${cx + side * 24},${cy + 4} l${side * 10},2`} stroke="#6e4329" strokeWidth={1.8} opacity={sm * 0.7} />
        <path d={`M${cx - 20},${cy - 15} C${cx - 8},${cy - 25} ${cx + 10},${cy - 25} ${cx + 22},${cy - 13}`} stroke="#4a2a16" strokeWidth={2} fill="none" opacity={0.55} />
        <path
          d={
            side < 0
              ? `M${cx - 28},${cy - 28} C${cx - 16},${cy - 42} ${cx + 8},${cy - 44} ${cx + 26},${cy - 36} L${cx + 24},${cy - 29} C${cx + 6},${cy - 35} ${cx - 14},${cy - 34} ${cx - 28},${cy - 24}Z`
              : `M${cx + 28},${cy - 28} C${cx + 16},${cy - 42} ${cx - 8},${cy - 44} ${cx - 26},${cy - 36} L${cx - 24},${cy - 29} C${cx - 6},${cy - 35} ${cx + 14},${cy - 34} ${cx + 28},${cy - 24}Z`
          }
          fill="#1a0e06"
        />
        {Array.from({ length: 8 }).map((_, i) => {
          const x = cx + side * (-24 + i * 6.5);
          return <path key={i} d={`M${x},${cy - 27 - Math.sin((i / 7) * Math.PI) * 9} l${side * 5},-5`} stroke="#3a2414" strokeWidth={1.4} opacity={0.8} />;
        })}
      </g>
    );
  };

  const mw = 50 + sm * 14 + mo * 4;
  const corner = -sm * 9;
  const open = 6 + mo * 22 + sm * 8;
  return (
    <g transform={`rotate(${s.tilt})`}>
      {/* ---------- KROP ---------- */}
      <g transform={`translate(0,${breath * 3})`}>
        <path d={BODY} fill="#000" opacity={0.45} transform="translate(0,20) scale(1.04)" filter="url(#hSoft20)" />
        <Locs t={s.t} front={false} />
        <path d={BODY} fill="url(#hJacket)" />
        <g clipPath="url(#hBodyClip)">
          <rect x={-440} y={160} width={880} height={820} fill="url(#hTwill)" />
          <ellipse cx={-170} cy={540} rx={90} ry={170} fill="#7aa0d0" opacity={0.2} filter="url(#hSoft20)" />
          <ellipse cx={170} cy={520} rx={90} ry={170} fill="#7aa0d0" opacity={0.22} filter="url(#hSoft20)" />
          {[-1, 1].map((sd) => (
            <g key={sd}>
              <path d={`M${sd * 96},330 C${sd * 160},318 ${sd * 240},312 ${sd * 320},330`} stroke="#0e1b2e" strokeWidth={5} fill="none" />
              <path d={`M${sd * 96},338 C${sd * 160},326 ${sd * 240},320 ${sd * 320},338`} stroke="#d0934e" strokeWidth={2.5} strokeDasharray="7 6" fill="none" />
              <path d={`M${sd * 270},250 C${sd * 258},420 ${sd * 258},700 ${sd * 270},980`} stroke="#0e1b2e" strokeWidth={6} fill="none" opacity={0.8} />
              <path d={`M${sd * 262},250 C${sd * 250},420 ${sd * 250},700 ${sd * 262},980`} stroke="#d0934e" strokeWidth={2} strokeDasharray="7 6" fill="none" opacity={0.7} />
              <path d={`M${sd * 112},500 L${sd * 112},980`} stroke="#d0934e" strokeWidth={2.2} strokeDasharray="7 6" opacity={0.8} />
              <path d={`M${sd * 300},520 q${-sd * 30},40 ${-sd * 20},90 M${sd * 310},640 q${-sd * 30},30 ${-sd * 26},80`} stroke="#0e1b2e" strokeWidth={5} fill="none" opacity={0.5} />
            </g>
          ))}
          <path d="M140,600 L270,600 L266,720 L144,720Z" fill="#20406a" stroke="#0e1b2e" strokeWidth={4} />
          <path d="M148,608 L262,608 L258,712 L152,712Z" fill="none" stroke="#d0934e" strokeWidth={2.2} strokeDasharray="6 5" />
          <path d="M140,600 L270,600" stroke="#4a72a8" strokeWidth={3} opacity={0.6} />
          <path d={BODY} fill="none" stroke={rimCold} strokeWidth={16} opacity={coldA} filter="url(#hSoft3)" transform="translate(-4,0)" />
          <path d={BODY} fill="none" stroke={rimWarm} strokeWidth={18} opacity={warmA} filter="url(#hSoft3)" transform="translate(5,0)" clipPath="url(#hRightHalf)" />
          <rect x={-440} y={160} width={880} height={820} fill="url(#hQuilt)" opacity={0.6} />
        </g>
        <defs>
          <clipPath id="hRightHalf">
            <rect x={0} y={0} width={500} height={1000} />
          </clipPath>
        </defs>
        <path d="M-88,176 C-60,236 60,236 88,176 L104,990 L-104,990Z" fill="url(#hTee)" />
        <path d="M-60,200 C-30,228 30,228 60,200" stroke="#bcb7ad" strokeWidth={7} fill="none" />
        <path d="M-40,300 q20,30 10,80 M30,340 q-10,40 6,90" stroke="#b9b4aa" strokeWidth={3} fill="none" opacity={0.5} />
        {[-1, 1].map((sd) => (
          <g key={sd}>
            <path d={`M${sd * 94},250 L${sd * 108},990`} stroke="#0e1b2e" strokeWidth={16} />
            <path d={`M${sd * 94},250 L${sd * 108},990`} stroke="#c9cfdb" strokeWidth={5} strokeDasharray="3 4" opacity={0.85} />
          </g>
        ))}
        <path d="M-54,92 L-60,200 C-40,232 40,232 60,200 L54,92Z" fill="url(#hNeck)" />
        <path d="M-10,150 C0,160 10,160 18,150" stroke="#4a2a16" strokeWidth={3} fill="none" opacity={0.5} />
        <path d="M-178,198 C-152,150 -112,128 -64,130 L-94,292 L-152,252Z" fill="#1c3352" />
        <path d="M178,198 C152,150 112,128 64,130 L94,292 L152,252Z" fill="#24416a" />
        <path d="M-170,202 C-148,160 -112,142 -72,142" stroke="#d0934e" strokeWidth={2.2} strokeDasharray="6 5" fill="none" />
        <path d="M170,202 C148,160 112,142 72,142" stroke="#d0934e" strokeWidth={2.2} strokeDasharray="6 5" fill="none" />
        <path d="M152,252 L94,292 L64,130" stroke={rimWarm} strokeWidth={3} fill="none" opacity={0.2 + dawn * 0.5} />
        <Chain dawn={dawn} t={s.t} />
      </g>

      {/* ---------- HOVED ---------- */}
      <g transform="translate(0,-14) scale(1.2)">
        {[-1, 1].map((sd) => (
          <g key={sd}>
            <path d={`M${sd * 86},-44 C${sd * 116},-54 ${sd * 118},10 ${sd * 92},20 Z`} fill={sd < 0 ? "#7a4a2e" : "#a8704a"} />
            <path d={`M${sd * 92},-34 C${sd * 108},-36 ${sd * 108},4 ${sd * 94},10`} stroke="#4a2a16" strokeWidth={3} fill="none" opacity={0.6} />
          </g>
        ))}
        <path d={HEAD} fill="url(#hSkin)" />
        <g clipPath="url(#hHeadClip)">
          <path d="M-120,-160 L-34,-160 C-60,-60 -70,40 -40,140 L-120,140Z" fill="#2a1408" opacity={0.24 - dawn * 0.08} filter="url(#hSoft)" />
          <ellipse cx={52} cy={30 - sm * 6} rx={28} ry={18} fill={SKIN_L} opacity={0.4 + sm * 0.2} filter="url(#hSoft)" />
          <ellipse cx={-50} cy={30 - sm * 6} rx={24} ry={15} fill={SKIN_L} opacity={0.18 + sm * 0.12} filter="url(#hSoft)" />
          <ellipse cx={18} cy={-60} rx={40} ry={12} fill="#f0bf96" opacity={0.3} filter="url(#hSoft)" />
          <rect x={-120} y={-128} width={240} height={62} fill="#3a1e0e" opacity={0.5} filter="url(#hSoft)" />
          <circle cx={-26} cy={-66} r={2.4} fill="#8a5232" opacity={0.6} />
          <path d={`M-30,36 C-44,52 -48,70 ${-mw / 2 - 8},${80 + corner}`} stroke="#6e4329" strokeWidth={2.6} fill="none" opacity={0.35 + sm * 0.4} />
          <path d={`M30,36 C44,52 48,70 ${mw / 2 + 8},${80 + corner}`} stroke="#6e4329" strokeWidth={2.6} fill="none" opacity={0.35 + sm * 0.4} />
          <path
            d={`M-90,-30 C-90,40 -76,88 -48,112 C-26,132 26,132 48,112 C76,88 90,40 90,-30 L80,-30 C80,30 70,70 50,84 C34,${92 + mo * 18} -34,${92 + mo * 18} -50,84 C-70,70 -80,30 -80,-30Z`}
            fill="#160b05"
            opacity={0.86}
            filter="url(#hSoft1)"
          />
          {Array.from({ length: 70 }).map((_, i) => {
            const a = (i / 69) * Math.PI;
            const rr = 80 + ((i * 37) % 9);
            const x = Math.cos(a) * rr * 1.02;
            const y = 40 + Math.sin(a) * 74;
            return <path key={i} d={`M${x},${y} l${-Math.cos(a) * 3},${5 + (i % 3)}`} stroke="#3e2818" strokeWidth={1.6} opacity={0.6} />;
          })}
          <path d={HEAD} fill="none" stroke={rimCold} strokeWidth={7} opacity={coldA * 0.4} transform="translate(-3,0)" filter="url(#hSoft3)" />
          <path d={HEAD} fill="none" stroke={rimWarm} strokeWidth={8} opacity={warmA * 0.55} transform="translate(4,0)" filter="url(#hSoft3)" />
        </g>
        <path d={`M-40,${108 + mo * 16} C-24,${128 + mo * 16} 24,${128 + mo * 16} 40,${108 + mo * 16} C30,${140 + mo * 14} 10,${152 + mo * 12} 0,${156 + mo * 12} C-10,${152 + mo * 12} -30,${140 + mo * 14} -40,${108 + mo * 16}Z`} fill="#140904" filter="url(#hSoft1)" />
        {Array.from({ length: 14 }).map((_, i) => (
          <path key={i} d={`M${-30 + i * 4.6},${118 + mo * 16} l${(i - 7) * 0.6},${12 + (7 - Math.abs(i - 7)) * 2}`} stroke="#3e2818" strokeWidth={1.4} opacity={0.4} />
        ))}

        {eye(-1)}
        {eye(1)}

        <path d="M-7,-14 C-9,8 -14,24 -26,38 C-31,48 -22,58 -11,54 C-4,60 4,60 11,54 C22,58 31,48 26,38 C14,24 9,8 7,-14" fill="#8a5636" opacity={0.3} />
        <path d="M-26,40 C-33,50 -24,60 -12,55" stroke="#3a1d0c" strokeWidth={3} fill="none" />
        <path d="M26,40 C33,50 24,60 12,55" stroke="#3a1d0c" strokeWidth={3} fill="none" />
        <ellipse cx={-12} cy={51} rx={6.5} ry={3.6} fill="#1e0d05" />
        <ellipse cx={12} cy={51} rx={6.5} ry={3.6} fill="#1e0d05" />
        <path d="M4,-8 C6,10 8,22 10,34" stroke="#e8b48a" strokeWidth={4} fill="none" opacity={0.5} strokeLinecap="round" />
        <circle cx={6} cy={42} r={5} fill="#f2c098" opacity={0.6} />

        <path d={`M-30,${64 + corner * 0.3} C-18,58 -6,60 0,62 C6,60 18,58 30,${64 + corner * 0.3} C22,67 10,66 0,67 C-10,66 -22,67 -30,${64 + corner * 0.3}Z`} fill="#140904" opacity={0.92} />

        <g transform="translate(0,78)">
          <path d={`M${-mw / 2},${corner} C-18,-6 18,-6 ${mw / 2},${corner} C${mw * 0.32},${open + 6} ${-mw * 0.32},${open + 6} ${-mw / 2},${corner}Z`} fill="#3a0f0b" />
          <clipPath id="hMouth">
            <path d={`M${-mw / 2},${corner} C-18,-6 18,-6 ${mw / 2},${corner} C${mw * 0.32},${open + 6} ${-mw * 0.32},${open + 6} ${-mw / 2},${corner}Z`} />
          </clipPath>
          <g clipPath="url(#hMouth)">
            <path d={`M${-mw / 2},${corner - 4} C-18,-10 18,-10 ${mw / 2},${corner - 4} L${mw / 2},${corner + 6} C18,${Math.min(open, 14) + 2} -18,${Math.min(open, 14) + 2} ${-mw / 2},${corner + 6}Z`} fill="#f6f2ea" />
            {[-3, -2, -1, 0, 1, 2, 3].map((i) => (
              <line key={i} x1={i * (mw / 8)} y1={-6} x2={i * (mw / 8) * 0.96} y2={Math.min(open, 14)} stroke="#c9bfb0" strokeWidth={1.4} />
            ))}
            {mo > 0.3 && <ellipse cx={0} cy={open} rx={mw * 0.22} ry={5} fill="#b0484a" opacity={0.8} />}
          </g>
          <path d={`M${-mw / 2 - 2},${corner} C-20,-12 -6,-10 0,-7 C6,-10 20,-12 ${mw / 2 + 2},${corner} C18,-3 -18,-3 ${-mw / 2 - 2},${corner}Z`} fill="#7a3e2e" />
          <path d={`M${-mw / 2},${corner + 1} C${-mw * 0.3},${open + 8} ${mw * 0.3},${open + 8} ${mw / 2},${corner + 1} C${mw * 0.3},${open + 16} ${-mw * 0.3},${open + 16} ${-mw / 2},${corner + 1}Z`} fill="#8a4a38" />
          <ellipse cx={6} cy={open + 11} rx={11} ry={2.6} fill="#d9a08a" opacity={0.5} />
        </g>

        {/* ---------- CAP ---------- */}
        <path d={CROWN} fill="url(#hCap)" />
        <g clipPath="url(#hCapClip)">
          {[-66, -24, 24, 66].map((x) => (
            <g key={x}>
              <path d={`M0,-206 Q${x * 0.9},-150 ${x * 1.55},-86`} stroke="#000" strokeWidth={3} fill="none" opacity={0.55} />
              <path d={`M3,-204 Q${x * 0.9 + 3},-150 ${x * 1.55 + 3},-86`} stroke="#3a4868" strokeWidth={1.4} fill="none" opacity={0.6} strokeDasharray="3 3" />
            </g>
          ))}
          <path d="M0,-206 L0,-90" stroke="#000" strokeWidth={3} opacity={0.55} />
          <ellipse cx={-30} cy={-176} rx={56} ry={18} fill="#5a6a92" opacity={0.3} filter="url(#hSoft3)" transform="rotate(-12,-30,-176)" />
          {[-1, 1].map((sd) => (
            <circle key={sd} cx={sd * 74} cy={-150} r={5} fill="#0a0e1a" stroke="#2a3756" strokeWidth={2} />
          ))}
          <path d="M-106,-82 C-66,-96 66,-96 106,-82" stroke="#05070d" strokeWidth={6} fill="none" />
        </g>
        <ellipse cx={0} cy={-207} rx={11} ry={5} fill="#131a2d" stroke="#000" strokeWidth={1.5} />
        {/* NY-monogram, broderet (sammenflettede N og Y med flade serifer) */}
        <g transform="translate(-4,-140)" strokeLinecap="butt" fill="none">
          {[
            ["#000", 0.45, 3, 4],
            ["#f6f4ee", 1, 0, 0],
          ].map(([c, o, dx, dy], k) => (
            <g key={k} stroke={c as string} opacity={o as number} transform={`translate(${dx},${dy})`}>
              {/* N */}
              <path d="M-30,-30 L-30,24" strokeWidth={5} />
              <path d="M6,-30 L6,24" strokeWidth={5} />
              <path d="M-30,-30 L6,24" strokeWidth={11} />
              <path d="M-40,-30 L-22,-30 M-2,-30 L14,-30 M-38,24 L-22,24" strokeWidth={4} />
              {/* Y */}
              <path d="M-6,-14 L18,16" strokeWidth={10} />
              <path d="M40,-14 L18,16" strokeWidth={5} />
              <path d="M18,16 L18,44" strokeWidth={6} />
              <path d="M-14,-14 L2,-14 M32,-14 L48,-14 M8,44 L28,44" strokeWidth={4} />
            </g>
          ))}
          {/* sting-tekstur */}
          <path d="M-28,-24 L4,20 M-4,-10 L16,14" stroke="#c9c5bb" strokeWidth={1} strokeDasharray="2 3" />
        </g>
        {/* skygge: lyserød underside set lidt nedefra */}
        <g transform="rotate(-3)">
          <path d="M-150,-92 C-94,-114 94,-114 150,-92 C146,-78 90,-54 0,-50 C-90,-54 -146,-78 -150,-92Z" fill="url(#hBrimUnder)" />
          {[0, 1, 2, 3, 4].map((i) => (
            <path key={i} d={`M${-140 + i * 6},${-88 + i * 4} C-82,${-64 + i * 4} 82,${-64 + i * 4} ${140 - i * 6},${-88 + i * 4}`} stroke="#9c7c76" strokeWidth={1.4} fill="none" opacity={0.45} />
          ))}
          <path d="M-150,-92 C-146,-78 -90,-54 0,-50 C90,-54 146,-78 150,-92" stroke="#0c1222" strokeWidth={7} fill="none" />
          <path d="M-150,-92 C-94,-114 94,-114 150,-92" stroke="#0a0e1a" strokeWidth={9} fill="none" />
          <path d="M40,-108 C90,-104 130,-98 148,-92" stroke={rimWarm} strokeWidth={3} fill="none" opacity={0.3 + dawn * 0.4} />
        </g>
      </g>
      <Locs t={s.t} front />
      <WaveHand k={clamp(s.wave ?? 0)} t={s.t} />
      <CapArm k={clamp(s.capTip ?? 0)} t={s.t} />
    </g>
  );
};

/** Sølv-panserkæde med ornamenteret kors-vedhæng */
const Chain: React.FC<{ dawn: number; t: number }> = ({ dawn, t }) => {
  const N = 40;
  const pts: [number, number, number][] = [];
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1);
    const x = -80 + u * 160;
    const y = 186 + Math.sin(u * Math.PI) * 250;
    const a = (Math.atan2(Math.cos(u * Math.PI) * 250 * Math.PI, 160) * 180) / Math.PI;
    pts.push([x, y, a]);
  }
  return (
    <g>
      {pts.map(([x, y, a], i) => (
        <g key={i} transform={`translate(${x},${y}) rotate(${a + (i % 2 ? 90 : 0)})`}>
          <ellipse rx={6} ry={4.2} fill="none" stroke="url(#hSilver)" strokeWidth={3} />
          <circle cx={-2} cy={-2} r={1.2} fill="#fff" opacity={0.7} />
        </g>
      ))}
      <g transform={`translate(0,446) rotate(${Math.sin(t * 1.3) * 3})`}>
        <circle cy={-4} r={7} fill="none" stroke="url(#hSilver)" strokeWidth={3.5} />
        <path d="M-8,4 L8,4 L8,26 L28,26 C34,22 38,30 34,34 C38,38 34,46 28,42 L8,42 L8,96 C14,100 12,110 0,112 C-12,110 -14,100 -8,96 L-8,42 L-28,42 C-34,46 -38,38 -34,34 C-38,30 -34,22 -28,26 L-8,26Z" fill="url(#hSilver)" stroke="#3e4452" strokeWidth={2} />
        <circle cy={34} r={8} fill="#7a8296" stroke="#eef2f8" strokeWidth={2} />
        <circle cx={-3} cy={12} r={2.6} fill="#fff" opacity={0.6 + dawn * 0.4} />
      </g>
    </g>
  );
};
