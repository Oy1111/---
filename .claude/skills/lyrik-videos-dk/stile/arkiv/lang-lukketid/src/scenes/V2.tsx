import React from "react";
import { C, P2, backOut, clamp, easeInOut, easeOut, inv, lerp, mix, on, poly, pulse, rng } from "../lib";
import { at } from "../data/timing";
import { Cam, Frame, SP, handheld } from "../engine/Scene";
import { Bokeh, Dust, Glint, Halo, Haze, Moon, Sparks, StarTrails, Trail } from "../engine/Light";
import { Sky } from "../engine/City";
import { Figure, POSES } from "../engine/Figure";

/* ───────────── S7 · DRYP: portræt – diamant-glimt spreder sig over jakken som skoldkopper ───────────── */
export const S7Dryp: React.FC<SP> = ({ t, lt }) => {
  const dryp = at("dryp", 6);
  const spredt = at("spredt", 6);
  const krop = at("krop", 6);
  const skold = at("skoldkopper", 6);
  const r = rng(71);
  const spots = Array.from({ length: 46 }).map((_, i) => {
    const big = i < 14;
    const x = 540 + (r() - 0.5) * (big ? 360 : 420);
    const y = 1110 + r() * 470;
    const t0 = i < 6 ? dryp + i * 0.1 : i < 14 ? spredt + (i - 6) * 0.06 : i < 22 ? krop + (i - 14) * 0.03 : skold + (i - 22) * 0.012;
    return { x, y, t0, s: big ? 18 + r() * 16 : 8 + r() * 10, rot: r() * 90, red: i >= 22 && r() < 0.5 };
  });
  const drips = Array.from({ length: 9 }).map((_, i) => ({ x: 60 + i * 120 + (r() - 0.5) * 50, sp: 0.6 + r() * 0.8, w: 6 + r() * 10, t0: dryp + r() * 0.3 }));
  const push = easeInOut(inv(dryp - 0.2, skold + 0.4, t));
  const hh = handheld(t, 0.7, 540, lerp(1000, 1150, push));
  return (
    <Frame>
      <Cam c={{ z: lerp(1.0, 1.12, push), ...hh }}>
        <rect x={-200} y={-200} width={1480} height={2320} fill="#05070e" />
        {/* stor uskarp by bag ham */}
        {Array.from({ length: 34 }).map((_, i) => (
          <Bokeh key={i} x={((i * 331) % 1200) - 60} y={300 + ((i * 197) % 1200)} r={40 + ((i * 13) % 70)} color={i % 4 === 0 ? C.red : i % 4 === 1 ? C.sodium : i % 4 === 2 ? "#9ec8ff" : C.amber} op={0.35} />
        ))}
        {/* uskarpe striber bag ham */}
        <g filter="url(#dof14)" opacity={0.8}>
          <Trail fn={(u) => [lerp(-200, 1300, u), 1300 + u * 60]} u0={0} u1={1} w={14} color={C.red} glow={1} />
          <Trail fn={(u) => [lerp(1300, -200, u), 1380 - u * 40]} u0={0} u1={1} w={14} color="#eaf4ff" glow={1} />
        </g>
        <Halo x={760} y={760} r={700} color={C.amber} op={0.25} />
        {/* gulddråber der løber ned (DRYP) */}
        {drips.map((d, i) => {
          const k = t - d.t0;
          if (k < 0) return null;
          const len = Math.min(1700, k * 900 * d.sp);
          return (
            <g key={i} style={{ mixBlendMode: "screen" }}>
              <rect x={d.x - d.w / 2} y={-50} width={d.w} height={len} rx={d.w / 2} fill={C.gold} opacity={0.5} filter="url(#glow3)" />
              <circle cx={d.x} cy={len - 50} r={d.w * 0.9} fill="#fff1c0" />
            </g>
          );
        })}
        <Figure x={540} y={2380} s={1.62} pose={{ ...POSES.stand, armL: [12, 4], armR: [12, 4] }} rim={C.amber} rim2="#9ec8ff" chain={0.6 + pulse(t, krop, 2) * 0.4} />
        {/* glimt på jakken */}
        {spots.map((sp, i) => {
          const k = t - sp.t0;
          if (k < 0) return null;
          const tw = 0.75 + 0.25 * Math.sin(t * 9 + i);
          const s = sp.s * (k < 0.12 ? 1 + (1 - k / 0.12) * 1.4 : tw);
          return <Glint key={i} x={sp.x} y={sp.y} s={s} color={sp.red ? "#ff8a7a" : i % 3 === 0 ? "#ffffff" : C.gold} rot={sp.rot + t * 20} />;
        })}
        <Dust t={t} n={40} color="#ffe7b0" />
      </Cam>
    </Frame>
  );
};

/* Capri-Sun-pose (egen tegning: sølvpose med krympede kanter, sugerør i hjørnet, navnet som tekst – ikke mærkets logo) */
const Pouch: React.FC<{ t: number; sweep: number; juice: number; squeeze: number }> = ({ t, sweep, juice, squeeze }) => {
  const W2 = 112;
  const H = 350;
  // flad stand-pose: lige forsegling foroven, siderne buer let ud mod bunden, bred bundfold
  const outline = `M${-W2 + 6},-${H} L${W2 - 6},-${H} Q${W2 + 4},-${H * 0.55} ${W2 + 16},-46 Q${W2 + 16},0 ${W2 - 16},8 Q0,20 ${-W2 + 16},8 Q${-W2 - 16},0 ${-W2 - 16},-46 Q${-W2 - 4},-${H * 0.55} ${-W2 + 6},-${H}Z`;
  return (
    <g transform={`scale(${1 - squeeze * 0.06},${1 + squeeze * 0.02})`}>
      <defs>
        <linearGradient id="gFoil" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#3a3f4c" />
          <stop offset="0.18" stopColor="#c9d0dc" />
          <stop offset="0.32" stopColor="#f4f7fc" />
          <stop offset="0.5" stopColor="#8f97a8" />
          <stop offset="0.7" stopColor="#d9dee8" />
          <stop offset="0.88" stopColor="#6d7486" />
          <stop offset="1" stopColor="#2c303b" />
        </linearGradient>
        <linearGradient id="gSweep" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#ffffff" stopOpacity="0" />
          <stop offset="0.5" stopColor="#fff6e0" stopOpacity="0.85" />
          <stop offset="1" stopColor="#ffffff" stopOpacity="0" />
        </linearGradient>
        <clipPath id="cpPouch">
          <path d={outline} />
        </clipPath>
      </defs>
      {/* skygge i kopholderen */}
      <ellipse cx={0} cy={8} rx={W2 + 10} ry={26} fill="#000" opacity={0.75} filter="url(#glow8)" />
      {/* sugerør (bag forsiden i toppen, stikker op i højre hjørne) */}
      <g transform={`translate(${W2 - 38},-${H - 10}) rotate(14)`}>
        <rect x={-7} y={-150} width={14} height={190} rx={4} fill="#f2efe6" opacity={0.92} />
        <rect x={-4} y={-150 + 150 * (1 - juice)} width={8} height={150 * juice} fill="#ff9a2e" opacity={0.95} />
        <rect x={-7} y={-150} width={4} height={190} fill="#ffffff" opacity={0.7} />
        <path d="M-7,-112 L7,-112 M-7,-106 L7,-106 M-7,-100 L7,-100" stroke="#cfc9b8" strokeWidth={2} />
      </g>
      {/* selve posen */}
      <path d={outline} fill="url(#gFoil)" />
      <g clipPath="url(#cpPouch)">
        {/* rynker i folien */}
        {[-70, -32, 12, 48, 84].map((x, i) => (
          <path key={i} d={`M${x},-${H - 30} Q${x + 14 * Math.sin(i * 2.1)},-${H / 2} ${x - 8},-20`} stroke={i % 2 ? "#ffffff" : "#3b404d"} strokeWidth={i % 2 ? 4 : 3} opacity={0.35} fill="none" />
        ))}
        {/* navy etiket med navnet, egen sol og appelsinskive */}
        <rect x={-W2 + 10} y={-250} width={2 * W2 - 20} height={148} rx={18} fill="#14284a" />
        <rect x={-W2 + 10} y={-250} width={2 * W2 - 20} height={148} rx={18} fill="none" stroke="#2f4f86" strokeWidth={3} />
        <g transform="translate(-52,-212) scale(0.8)">
          <circle r={20} fill={C.amber} />
          {Array.from({ length: 10 }).map((_, i) => {
            const a = (i / 10) * Math.PI * 2 + t * 0.6;
            return <line key={i} x1={Math.cos(a) * 26} y1={Math.sin(a) * 26} x2={Math.cos(a) * 36} y2={Math.sin(a) * 36} stroke={C.gold} strokeWidth={4} strokeLinecap="round" />;
          })}
        </g>
        <text x={0} y={-132} textAnchor="middle" fontFamily="Playfair, Georgia, serif" fontStyle="italic" fontWeight={700} fontSize={44} textLength={172} lengthAdjust="spacingAndGlyphs" fill="#fff7e8">
          Capri-Sun
        </text>
        <g transform="translate(52,-40)">
          <circle r={42} fill="#ff8a1f" />
          <circle r={34} fill="#ffc15a" />
          {Array.from({ length: 8 }).map((_, i) => {
            const a = (i / 8) * Math.PI * 2;
            return <line key={i} x1={0} y1={0} x2={Math.cos(a) * 34} y2={Math.sin(a) * 34} stroke="#ff9a2e" strokeWidth={3} />;
          })}
          <circle r={6} fill="#fff1c9" />
        </g>
        {/* krympet forsegling i toppen */}
        <rect x={-W2 - 10} y={-H} width={2 * W2 + 20} height={30} fill="#d7dce6" opacity={0.6} />
        {Array.from({ length: 30 }).map((_, i) => (
          <line key={i} x1={-W2 + i * 7.6} y1={-H} x2={-W2 + i * 7.6} y2={-H + 30} stroke="#6d7486" strokeWidth={2} opacity={0.7} />
        ))}
        {/* krympede side-forseglinger */}
        {[-1, 1].map((s) => (
          <g key={s}>
            <path d={`M${s * (W2 - 6)},-${H} Q${s * (W2 + 4)},-${H * 0.55} ${s * (W2 + 16)},-46`} stroke="#e6ebf3" strokeWidth={22} fill="none" opacity={0.35} />
            {Array.from({ length: 26 }).map((_, i) => {
              const y = -H + 10 + i * ((H - 60) / 26);
              const k = (y + H) / (H - 46);
              const x = s * (W2 - 6 + 22 * k * k);
              return <line key={i} x1={x - s * 10} y1={y} x2={x + s * 2} y2={y + 4} stroke="#6d7486" strokeWidth={2} opacity={0.6} />;
            })}
          </g>
        ))}
        {/* bundfold */}
        <path d={`M${-W2 + 8},-34 Q0,-10 ${W2 - 8},-34`} stroke="#ffffff" strokeWidth={4} opacity={0.4} fill="none" />
        <path d={`M${-W2 + 8},-28 Q0,-4 ${W2 - 8},-28`} stroke="#2a2e38" strokeWidth={4} opacity={0.5} fill="none" />
        {/* lys fra forbikørende gadelamper glider hen over folien */}
        <rect x={lerp(-W2 - 160, W2 + 40, sweep)} y={-H - 20} width={120} height={H + 60} fill="url(#gSweep)" transform="skewX(-18)" style={{ mixBlendMode: "screen" }} />
        {/* rav kantlys fra instrumentbrættet */}
        <path d={`M${W2},-${H} L${W2 + 4},-40`} stroke={C.amber} strokeWidth={8} opacity={0.7} />
        {/* kondens-dråber */}
        {[[-74, -290], [-58, -70], [-86, -150], [30, -300], [84, -230], [70, -110]].map(([x, y], i) => (
          <g key={i}>
            <circle cx={x} cy={y} r={4 + (i % 3)} fill="#eef4ff" opacity={0.75} />
            <circle cx={x - 1.5} cy={y - 1.5} r={1.6} fill="#ffffff" />
          </g>
        ))}
      </g>
      <path d={outline} fill="none" stroke="#e9eef7" strokeWidth={3} opacity={0.6} />
    </g>
  );
};

/* ───────────── S8 · KOPHOLDER: i bilen om natten – damp fra lungen, en sølvpose i kopholderen ───────────── */
export const S8Kop: React.FC<SP> = ({ t, lt }) => {
  const hvaes = at("hvæs", 7);
  const lunge = at("lunge,", 7);
  const capri = at("capri-sun", 7);
  const kop = at("kopholder", 7);
  const VP: P2 = [560, 560];
  const r = rng(81);
  // byens lys strømmer forbi forruden (radiale striber fra forsvindingspunktet)
  const streaks = Array.from({ length: 34 }).map(() => {
    const a = (r() - 0.5) * Math.PI * 0.95 + (r() < 0.5 ? 0 : Math.PI);
    return { a, c: r() < 0.4 ? C.sodium : r() < 0.7 ? C.red : "#dfefff", sp: 0.5 + r(), ph: r(), w: 3 + r() * 6 };
  });
  const steamK = easeOut(inv(hvaes - 0.05, lunge + 0.8, t));
  const glint = pulse(t, kop, 2.5);
  const hh = handheld(t, 1.2, 540, 960);
  const push = easeInOut(inv(capri - 0.1, capri + 0.5, t));
  const drop = backOut(clamp((t - (capri - 0.12)) / 0.34));
  const sweep = clamp((t - capri - 0.15) / 0.55);
  const juice = easeOut(inv(kop + 0.05, kop + 0.45, t));
  const squeeze = Math.sin(clamp((t - kop) / 0.3) * Math.PI) * on(t, kop, 0.05);
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.012 + push * 0.36, x: hh.x + push * 250, y: hh.y + Math.sin(t * 13) * 1.5 + push * 330, rot: hh.rot }}>
        {/* udsigt gennem forruden */}
        <Sky horizon={640} top="#05070f" mid="#0d1832" bot="#2d3a64" />
        <g>
          {streaks.map((s, i) => {
            const fn = (u: number): P2 => {
              const d = 40 + Math.pow(u, 1.7) * 900;
              return [VP[0] + Math.cos(s.a) * d, VP[1] + Math.sin(s.a) * d * 0.55];
            };
            const head = (lt * s.sp * 0.6 + s.ph) % 1;
            return <Trail key={i} fn={fn} u0={Math.max(0, head - 0.6)} u1={head} w={(u) => s.w * (0.3 + u)} color={s.c} glow={0.8} op={0.8} />;
          })}
        </g>
        <Halo x={VP[0]} y={VP[1]} r={260} color={C.sodium} op={0.35} />
        {/* forrudens ramme + tag */}
        <path d="M-200,-200 L1280,-200 L1280,330 Q540,250 -200,330Z" fill="#04050a" />
        <path d="M-200,330 Q540,250 1280,330" stroke="#1b2133" strokeWidth={10} fill="none" />
        <path d="M-200,-200 L130,330 L-200,900Z" fill="#05060b" />
        <path d="M1280,-200 L950,330 L1280,900Z" fill="#05060b" />
        {/* bakspejl */}
        <rect x={470} y={300} width={180} height={64} rx={20} fill="#080a12" stroke="#262c3e" strokeWidth={4} />
        {/* instrumentbræt */}
        <path d="M-200,880 Q540,760 1280,880 L1280,2200 L-200,2200Z" fill="#090b12" />
        <path d="M-200,880 Q540,760 1280,880" stroke="#2a3044" strokeWidth={6} fill="none" />
        <path d="M-200,880 Q540,760 1280,880" stroke={C.amber} strokeWidth={2} fill="none" opacity={0.4} />
        {/* infotainment-skærm med rute */}
        <rect x={860} y={930} width={250} height={150} rx={14} fill="#05080f" stroke="#2a3044" strokeWidth={4} />
        <path d="M880,1060 Q930,1000 980,1020 T1090,950" stroke={C.cyan} strokeWidth={5} fill="none" opacity={0.85} />
        <circle cx={1090} cy={950} r={9} fill={C.red} />
        <rect x={860} y={930} width={250} height={150} rx={14} fill={C.cyan} opacity={0.06} />
        <Halo x={985} y={1005} r={220} color={C.cyan} op={0.18} />
        {/* ventiler */}
        {[0, 1, 2, 3, 4].map((i) => (
          <rect key={i} x={640} y={1100 + i * 16} width={170} height={7} rx={3} fill="#151a26" />
        ))}
        {/* ratnav til venstre */}
        <g>
          <circle cx={140} cy={1250} r={330} fill="none" stroke="#0e1018" strokeWidth={70} />
          <circle cx={140} cy={1250} r={330} fill="none" stroke={C.amber} strokeWidth={5} opacity={0.55} strokeDasharray="420 1700" strokeDashoffset={-120} />
          <circle cx={140} cy={1250} r={296} fill="none" stroke="#2a3044" strokeWidth={3} opacity={0.8} />
          <circle cx={140} cy={1250} r={90} fill="#0b0d14" stroke="#2a3044" strokeWidth={4} />
          {/* hånd på rattet */}
          <ellipse cx={420} cy={1150} rx={60} ry={80} fill="#0a0c12" stroke={C.amber} strokeOpacity={0.5} strokeWidth={4} transform="rotate(-25 420 1150)" />
        </g>
        {/* instrumenter */}
        {[{ x: 540, y: 1000, rr: 95, v: 0.55 + 0.05 * Math.sin(t * 2) }, { x: 760, y: 1010, rr: 80, v: 0.35 }].map((g, i) => (
          <g key={i}>
            <circle cx={g.x} cy={g.y} r={g.rr} fill="#05060a" stroke="#2a3044" strokeWidth={5} />
            <path d={`M${g.x - g.rr * 0.8},${g.y + g.rr * 0.45} A${g.rr * 0.92},${g.rr * 0.92} 0 1 1 ${g.x + g.rr * 0.8},${g.y + g.rr * 0.45}`} fill="none" stroke={C.amber} strokeWidth={5} opacity={0.6} strokeDasharray="4 10" />
            <line x1={g.x} y1={g.y} x2={g.x + Math.cos(Math.PI * (0.8 + g.v * 1.4)) * g.rr * 0.8} y2={g.y + Math.sin(Math.PI * (0.8 + g.v * 1.4)) * g.rr * 0.8} stroke={C.red} strokeWidth={6} strokeLinecap="round" />
            <Halo x={g.x} y={g.y} r={g.rr * 1.6} color={C.amber} op={0.25} />
          </g>
        ))}
        {/* damp fra lungen: en blød sky der pustes ud fra førersædet og driver hen over forruden */}
        <g style={{ mixBlendMode: "screen" }} opacity={steamK * (1 - 0.4 * clamp(t - kop))} filter="url(#glow20)">
          {Array.from({ length: 26 }).map((_, i) => {
            const u = i / 25;
            const age = clamp((steamK - u * 0.75) / 0.25);
            if (age <= 0) return null;
            const px = lerp(120, 880, u) + Math.sin(t * 0.8 + i * 1.7) * 40;
            const py = lerp(820, 470, Math.pow(u, 0.8)) + Math.sin(u * 7 + t * 0.6) * 70 - age * 30;
            const rr = (60 + u * 140) * (0.5 + 0.5 * age);
            return <ellipse key={i} cx={px} cy={py} rx={rr} ry={rr * 0.7} fill="#dfe8f6" opacity={0.22 - u * 0.1} />;
          })}
        </g>
        {/* silkestriber i dampen (lang lukketid) */}
        <g style={{ mixBlendMode: "screen" }} opacity={steamK * 0.7}>
          {[0, 1, 2].map((i) => (
            <Trail
              key={i}
              fn={(u) => [lerp(140, 860, u) + Math.sin(u * 9 + i * 2 + t * 0.5) * 40, lerp(800 + i * 30, 480 - i * 40, u) + Math.sin(u * 5 + i + t * 0.4) * 60]}
              u0={0}
              u1={clamp(steamK * 1.1)}
              w={(u) => 3 + u * 4}
              color="#f2f6ff"
              glow={0.7}
              op={0.45}
              n={50}
            />
          ))}
        </g>
        {/* midterkonsol med kopholder */}
        <path d="M620,1980 L700,1360 L1020,1360 L1140,1980Z" fill="#0d1018" stroke="#232a3c" strokeWidth={4} />
        <ellipse cx={870} cy={1560} rx={120} ry={46} fill="#030407" stroke={C.amber} strokeWidth={4 + glint * 6} opacity={0.9} />
        <ellipse cx={870} cy={1560} rx={120} ry={46} fill="none" stroke={C.amber} strokeWidth={14} opacity={0.25 + glint * 0.6} filter="url(#glow8)" />
        {/* Capri-Sun falder ned i kopholderen på CAPRI-SUN */}
        {t > capri - 0.1 && (
          <g transform={`translate(870,${1575 - (1 - drop) * 1750}) rotate(${-5 + (1 - drop) * 18})`}>
            <Pouch t={t} sweep={sweep} juice={juice} squeeze={squeeze} />
            <Glint x={-60} y={-300} s={18 + glint * 70} color="#ffffff" />
          </g>
        )}
        {/* kopholderens forkant foran posen */}
        <path d="M750,1575 Q870,1625 990,1575" stroke={C.amber} strokeWidth={5} fill="none" opacity={0.9} />
        <Dust t={t} n={30} area={[0, 300, 1080, 800]} color="#cfd8ea" op={0.4} />
      </Cam>
    </Frame>
  );
};

/* ───────────── S9 · ORIGAMI: en trane foldet af sedler, lyspen tegner tranen i luften ───────────── */
const Note: React.FC<{ x: number; y: number; w: number; h: number; rot?: number; fold?: number }> = ({ x, y, w, h, rot = 0, fold = 0 }) => {
  // fold 0..1: øverste halvdel klapper ned over den nederste
  const top = 1 - 2 * fold;
  return (
    <g transform={`translate(${x},${y}) rotate(${rot})`}>
      <g>
        <rect x={-w / 2} y={0} width={w} height={h / 2} fill="#c9d6b4" stroke="#7f8f6a" strokeWidth={2} />
        <ellipse cx={-w * 0.25} cy={h * 0.25} rx={w * 0.12} ry={h * 0.16} fill="none" stroke="#6f7f5c" strokeWidth={3} />
        <text x={w * 0.3} y={h * 0.38} fontFamily="Anton" fontSize={h * 0.22} fill="#4e5c3e" textAnchor="middle">1000</text>
      </g>
      <g transform={`scale(1,${top})`}>
        <rect x={-w / 2} y={-h / 2} width={w} height={h / 2} fill={top > 0 ? "#d6e2c1" : "#aebd96"} stroke="#7f8f6a" strokeWidth={2} />
        {top > 0 &&
          Array.from({ length: 5 }).map((_, i) => <path key={i} d={`M${-w / 2 + 10},${-h / 2 + 12 + i * 10} q${w / 4},-8 ${w / 2},0 t${w / 2 - 20},0`} stroke="#8fa076" strokeWidth={2} fill="none" />)}
      </g>
    </g>
  );
};

export const S9Origami: React.FC<SP> = ({ t, lt }) => {
  const ori = at("origami:", 8);
  const papir = at("papir", 8);
  const foldet = at("foldet", 8);
  // lyspen-trane (kontur i luften)
  const crane: P2[] = [
    [165, 770], [238, 698], [478, 982], [620, 560], [595, 883], [790, 610], [670, 980], [905, 688], [700, 1040], [560, 1120], [440, 1035], [255, 738], [165, 770],
  ];
  const facets: [P2[], number][] = [
    [[[490, 965], [620, 560], [590, 950]], 0.5],
    [[[670, 980], [905, 688], [700, 1040]], 0.68],
    [[[478, 982], [238, 698], [255, 738], [440, 1035]], 0.45],
    [[[238, 698], [165, 770], [255, 738]], 0.62],
    [[[478, 982], [560, 975], [560, 1120], [440, 1035]], 0.6],
    [[[560, 975], [670, 980], [700, 1040], [560, 1120]], 0.82],
    [[[540, 960], [790, 610], [670, 980]], 0.95],
  ];
  const crK = easeInOut(inv(ori - 0.05, ori + 0.9, t));
  const cranePath = (u: number): P2 => {
    const n = crane.length - 1;
    const f = clamp(u) * n;
    const i = Math.min(n - 1, Math.floor(f));
    const k = f - i;
    return [lerp(crane[i][0], crane[i + 1][0], k), lerp(crane[i][1], crane[i + 1][1], k)];
  };
  const fold = easeInOut(inv(foldet - 0.05, foldet + 0.3, t));
  const fan = easeOut(inv(papir - 0.1, papir + 0.3, t));
  const hh = handheld(t, 0.6, 540, 1080);
  const facet = (pts: P2[], shade: number, key: string) => <path key={key} d={poly(pts, true)} fill={mix("#a9b893", "#e6efd2", shade)} stroke="#6f7f5c" strokeWidth={2} />;
  return (
    <Frame>
      <Cam c={{ z: 1.04 + lt * 0.02, ...hh }}>
        <rect x={-200} y={-200} width={1480} height={2320} fill="#05070d" />
        <Halo x={540} y={1250} r={900} color={C.sodium} op={0.22} />
        {/* bord (mørkt træ) med lyskegle */}
        <path d="M-200,1350 L1280,1350 L1280,2200 L-200,2200Z" fill="#120d0b" />
        {Array.from({ length: 14 }).map((_, i) => (
          <path key={i} d={`M-200,${1380 + i * 55} Q540,${1360 + i * 58} 1280,${1385 + i * 55}`} stroke="#1d1511" strokeWidth={6} fill="none" />
        ))}
        <ellipse cx={540} cy={1560} rx={520} ry={160} fill={C.sodium} opacity={0.14} filter="url(#glow20)" />
        {/* sedler i en vifte */}
        {[0, 1, 2, 3, 4].map((i) => (
          <Note key={i} x={300 + i * 22 * fan} y={1700 - i * 8} w={300} h={150} rot={-30 + i * 14 * fan} />
        ))}
        {/* seddel der foldes på FOLDET */}
        <Note x={790} y={1690} w={320} h={160} rot={8} fold={fold} />
        {/* tranen af sedler (facetter, samme form som lys-tranen) */}
        <g transform={`translate(540,${1500 + Math.sin(t * 1.4) * 6}) scale(0.36) translate(-540,-1000)`}>
          <ellipse cx={540} cy={1180} rx={300} ry={40} fill="#000" opacity={0.6} filter="url(#glow20)" />
          {facets.map(([p, s], i) => facet(p, s, "f" + i))}
          <text x={650} y={820} fontFamily="Anton" fontSize={60} fill="#4e5c3e" transform="rotate(-54 650 820)">1000</text>
        </g>
        {/* lyspen tegner tranen i luften – fladerne gløder svagt, når den er tegnet færdig */}
        <g opacity={clamp((crK - 0.85) / 0.15) * 0.9} style={{ mixBlendMode: "screen" }}>
          {facets.map(([p, s], i) => (
            <path key={i} d={poly(p, true)} fill={C.gold} opacity={0.04 + s * 0.08} />
          ))}
          <path d="M540,960 L670,980 M478,982 L560,975 L560,1120" stroke={C.gold} strokeWidth={3} opacity={0.6} fill="none" />
        </g>
        <Trail fn={cranePath} u0={0} u1={crK} w={10} color={C.gold} glow={1.8} head={crK < 0.99} n={90} />
        {t > ori + 0.95 && <Glint x={165} y={770} s={50 * pulse(t, ori + 0.95, 2.5) + 14} color={C.gold} />}
        <Dust t={t} n={36} area={[0, 500, 1080, 1200]} />
      </Cam>
    </Frame>
  );
};

/* ───────────── S10 · IMITERE: crewet i en tunnel – kolde kopier forsøger at efterligne dem ───────────── */
export const S10Imitere: React.FC<SP> = ({ t, lt }) => {
  const lagde = at("lagde", 9);
  const imit = at("imitere", 9);
  const hold = at("holdet", 9);
  const VP: P2 = [540, 980];
  const laid = easeOut(inv(lagde - 0.05, lagde + 0.6, t));
  const cop = on(t, imit, 0.15);
  const gold = pulse(t, hold, 2.2);
  const crew = [
    { x: 300, s: 0.6, pose: { ...POSES.stand, armL: [14, 30] as [number, number], armR: [8, 4] as [number, number] } },
    { x: 540, s: 0.68, pose: POSES.pockets },
    { x: 780, s: 0.6, pose: { ...POSES.stand, armL: [8, 4] as [number, number], armR: [14, 30] as [number, number] } },
  ];
  const hh = handheld(t, 0.5, 540, 1000);
  const r = rng(101);
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.015, ...hh }}>
        <rect x={-200} y={-200} width={1480} height={2320} fill="#06070c" />
        {/* tunnel i perspektiv */}
        {Array.from({ length: 12 }).map((_, i) => {
          const k = Math.pow(0.78, i);
          const w = 1500 * k;
          const h = 1500 * k;
          return <rect key={i} x={VP[0] - w / 2} y={VP[1] - h * 0.62} width={w} height={h} fill="none" stroke="#141a26" strokeWidth={30 * k + 2} />;
        })}
        {/* vægfliser + lysrør */}
        {[-1, 1].map((s) => (
          <g key={s}>
            <path d={`M${VP[0] + s * 750},${VP[1] - 930} L${VP[0] + s * 10},${VP[1] - 8} L${VP[0] + s * 10},${VP[1] + 6} L${VP[0] + s * 750},${VP[1] + 560}Z`} fill={s < 0 ? "#0f1420" : "#121827"} />
            {Array.from({ length: 10 }).map((_, i) => {
              const k = Math.pow(0.78, i);
              const x = VP[0] + s * 700 * k;
              const y = VP[1] - 760 * k;
              return <Halo key={i} x={x} y={y} r={160 * k + 20} color="#ffd08a" op={0.85} />;
            })}
          </g>
        ))}
        {/* bilernes striber gennem tunnelen bag crewet */}
        {[0, 1, 2, 3].map((i) => (
          <Trail key={i} fn={(u) => [lerp(-200 + i * 30, VP[0] - 20 + i * 12, Math.pow(u, 0.6)), lerp(1500 + i * 30, VP[1] + 4, Math.pow(u, 0.6))]} u0={0} u1={1} w={(u) => lerp(16, 2, u)} color={i < 2 ? C.red : "#eaf4ff"} glow={1} />
        ))}
        {[0, 1].map((i) => (
          <Trail key={"r" + i} fn={(u) => [lerp(1280 - i * 40, VP[0] + 20 - i * 10, Math.pow(u, 0.6)), lerp(1500 + i * 30, VP[1] + 4, Math.pow(u, 0.6))]} u0={0} u1={1} w={(u) => lerp(16, 2, u)} color="#eaf4ff" glow={1} />
        ))}
        {/* gulv */}
        <path d={`M-200,1520 L${VP[0]},${VP[1]} L1280,1520 L1280,2200 L-200,2200Z`} fill="#090b12" opacity={0.9} />
        {/* lydspor "lagt" ned på gulvet (LAGDE DEN) */}
        <Trail fn={(u) => [lerp(-60, 1140, u), 1790 + Math.sin(u * 40) * 26 * Math.sin(u * 3.1) + Math.sin(u * 97) * 8]} u0={0} u1={laid} w={7} color={C.gold} glow={1.4} head={laid < 0.99} n={120} />
        {/* kopierne (kolde spøgelser, forskudt og hakkende) */}
        {cop > 0 &&
          [1, 2, 3].map((k) =>
            crew.map((c, i) => {
              const jx = (r() - 0.5) * 18 * Math.sin(t * 17 + k);
              return <Figure key={`${k}-${i}`} x={c.x + k * 54 + jx} y={1760 - k * 16} s={c.s * (1 - k * 0.04)} pose={c.pose} ghost="#7fb6ff" op={(0.26 - k * 0.05) * cop} />;
            }),
          )}
        {/* crewet */}
        {crew.map((c, i) => (
          <Figure key={i} x={c.x} y={1760} s={c.s} pose={c.pose} rim={mix(C.amber, C.gold, gold)} rim2="#bcd6ff" chain={i === 1 ? 0.6 + gold * 0.4 : 0} />
        ))}
        {gold > 0.05 && <Halo x={540} y={1400} r={700} color={C.gold} op={gold * 0.4} />}
        <Haze t={t} y={1100} op={0.12} color="#ffd08a" />
      </Cam>
    </Frame>
  );
};

/* ───────────── S11 · VARM: stålulds-gnister i en kugle omkring ham ───────────── */
export const S11Varm: React.FC<SP> = ({ t, lt }) => {
  const sp = at("spørger,", 10);
  const varm = at("varm", 10);
  const tiden = at("tiden", 10);
  const burst = pulse(t, varm, 2.2);
  const orbK = easeOut(inv(varm - 0.6, varm + 0.1, t));
  const qK = easeOut(inv(sp - 0.05, sp + 0.5, t));
  const q = (u: number): P2 => {
    // ? tegnet i luften
    if (u < 0.75) {
      const a = lerp(Math.PI * 1.05, Math.PI * 2.45, u / 0.75);
      return [230 + Math.cos(a) * 70, 900 + Math.sin(a) * 70 + (u / 0.75) * 60];
    }
    return [235, lerp(1030, 1110, (u - 0.75) / 0.25)];
  };
  const hh = handheld(t, 0.6, 540, 1040);
  const cx = 540;
  const cy = 1260;
  const rings = 14;
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.02 + burst * 0.03, ...hh }}>
        <Sky horizon={1500} top="#03040a" mid="#0a1124" bot="#1d2440" />
        <StarTrails px={900} py={300} t={lt * 3 + 3} n={60} rMax={900} op={0.5} />
        {/* industriel kaj i baggrunden */}
        {Array.from({ length: 12 }).map((_, i) => {
          const x = -100 + i * 110;
          const h = 160 + ((i * 73) % 200);
          return <rect key={i} x={x} y={1500 - h} width={100} height={h} fill="#0b0f1b" />;
        })}
        <rect x={-200} y={1500} width={1480} height={700} fill="#07090f" />
        {/* stålulds-kugle: spor i ringe omkring ham */}
        <g style={{ mixBlendMode: "screen" }} opacity={orbK}>
          {Array.from({ length: rings }).map((_, i) => {
            const tilt = (i / rings) * Math.PI;
            const R = 470 + burst * 60;
            const fn = (u: number): P2 => {
              const a = u * Math.PI * 2;
              const x = Math.cos(a) * R;
              const y = Math.sin(a) * R * Math.cos(tilt);
              return [cx + x * Math.cos(tilt * 0.3) - y * Math.sin(tilt * 0.3) * 0.2, cy + y];
            };
            return <Trail key={i} fn={fn} u0={0} u1={clamp(orbK * 1.05)} w={3 + (i % 3)} color={i % 4 === 0 ? "#fff0c8" : C.amber} glow={0.8} op={0.55} n={60} />;
          })}
        </g>
        <Sparks cx={cx} cy={cy} t={t} n={140} R={560} seed={9} op={orbK} burst={burst} />
        {/* gnister der hopper på jorden */}
        <Sparks cx={cx} cy={1620} t={t + 1} n={60} R={420} seed={13} op={orbK * 0.8} color="#ffcf86" />
        {/* refleks i våd jord */}
        <ellipse cx={cx} cy={1700} rx={560} ry={90} fill={C.amber} opacity={0.18 * orbK + burst * 0.15} filter="url(#glow20)" />
        <Halo x={cx} y={cy} r={760} color={C.amber} op={0.25 * orbK + burst * 0.4} />
        <Figure x={cx} y={1660} s={0.66} pose={{ ...POSES.wide, armR: [120, 20] }} rim={C.amber} rim2="#ffcf86" />
        {/* ? malet med lys på SPØRGER */}
        <Trail fn={q} u0={0} u1={qK} w={9} color={C.cyan} glow={1.4} head={qK < 0.99} op={1 - on(t, varm, 0.3) * 0.7} />
        {qK > 0.98 && <circle cx={236} cy={1160} r={11} fill={C.cyan} opacity={1 - on(t, varm, 0.3) * 0.7} />}
        {t > tiden && <Glint x={cx + 470} y={cy} s={40 * pulse(t, tiden, 3) + 8} color="#fff0c8" />}
      </Cam>
    </Frame>
  );
};

/* ───────────── S12 · SOLEN: solografi – solbuer over byen; han bliver "skoldet" (overeksponeret) ───────────── */
export const S12Solen: React.FC<SP> = ({ t, lt }) => {
  const sol = at("solen", 11);
  const vind = at("vinder,", 11);
  const klart = at("klart,", 11);
  const sk = at("skoldet", 11);
  const arcsK = easeInOut(inv(sol - 0.1, vind + 0.2, t));
  const burn = easeInOut(inv(sk - 0.05, sk + 0.55, t));
  const bright = on(t, klart, 0.3);
  const hh = handheld(t, 0.5, 540, 1000);
  const n = 16;
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.02 + burn * 0.08, ...hh }}>
        <defs>
          <linearGradient id="gSolSky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={mix("#0b1420", "#2a3a4a", bright)} />
            <stop offset="0.55" stopColor={mix("#1a3140", "#5a6a6a", bright)} />
            <stop offset="1" stopColor={mix("#3d4a4e", "#c79a60", bright)} />
          </linearGradient>
        </defs>
        <rect x={-200} y={-200} width={1480} height={2320} fill="url(#gSolSky)" />
        {/* solbuer (hver dag én bue) */}
        <g style={{ mixBlendMode: "screen" }}>
          {Array.from({ length: n }).map((_, i) => {
            const h = 520 + i * 32;
            const fn = (u: number): P2 => [lerp(-120, 1200, u), 1420 - Math.sin(u * Math.PI) * h];
            const gap = i % 5 === 3; // skyede dage = huller i buen
            return (
              <g key={i}>
                <Trail fn={fn} u0={0} u1={arcsK} w={5 + (i % 3) * 2} color={i === n - 1 ? "#fff6dc" : mix("#ffb347", "#ffe6a8", i / n)} glow={1.2} dash={gap ? 9 : 0} n={50} op={0.9} />
              </g>
            );
          })}
        </g>
        {/* solen selv på den højeste bue */}
        {(() => {
          const h = 520 + (n - 1) * 32;
          const u = arcsK;
          const x = lerp(-120, 1200, u);
          const y = 1420 - Math.sin(u * Math.PI) * h;
          return <Halo x={x} y={y} r={420 + burn * 900} color="#fff1c8" op={0.9} core />;
        })()}
        {/* by-silhuet + tag hvor han står */}
        <path d="M-200,1420 L-200,1300 L-40,1300 L-40,1220 L120,1220 L120,1340 L260,1340 L260,1180 L360,1180 L360,1290 L720,1290 L720,1150 L860,1150 L860,1260 L1000,1260 L1000,1200 L1280,1200 L1280,2200 L-200,2200Z" fill="#06080d" />
        <rect x={-200} y={1560} width={1480} height={700} fill="#05060a" />
        <rect x={-200} y={1556} width={1480} height={8} fill={C.amber} opacity={0.4 + bright * 0.4} />
        {/* vinderen: arme op */}
        <Figure x={540} y={1570} s={0.6} pose={t > vind - 0.15 ? POSES.armsUp : POSES.stand} rim="#fff1c8" rim2={C.amber} chain={0.5 + bright * 0.5} />
        {t > vind && <Glint x={540} y={1570 - 0.6 * 668} s={60 * pulse(t, vind, 2) + 14} color={C.gold} />}
        {/* varmeflimmer + overeksponering på SKOLDET */}
        {burn > 0 && (
          <>
            <rect x={-200} y={-200} width={1480} height={2320} fill="#fff4dc" opacity={burn * 0.85} style={{ mixBlendMode: "screen" }} />
            <rect x={-200} y={-200} width={1480} height={2320} fill="#ff7a2a" opacity={burn * 0.25} style={{ mixBlendMode: "multiply" }} />
          </>
        )}
      </Cam>
    </Frame>
  );
};

export { Haze, Moon };
