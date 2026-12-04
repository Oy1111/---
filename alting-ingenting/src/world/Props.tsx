import React from "react";
import { clamp, easeOut, rnd, smooth } from "../lib";

const pop = (t: number, at: number, d = 0.25) => easeOut((t - at) / d);

/** Polaroid med et lille motiv (k = fremkaldelse 0..1) */
export const Polaroid: React.FC<{ x: number; y: number; rot: number; s?: number; motif: number; k: number }> = ({ x, y, rot, s = 1, motif, k }) => {
  const scenes: React.ReactNode[] = [
    // hende med kamera (silhuet + blitz)
    <g key="a"><rect width={150} height={140} fill="#2a1a3a" /><circle cx={90} cy={50} r={40} fill="#fff4d0" opacity={0.7} /><ellipse cx={70} cy={150} rx={34} ry={70} fill="#a3182c" /><circle cx={70} cy={70} r={26} fill="#1a0f0a" /></g>,
    // de to i døren
    <g key="b"><rect width={150} height={140} fill="#c88a3a" /><rect x={30} y={10} width={90} height={130} fill="#5a3a1a" /><ellipse cx={60} cy={130} rx={18} ry={50} fill="#1b1d26" /><ellipse cx={92} cy={130} rx={16} ry={46} fill="#a3182c" /></g>,
    // champagne
    <g key="c"><rect width={150} height={140} fill="#1a2440" /><path d="M60,140 L60,60 L70,20 L80,20 L90,60 L90,140Z" fill="#2a5a3a" /><circle cx={75} cy={18} r={20} fill="#fff" opacity={0.7} /></g>,
    // Rio
    <g key="d"><rect width={150} height={140} fill="#a03a7a" /><path d="M20,140 C40,60 70,40 90,60 C110,80 120,120 130,140Z" fill="#3a1e3c" /><rect y={110} width={150} height={30} fill="#6a3a6a" /></g>,
    // Chicago
    <g key="e"><rect width={150} height={140} fill="#9ab0d8" /><rect x={40} y={20} width={24} height={120} fill="#2a2a36" /><rect x={80} y={50} width={30} height={90} fill="#4a4a5c" /><circle cx={30} cy={90} r={14} fill="#fff2c8" /></g>,
    // tukan
    <g key="f"><rect width={150} height={140} fill="#2a5a3a" /><ellipse cx={70} cy={80} rx={34} ry={26} fill="#111" /><path d="M90,70 Q140,62 130,86 Q110,88 92,84Z" fill="#ff9a2a" /><circle cx={82} cy={70} r={4} fill="#fff" /></g>,
    // hans ansigt i blitz
    <g key="g"><rect width={150} height={140} fill="#fff8e8" /><ellipse cx={75} cy={80} rx={34} ry={44} fill="#82543a" /><rect x={50} y={68} width={50} height={6} fill="#1a0f0a" /></g>,
  ];
  return (
    <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`}>
      <rect x={-6} y={4} width={176} height={204} fill="#000" opacity={0.35} filter="url(#fBlur6)" />
      <rect x={-8} y={-8} width={170} height={200} fill="#f6f1e6" />
      <g>
        {scenes[motif % scenes.length]}
        <rect width={150} height={140} fill="#2a2a2a" opacity={1 - k} />
        <rect width={150} height={140} fill="url(#gGlass)" opacity={0.4} />
      </g>
      <rect x={60} y={-22} width={30} height={22} fill="#e8d8a0" opacity={0.85} />
    </g>
  );
};

/** Lyskæde med polaroids over sengen. times = hvornår hvert billede hænges op */
export const PolaroidWall: React.FC<{ t: number; times: number[]; x0: number; x1: number; y: number }> = ({ t, times, x0, x1, y }) => {
  const n = 8;
  const pts = Array.from({ length: n + 1 }).map((_, i) => {
    const k = i / n;
    return [x0 + (x1 - x0) * k, y + Math.sin(k * Math.PI * 2) * 30 + Math.sin(k * Math.PI) * 60] as [number, number];
  });
  const d = "M" + pts.map((p) => p.join(",")).join(" L");
  return (
    <g>
      <path d={d} stroke="#2a1e12" strokeWidth={3} fill="none" />
      {pts.map(([px, py], i) => (
        <g key={i}>
          <circle cx={px} cy={py + 8} r={36} fill="url(#rHot)" opacity={0.35 + 0.15 * Math.sin(t * 3 + i)} />
          <circle cx={px} cy={py + 8} r={7} fill="#fff2c0" />
        </g>
      ))}
      {times.map((at, i) => {
        if (t < at - 0.05) return null;
        const k = clamp((t - at) / 0.35);
        const p = pts[Math.min(n - 1, i)];
        const q = pts[Math.min(n, i + 1)];
        const px = (p[0] + q[0]) / 2 - 75, py = (p[1] + q[1]) / 2 + 14;
        const swing = Math.sin((t - at) * 7) * 10 * Math.exp(-(t - at) * 2.5);
        return <Polaroid key={i} x={px} y={py - (1 - easeOut(k)) * 260} rot={(i % 2 ? 4 : -5) + swing} motif={i} k={clamp((t - at) / 1.4)} />;
      })}
    </g>
  );
};

/** Kuffert med mærkat "TUREN STARTER HER" */
export const Suitcase: React.FC<{ x: number; t: number; tagAt: number; roll: number }> = ({ x, t, tagAt, roll }) => {
  const y = 1800;
  const tk = pop(t, tagAt, 0.4);
  const swing = Math.sin((t - tagAt) * 8) * 18 * Math.exp(-Math.max(0, t - tagAt) * 2);
  const wob = roll > 0 && roll < 1 ? Math.sin(t * 30) * 1.5 : 0;
  return (
    <g transform={`translate(${x},${y}) rotate(${wob})`}>
      <ellipse cx={0} cy={6} rx={120} ry={16} fill="#000" opacity={0.5} filter="url(#fBlur6)" />
      <rect x={-100} y={-330} width={200} height={310} rx={22} fill="#6a1e24" />
      <rect x={-100} y={-330} width={200} height={310} rx={22} fill="url(#gShadeR)" opacity={0.6} />
      {[-50, 0, 50].map((dx) => <rect key={dx} x={dx - 4} y={-326} width={8} height={302} fill="#4a1218" />)}
      <rect x={-100} y={-200} width={200} height={10} fill="url(#gGold)" opacity={0.8} />
      {/* klistermærker */}
      <circle cx={-50} cy={-260} r={30} fill="#ffcf5a" />
      <text x={-50} y={-252} textAnchor="middle" fontFamily="Anton" fontSize={22} fill="#6a1e24">RIO</text>
      <rect x={20} y={-130} width={66} height={40} rx={6} fill="#3a6ab0" transform="rotate(-10 53 -110)" />
      <text x={53} y={-102} textAnchor="middle" fontFamily="Anton" fontSize={20} fill="#fff" transform="rotate(-10 53 -110)">CHI</text>
      {/* håndtag */}
      <rect x={-12} y={-430} width={24} height={100} fill="#9aa0b0" />
      <rect x={-50} y={-446} width={100} height={22} rx={10} fill="#2a2a30" />
      <circle cx={-70} cy={-12} r={14} fill="#111" />
      <circle cx={70} cy={-12} r={14} fill="#111" />
      {/* mærkat på snor */}
      <g transform={`translate(40,-436) rotate(${20 + swing})`}>
        <path d="M0,0 L0,60" stroke="#e8dcc0" strokeWidth={3} />
        <g transform={`translate(0,60) scale(${0.5 + tk * 0.5})`}>
          <rect x={-70} y={0} width={140} height={190} rx={14} fill="#f2e6c8" />
          <circle cx={0} cy={22} r={8} fill="#3a2418" />
          <text x={0} y={78} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#3a2418">TUREN</text>
          <text x={0} y={118} textAnchor="middle" fontFamily="Anton" fontSize={30} fill="#3a2418">STARTER</text>
          <text x={0} y={162} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={42} fill="#a3182c">her</text>
        </g>
      </g>
    </g>
  );
};

/** Dørskilt på håndtaget: "VIL IKKE FORSTYRRES" → vendes til "BLIV HER" */
export const Hanger: React.FC<{ x: number; y: number; flip: number; t: number }> = ({ x, y, flip, t }) => {
  const sx = Math.cos(flip * Math.PI);
  const back = flip > 0.5;
  const sw = Math.sin(t * 2) * 3;
  return (
    <g transform={`translate(${x},${y}) rotate(${sw}) scale(${Math.abs(sx) < 0.05 ? 0.05 : Math.abs(sx)},1)`}>
      <rect x={-60} y={0} width={120} height={300} rx={12} fill={back ? "#a3182c" : "#f2e6c8"} />
      <circle cx={0} cy={36} r={24} fill="#3a2418" />
      <circle cx={0} cy={36} r={18} fill="none" stroke="#c9b48a" strokeWidth={3} />
      {back ? (
        <g>
          <text x={0} y={140} textAnchor="middle" fontFamily="Anton" fontSize={54} fill="#fff4dc">BLIV</text>
          <text x={0} y={210} textAnchor="middle" fontFamily="Anton" fontSize={54} fill="#fff4dc">HER</text>
          <text x={0} y={262} textAnchor="middle" fontSize={34} fill="#ffcf8a">♥</text>
        </g>
      ) : (
        <g fill="#3a2418" fontFamily="Anton" textAnchor="middle">
          <text x={0} y={130} fontSize={30}>VIL IKKE</text>
          <text x={0} y={170} fontSize={24}>FORSTYRRES</text>
          <text x={0} y={240} fontSize={20} fontFamily="Playfair" fontStyle="italic" fill="#a3182c">suite 1</text>
        </g>
      )}
    </g>
  );
};

/** Champagne i isspand, prop der springer, skum, to glas der fyldes */
export const Champagne: React.FC<{ x: number; y: number; t: number; popAt: number }> = ({ x, y, t, popAt }) => {
  const d = t - popAt;
  const popped = d > 0;
  const fill = clamp((d - 0.25) / 1.2);
  return (
    <g transform={`translate(${x},${y})`}>
      {/* isspand */}
      <path d="M-90,-170 L90,-170 L70,0 L-70,0Z" fill="url(#gChrome)" />
      <path d="M-90,-170 L90,-170 L70,0 L-70,0Z" fill="url(#gShadeR)" opacity={0.6} />
      <rect x={-96} y={-178} width={192} height={16} rx={8} fill="#e8ecf5" />
      {/* flaske (lænet) */}
      <g transform="rotate(-12)">
        <path d="M-34,-150 L-34,-300 C-34,-340 -14,-350 -12,-390 L-12,-440 L12,-440 L12,-390 C14,-350 34,-340 34,-300 L34,-150Z" fill="url(#gBottle)" />
        <rect x={-34} y={-300} width={68} height={70} fill="#f2e6c8" />
        <text x={0} y={-258} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={20} fill="#6a1e24">Cuvée</text>
        <rect x={-14} y={-445} width={28} height={70} fill="url(#gGold)" />
        {!popped && <rect x={-12} y={-480} width={24} height={40} rx={8} fill="#d8b890" />}
        {popped && d < 1.6 && (
          <g>
            {Array.from({ length: 22 }).map((_, i) => {
              const a = -Math.PI / 2 + (rnd("fa" + i) - 0.5) * 1.0;
              const sp = 300 + rnd("fs" + i) * 500;
              const k = d;
              return <circle key={i} cx={Math.cos(a) * sp * k} cy={-445 + Math.sin(a) * sp * k + 400 * k * k} r={5 + rnd("fr" + i) * 9} fill="#fffbea" opacity={clamp(1 - d / 1.4)} />;
            })}
            <ellipse cx={0} cy={-460} rx={30 + d * 40} ry={20 + d * 30} fill="#fffdf2" opacity={clamp(0.8 - d)} />
          </g>
        )}
      </g>
      {/* proppen flyver */}
      {popped && d < 1.4 && (
        <g transform={`translate(${-60 * d * 3},${-470 - 900 * d + 700 * d * d}) rotate(${d * 900})`}>
          <rect x={-12} y={-20} width={24} height={40} rx={8} fill="#d8b890" />
        </g>
      )}
      {/* isterninger */}
      {[-50, 40, 60].map((dx, i) => <rect key={i} x={dx} y={-190} width={30} height={26} rx={6} fill="#e8f4ff" opacity={0.8} transform={`rotate(${i * 20} ${dx} -180)`} />)}
      {/* glas */}
      {[170, 260].map((gx, i) => (
        <g key={i} transform={`translate(${gx},0)`}>
          <path d="M-26,-300 L26,-300 L18,-160 Q0,-140 -18,-160Z" fill="#fff" opacity={0.12} />
          <defs>
            <clipPath id={`glass${i}`}><path d="M-26,-300 L26,-300 L18,-160 Q0,-140 -18,-160Z" /></clipPath>
          </defs>
          <g clipPath={`url(#glass${i})`}>
            <rect x={-30} y={-150 - 150 * fill} width={60} height={160} fill="#f4d27a" opacity={0.85} />
            {fill > 0 && Array.from({ length: 6 }).map((_, j) => (
              <circle key={j} cx={-10 + j * 4} cy={-160 - ((t * 120 + j * 37) % (150 * fill + 1))} r={2} fill="#fff" />
            ))}
          </g>
          <path d="M-26,-300 L26,-300 L18,-160 Q0,-140 -18,-160Z" fill="none" stroke="#fff" strokeWidth={3} opacity={0.6} />
          <path d="M-16,-290 L-10,-170" stroke="#fff" strokeWidth={4} opacity={0.5} />
          <rect x={-3} y={-150} width={6} height={130} fill="#fff" opacity={0.5} />
          <ellipse cx={0} cy={-18} rx={34} ry={8} fill="#fff" opacity={0.45} />
        </g>
      ))}
    </g>
  );
};

/** To flybilletter der glider ind på bordet */
export const Tickets: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => {
  if (t < at - 0.6) return null;
  return (
    <g transform={`translate(${x},${y})`}>
      {[0, 1].map((i) => {
        const k = easeOut((t - (at - 0.45) - i * 0.15) / 0.45);
        return (
          <g key={i} transform={`translate(${(1 - k) * 500 + i * 40},${-i * 30}) rotate(${-8 + i * 10})`} opacity={clamp(k * 3)}>
            <rect x={-150} y={-60} width={300} height={110} rx={10} fill="#f6f1e6" />
            <rect x={70} y={-60} width={80} height={110} fill="#a3182c" />
            <path d="M70,-60 L70,50" stroke="#fff" strokeWidth={3} strokeDasharray="6 6" />
            <text x={-130} y={-20} fontFamily="Anton" fontSize={34} fill="#1a1814">CPH ✈ RIO</text>
            <text x={-130} y={20} fontFamily="SpaceMonoB" fontSize={18} fill="#6a6050">BOARDING · SÆDE {i ? "1B" : "1A"}</text>
            <text x={110} y={10} textAnchor="middle" fontFamily="Anton" fontSize={30} fill="#fff">1{i ? "B" : "A"}</text>
          </g>
        );
      })}
    </g>
  );
};

/** Pandekagestak på bakke med sirup der hældes og løber ned */
export const Pancakes: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => {
  const d = t - at;
  const pour = clamp((d + 0.3) / 0.5) * (1 - clamp((d - 1.3) / 0.4));
  const run = clamp((d + 0.1) / 1.2);
  return (
    <g transform={`translate(${x},${y})`}>
      <ellipse cx={0} cy={-6} rx={190} ry={30} fill="#d8dce8" />
      <ellipse cx={0} cy={-12} rx={170} ry={24} fill="#f2f4fa" />
      {Array.from({ length: 6 }).map((_, i) => (
        <g key={i}>
          <ellipse cx={0} cy={-30 - i * 26} rx={130 - i * 2} ry={26} fill="#a86a2a" />
          <ellipse cx={0} cy={-36 - i * 26} rx={126 - i * 2} ry={22} fill="#e0a050" />
        </g>
      ))}
      <rect x={-20} y={-200} width={44} height={30} rx={4} fill="#fff6c8" />
      {/* sirup ovenpå og ned langs siderne */}
      <path d={`M-90,-176 Q0,-200 90,-176 Q100,${-150 + run * 60} 80,${-130 + run * 90} Q60,-150 30,-160 Q10,${-120 + run * 80} -10,-160 Q-40,${-150 + run * 40} -70,-160 Q-90,${-140 + run * 70} -90,-176Z`} fill="#8a3a0a" opacity={0.9 * clamp(d / 0.3)} />
      <ellipse cx={-30} cy={-184} rx={30} ry={6} fill="#ffcf8a" opacity={0.7 * clamp(d / 0.3)} />
      {/* kande */}
      <g transform={`translate(110,-330) rotate(${-30 * pour})`}>
        <path d="M-30,-60 L30,-60 L36,40 L-36,40Z" fill="#fff" opacity={0.3} />
        <path d="M-26,-50 L26,-50 L32,36 L-32,36Z" fill="#8a3a0a" opacity={0.85} />
        <path d="M-30,-60 L-50,-74 L-30,-50" fill="#fff" opacity={0.4} />
        <path d="M30,-30 q34,10 26,40 q-8,10 -20,8" stroke="#fff" strokeWidth={6} fill="none" opacity={0.4} />
      </g>
      {pour > 0.1 && <path d={`M${110 - 50},${-390 + 10} C${70},-320 ${40},-260 ${30},-190`} stroke="#8a3a0a" strokeWidth={10 * pour} fill="none" strokeLinecap="round" />}
    </g>
  );
};

/** Askebæger med cigar og røg der krøller (og danner et hjerte på "duften") */
export const Cigar: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => {
  const k = clamp((t - at + 0.2) / 1.2);
  return (
    <g transform={`translate(${x},${y})`}>
      <ellipse cx={0} cy={0} rx={70} ry={18} fill="#2a2a30" />
      <ellipse cx={0} cy={-6} rx={64} ry={14} fill="url(#gChrome)" opacity={0.6} />
      <g transform="rotate(-8)">
        <rect x={-10} y={-24} width={130} height={22} rx={10} fill="#5a3418" />
        <rect x={30} y={-26} width={30} height={26} fill="#a3182c" />
        <rect x={34} y={-22} width={22} height={4} fill="url(#gGold)" />
        <circle cx={120} cy={-13} r={11} fill="#ff6a1a" />
        <circle cx={120} cy={-13} r={30} fill="url(#rEmber)" opacity={0.7} />
      </g>
      {/* røg */}
      {Array.from({ length: 14 }).map((_, i) => {
        const ph = ((t * 0.35 + i / 14) % 1);
        const yy = -30 - ph * 520;
        const xx = 124 + Math.sin(ph * 9 + i) * 40 * ph;
        return <circle key={i} cx={xx} cy={yy} r={16 + ph * 60} fill="url(#rSmoke)" opacity={(1 - ph) * 0.8} />;
      })}
      {k > 0 && (
        <path d="M120,-300 C120,-340 70,-360 60,-320 C50,-290 90,-260 120,-230 C150,-260 190,-290 180,-320 C170,-360 120,-340 120,-300Z" fill="none" stroke="#e8e2d6" strokeWidth={14} opacity={0.55 * Math.sin(k * Math.PI)} filter="url(#fBlur2)" transform={`translate(0,${-k * 120}) scale(${0.8 + k * 0.4})`} style={{ transformOrigin: "120px -300px" }} />
      )}
    </g>
  );
};

/** Tukan (side-set), vingeslag */
export const Toucan: React.FC<{ x: number; y: number; s?: number; t: number; dir?: 1 | -1 }> = ({ x, y, s = 1, t, dir = -1 }) => {
  const f = Math.sin(t * 18);
  return (
    <g transform={`translate(${x},${y}) scale(${s * -dir},${s})`}>
      <path d={`M-20,0 Q-60,${-60 * f} -120,${-40 * f - 10} Q-70,${-10} -20,10Z`} fill="#0c0c0e" />
      <ellipse cx={0} cy={0} rx={70} ry={34} fill="#111114" />
      <path d="M-70,-4 L-130,-16 L-126,10Z" fill="#111" />
      <ellipse cx={46} cy={-8} rx={30} ry={28} fill="#111114" />
      <ellipse cx={52} cy={4} rx={20} ry={16} fill="#ffe14a" />
      <path d="M68,-16 C130,-24 168,-6 160,12 C140,20 100,18 70,10Z" fill="#ff9a2a" />
      <path d="M70,0 C110,2 140,6 160,12" stroke="#c8201e" strokeWidth={4} fill="none" />
      <path d="M140,-20 C150,-16 160,-6 160,4" stroke="#1a1a1a" strokeWidth={6} fill="none" />
      <circle cx={56} cy={-14} r={8} fill="#5ad0ff" />
      <circle cx={57} cy={-14} r={4} fill="#000" />
      <path d={`M-10,-6 Q-40,${-70 * f} -90,${-60 * f - 20} Q-50,${-20} -10,4Z`} fill="#1a1a1e" />
      <path d="M-40,26 L-60,34" stroke="#c8201e" strokeWidth={6} />
    </g>
  );
};

/** Svævende lagen (bølger op fra sengen) */
export const FlyingSheet: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => {
  const d = t - at + 0.3;
  if (d < 0 || d > 2.6) return null;
  const up = Math.sin(clamp(d / 2.6) * Math.PI);
  const w = (i: number) => Math.sin(t * 5 + i) * 40 * up;
  const top = y - 520 * up;
  return (
    <g opacity={clamp(d / 0.2)}>
      <path d={`M${x - 560},${y} C${x - 400},${top + w(1)} ${x - 200},${top - 100 + w(2)} ${x},${top + w(3)} C${x + 200},${top - 120 + w(4)} ${x + 400},${top + w(5)} ${x + 560},${y} Q${x},${y + 40} ${x - 560},${y}Z`} fill="url(#gSheet)" opacity={0.95} />
      <path d={`M${x - 400},${top + 120 + w(1)} C${x - 200},${top + 20 + w(2)} ${x + 100},${top + 40 + w(3)} ${x + 400},${top + 120 + w(4)}`} stroke="#c8c4d8" strokeWidth={10} fill="none" opacity={0.6} />
      <path d={`M${x - 300},${top + 200 + w(2)} C${x - 100},${top + 120 + w(1)} ${x + 100},${top + 140 + w(5)} ${x + 300},${top + 210 + w(3)}`} stroke="#fff" strokeWidth={8} fill="none" opacity={0.6} />
    </g>
  );
};

/** Krone der deles i to halvdele (split 0..1) */
export const Crown: React.FC<{ x: number; y: number; s: number; split: number; t: number; glow: number }> = ({ x, y, s, split, t, glow }) => {
  const half = (side: -1 | 1) => (
    <g transform={`translate(${side * split * 260},${split * 40}) rotate(${side * split * 12})`}>
      <defs>
        <clipPath id={`crown${side}`}><rect x={side < 0 ? -400 : 0} y={-400} width={400} height={800} /></clipPath>
      </defs>
      <g clipPath={`url(#crown${side})`}>
        <path d="M-200,60 L-220,-120 L-130,-20 L-60,-170 L0,-40 L60,-170 L130,-20 L220,-120 L200,60Z" fill="url(#gGold)" />
        <path d="M-200,60 L200,60 L200,110 L-200,110Z" fill="url(#gGold)" />
        <path d="M-200,70 L200,70" stroke="#fff6d0" strokeWidth={6} opacity={0.7} />
        {[-130, 0, 130].map((cx, i) => <circle key={i} cx={cx} cy={86} r={16} fill={i === 1 ? "#a3182c" : "#2a6ad0"} />)}
        {[-220, -60, 60, 220].map((cx, i) => <circle key={i} cx={cx} cy={i % 3 ? -176 : -126} r={14} fill="#fff6d0" />)}
        <path d="M-200,60 L-220,-120 L-130,-20 L-60,-170 L0,-40 L60,-170 L130,-20 L220,-120 L200,60Z" fill="url(#gShadeR)" opacity={0.4} />
      </g>
      {split > 0.02 && <path d={`M0,-60 L-8,-10 L6,30 L-6,110`} stroke="#fff4c0" strokeWidth={4} fill="none" opacity={0.8} />}
    </g>
  );
  return (
    <g transform={`translate(${x},${y}) scale(${s}) rotate(${Math.sin(t * 1.5) * 2})`}>
      <circle cx={0} cy={0} r={420} fill="url(#rHot)" opacity={0.5 * glow} />
      {half(-1)}
      {half(1)}
      {/* glimt */}
      {[0, 1, 2].map((i) => {
        const k = (t * 1.3 + i * 0.33) % 1;
        const px = -200 + i * 200, py = -150 + i * 40;
        return (
          <g key={i} transform={`translate(${px},${py}) scale(${Math.sin(k * Math.PI)}) rotate(${t * 90})`}>
            <path d="M0,-40 L8,-8 L40,0 L8,8 L0,40 L-8,8 L-40,0 L-8,-8Z" fill="#fff" />
          </g>
        );
      })}
    </g>
  );
};

/** Guldregn: mønter/gnister der falder (kun i x<seam) */
export const GoldRain: React.FC<{ t: number; at: number; x0: number; x1: number; strength: number }> = ({ t, at, x0, x1, strength }) => {
  if (strength <= 0.01) return null;
  return (
    <g opacity={strength}>
      {Array.from({ length: 60 }).map((_, i) => {
        const sp = 500 + rnd("gs" + i) * 700;
        const y = 300 + ((t - at) * sp + rnd("gy" + i) * 1500) % 1600;
        const x = x0 + rnd("gx" + i) * (x1 - x0) + Math.sin(t * 2 + i) * 20;
        const r = 8 + rnd("gr" + i) * 14;
        return (
          <g key={i} transform={`translate(${x},${y}) scale(${Math.abs(Math.cos(t * 6 + i))},1)`}>
            <circle r={r} fill="url(#gGold)" />
            <circle r={r * 0.5} fill="#fff6d0" opacity={0.6} />
          </g>
        );
      })}
    </g>
  );
};

/** Lys-pil "denne vej" på gulvet (af små pærer) */
export const LightArrow: React.FC<{ x: number; y: number; t: number; at: number }> = ({ x, y, t, at }) => {
  const k = clamp((t - at) / 0.6);
  if (k <= 0) return null;
  const pts: [number, number][] = [];
  for (let i = 0; i < 12; i++) pts.push([-i * 40, 0]);
  pts.push([-380, -60], [-360, 60], [-410, -30], [-400, 30]);
  return (
    <g transform={`translate(${x},${y})`} opacity={1 - clamp((t - at - 2.2) / 0.5)}>
      {pts.map(([px, py], i) => {
        const on = i / pts.length < k * 1.2;
        return on ? (
          <g key={i}>
            <circle cx={px} cy={py} r={34} fill="url(#rHot)" opacity={0.5} />
            <circle cx={px} cy={py} r={7} fill="#fff4d0" />
          </g>
        ) : null;
      })}
    </g>
  );
};

export const fadeIO = (t: number, a: number, b: number, f = 0.25) => smooth((t - a) / f) * (1 - smooth((t - b) / f));
