import React from "react";
import { C, P2, clamp, easeInOut, easeOut, inv, lerp, mix, on, poly, proj, pulse, rng } from "../lib";
import { at } from "../data/timing";
import { Cam, Frame, SP, handheld } from "../engine/Scene";
import { Bokeh, Dust, Glint, Halo, Haze, Moon, StarTrails, Trail } from "../engine/Light";
import { Sky, Street3D } from "../engine/City";
import { Figure, POSES, walkPose } from "../engine/Figure";

/** spøgelse der går (multipel eksponering: flere gennemsigtige kopier langs vejen) */
const Walker: React.FC<{ x: number; y: number; s: number; t: number; dir?: 1 | -1; speed?: number; copies?: number; color?: string; op?: number; kid?: boolean }> = ({
  x,
  y,
  s,
  t,
  dir = 1,
  speed = 120,
  copies = 5,
  color = C.ghost,
  op = 0.16,
  kid,
}) => (
  <g>
    {Array.from({ length: copies }).map((_, i) => {
      const tt = t - i * 0.12;
      const px = x + dir * tt * speed * s;
      return <Figure key={i} x={px} y={y} s={s} flip={dir < 0} pose={walkPose(tt * 1.6, kid)} ghost={color} op={op * (1 - i / copies)} kid={kid} blur />;
    })}
  </g>
);

const Bubble: React.FC<{ x: number; y: number; s: number; k: number; flip?: boolean }> = ({ x, y, s, k, flip }) => {
  if (k <= 0 || k >= 1) return null;
  const sc = s * (0.6 + easeOut(k * 2.5) * 0.5);
  const op = k < 0.6 ? 1 : 1 - (k - 0.6) / 0.4;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -sc : sc},${sc})`} opacity={op} style={{ mixBlendMode: "screen" }}>
      <path d="M-70,-60 Q-70,-100 -30,-100 L50,-100 Q90,-100 90,-60 L90,-30 Q90,10 50,10 L-10,10 L-40,40 L-35,10 Q-70,10 -70,-30Z" fill="none" stroke={C.cream} strokeWidth={6} opacity={0.8} />
      {[0, 1, 2].map((i) => (
        <circle key={i} cx={-25 + i * 35} cy={-45} r={8} fill={C.cream} opacity={0.8} />
      ))}
    </g>
  );
};

/* ───────────── S1 · GADEN: Mas står stille på midterstriben, byen suser forbi ───────────── */
export const S1Gaden: React.FC<SP> = ({ t, lt }) => {
  const cam = { x: 0, y: 1.45, z: -3 + lt * 0.55, f: 1150, cx: 540, cy: 1085 };
  const P = proj(cam);
  const bed = at("bedst'", 0);
  const snak = at("snak'", 0);
  const fl = pulse(t, bed, 2.5);
  const hh = handheld(t, 0.6);
  const ghostAt = (X: number, Z: number): [number, number, number] => {
    const p = P(X, 0, Z);
    return [p[0], p[1], 1.75 * cam.f / (Z - cam.z) / 1000];
  };
  const g1 = ghostAt(-9.2, 16);
  const g2 = ghostAt(9.4, 22);
  const g3 = ghostAt(-9.6, 34);
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.012, ...hh }}>
        <Sky horizon={1090} />
        <StarTrails px={540} py={690} t={lt * 3 + 3} rMax={1200} />
        <Moon x={540} y={690} r={38} />
        <Street3D cam={cam} t={lt + 0.4} litBoost={0.15} />
        <Walker x={g3[0]} y={g3[1]} s={g3[2]} t={lt} speed={60} />
        <Walker x={g1[0]} y={g1[1]} s={g1[2]} t={lt} dir={1} speed={70} />
        <Walker x={g2[0]} y={g2[1]} s={g2[2]} t={lt} dir={-1} speed={70} />
        <Bubble x={g1[0] + 90} y={g1[1] - g1[2] * 1150} s={g1[2] * 1.4} k={(t - snak + 0.05) / 0.9} />
        <Bubble x={g2[0] - 80} y={g2[1] - g2[2] * 1150} s={g2[2] * 1.4} k={(t - snak - 0.06) / 0.9} flip />
        {/* lysring bag Mas på BEDST' */}
        <g style={{ mixBlendMode: "screen" }} opacity={0.25 + fl * 0.75}>
          <ellipse cx={540} cy={1330} rx={250 + fl * 60} ry={420 + fl * 60} fill="none" stroke={C.amber} strokeWidth={8} filter="url(#glow8)" />
          <ellipse cx={540} cy={1330} rx={250 + fl * 60} ry={420 + fl * 60} fill="none" stroke="#fff3d6" strokeWidth={2.5} />
        </g>
        <Halo x={540} y={1330} r={520} color={C.amber} op={0.25 + fl * 0.5} />
        <Figure x={540} y={1755} s={0.7} pose={POSES.pockets} rim={mix(C.red, C.amber, fl)} rim2={mix("#dfefff", C.gold, fl)} chain={0.5 + fl * 0.5} />
        <Glint x={540} y={1755 - 0.7 * 668} s={30 + fl * 70} color={C.gold} op={0.4 + fl} rot={lt * 40} />
      </Cam>
    </Frame>
  );
};

/* ───────────── S2 · BAGLOMMEN: lys-rute bag ham; sider med bars falder ud af lommen ───────────── */
const Page: React.FC<{ x: number; y: number; rot: number; s: number; op?: number }> = ({ x, y, rot, s, op = 1 }) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`} opacity={op}>
    <rect x={-60} y={-78} width={120} height={156} rx={4} fill="#efe6d2" />
    <rect x={-60} y={-78} width={120} height={156} rx={4} fill="url(#gFadeDown)" opacity={0.25} />
    {Array.from({ length: 8 }).map((_, i) => (
      <path key={i} d={`M-44,${-56 + i * 16} q20,-5 40,0 t44,-2`} stroke="#1d2a4a" strokeWidth={4} fill="none" opacity={0.85} />
    ))}
  </g>
);

export const S2Baglommen: React.FC<SP> = ({ t, lt }) => {
  const vt = at("været;", 1);
  const bars = at("bars'ne", 1);
  const lom = at("baglommen", 1);
  // rute af lys på jorden: fra horisonten (hvor han har været) til hans fødder
  const routeK = easeInOut(inv(at("du", 1) - 0.1, vt + 0.15, t));
  const route = (u: number): P2 => {
    // u=0 ved fødderne, u=1 langt væk
    const z = lerp(1, 0, Math.pow(u, 0.5));
    const y = lerp(1840, 905, Math.pow(u, 0.45));
    const x = 560 + Math.sin(u * 8 + 0.6) * 300 * z + Math.sin(u * 23) * 30 * z;
    return [x, y];
  };
  const push = easeInOut(inv(bars - 0.35, bars + 0.45, t));
  const cam = { z: lerp(1, 1.85, push), x: lerp(540, 640, push), y: lerp(960, 1230, push) };
  const hh = handheld(t, 0.8);
  const r = rng(21);
  const pages = Array.from({ length: 6 }).map((_, i) => {
    const t0 = bars + 0.05 + i * 0.16;
    const k = t - t0;
    return { k, i, vx: (r() - 0.3) * 260, rot0: (r() - 0.5) * 60, spin: (r() - 0.5) * 400 };
  });
  const pocket: P2 = [600 + 57 * 0.66, 1830 - 445 * 0.66];
  const pins = [0.18, 0.42, 0.7, 0.93];
  return (
    <Frame>
      <Cam c={{ ...cam, x: cam.x + hh.x - 540, y: cam.y + hh.y - 960, rot: hh.rot }}>
        <Sky horizon={905} mid="#0b1630" bot="#2b3a62" />
        {/* fjern by i uskarphed (bokeh) */}
        <g filter="url(#dof6)">
          {Array.from({ length: 18 }).map((_, i) => {
            const x = 40 + ((i * 197) % 1000);
            const h = 220 + ((i * 131) % 380);
            return <rect key={i} x={x - 60} y={910 - h} width={130} height={h} fill={mix("#0d1426", "#1b2848", (i % 5) / 5)} />;
          })}
        </g>
        {Array.from({ length: 26 }).map((_, i) => (
          <Bokeh key={i} x={30 + ((i * 263) % 1020)} y={640 + ((i * 89) % 270)} r={18 + ((i * 7) % 26)} color={i % 3 === 0 ? C.red : i % 3 === 1 ? C.sodium : "#bcd6ff"} op={0.45} />
        ))}
        <Haze t={t} y={900} op={0.18} />
        {/* jord: våd plads i perspektiv med genskin af byens lys */}
        <defs>
          <linearGradient id="gGround2" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#18233d" />
            <stop offset="0.25" stopColor="#0d1424" />
            <stop offset="1" stopColor="#05070d" />
          </linearGradient>
        </defs>
        <rect x={-200} y={905} width={1480} height={1300} fill="url(#gGround2)" />
        <g filter="url(#glow8)" style={{ mixBlendMode: "screen" }}>
          {Array.from({ length: 26 }).map((_, i) => {
            const bx = 30 + ((i * 263) % 1020);
            const by = 640 + ((i * 89) % 270);
            const rr = 18 + ((i * 7) % 26);
            return <ellipse key={i} cx={bx} cy={905 + (905 - by) * 0.7 + 30} rx={rr * 0.45} ry={rr * 3.2} fill={i % 3 === 0 ? C.red : i % 3 === 1 ? C.sodium : "#bcd6ff"} opacity={0.16} />;
          })}
        </g>
        {Array.from({ length: 17 }).map((_, i) => {
          const k = i - 8;
          return <line key={i} x1={560 + k * 10} y1={905} x2={560 + k * 300} y2={2150} stroke="#16203a" strokeWidth={3} opacity={0.8} />;
        })}
        {Array.from({ length: 12 }).map((_, i) => {
          const y = 905 + 1100 / (12 - i);
          return <line key={i} x1={-200} y1={y} x2={1280} y2={y} stroke="#131b30" strokeWidth={2 + i * 0.3} opacity={0.7} />;
        })}
        <rect x={-200} y={898} width={1480} height={12} fill={C.sodium} opacity={0.22} filter="url(#glow8)" />
        {/* lysruten (hvor han har været) */}
        <Trail fn={route} u0={0} u1={routeK} w={(u) => lerp(26, 3, Math.pow(u, 0.5))} color={C.amber} head={routeK < 0.99} />
        {pins.map((p, i) =>
          routeK > p ? (
            <g key={i}>
              <Halo x={route(p)[0]} y={route(p)[1]} r={lerp(140, 40, p)} color={i === 3 ? C.red : C.gold} op={0.7 * on(routeK - p, 0, 0.08)} />
            </g>
          ) : null,
        )}
        {/* Mas bagfra */}
        <Figure
          x={600}
          y={1830}
          s={0.66}
          pose={{ ...POSES.stand, armL: [7, 9], armR: [7, 9] }}
          rim={C.amber}
          rim2="#bcd6ff"
          extra={
            <g>
              {/* hætte på ryggen */}
              <path d="M-78,-792 Q0,-722 78,-792 Q66,-846 0,-852 Q-66,-846 -78,-792Z" fill="#0c1222" stroke="#1b2540" strokeWidth={5} />
              {/* baglomme med syninger */}
              <path d="M18,-482 L96,-486 L92,-402 Q56,-388 22,-404Z" fill="#141c30" stroke={C.amber} strokeWidth={3} strokeDasharray="7 6" opacity={0.9} />
              <path d="M-96,-486 L-18,-482 L-22,-404 Q-56,-388 -92,-402Z" fill="#111827" stroke={C.amber} strokeWidth={2} strokeDasharray="7 6" opacity={0.45} />
              <path d="M-110,-540 L110,-540" stroke="#1a2238" strokeWidth={14} />
            </g>
          }
        />
        {/* papirer stikker op af lommen og vælter ud */}
        {t > bars - 0.4 && t < bars + 0.1 && <Page x={pocket[0] + 6} y={pocket[1] - 30 - on(t, bars - 0.4, 0.4) * 22} rot={-8} s={0.38} />}
        {pages.map(({ k, i, vx, rot0, spin }) => {
          if (k < 0) return null;
          const x = pocket[0] + vx * k * 1.6 + 6;
          const y = pocket[1] - 40 + 140 * k - 40 * Math.sin(k * 3) + 900 * k * k;
          const rot = rot0 + spin * k;
          const sc = 0.4 + k * 0.25;
          // bevægelsesspor (lang eksponering) + skarp side (blitz)
          const fnTrail = (u: number): P2 => {
            const kk = Math.max(0, k - 0.45 + u * 0.45);
            return [pocket[0] + vx * kk * 1.6 + 6, pocket[1] - 40 + 140 * kk - 40 * Math.sin(kk * 3) + 900 * kk * kk];
          };
          return (
            <g key={i}>
              <Trail fn={fnTrail} u0={0} u1={1} w={18 * sc} color="#fff1d6" op={0.5} glow={0.6} />
              <Page x={x} y={y} rot={rot} s={sc} />
            </g>
          );
        })}
        {t > lom && <Glint x={pocket[0] + 20} y={pocket[1] - 50} s={70 * pulse(t, lom, 3)} color={C.gold} />}
        <Dust t={t} n={30} area={[0, 900, 1080, 1000]} />
      </Cam>
    </Frame>
  );
};

/* ───────────── S3 · HURTIGE BANE: motorvej set fra en bro, hans guldspor i yderbanen ───────────── */
export const S3Bane: React.FC<SP> = ({ t, lt }) => {
  const hur = at("hurtige", 2);
  const bane = at("bane", 2);
  const lang = at("langsomt", 2);
  const cam = { x: 0.6 - lt * 0.12, y: 9, z: -26 + lt * 1.2, f: 1100, cx: 540, cy: 900, pitch: -0.22 - lt * 0.01, roll: -0.025 + lt * 0.012 };
  const P = proj(cam);
  const P2d = (X: number, Y: number, Z: number): P2 => {
    const p = P(X, Y, Z);
    return [p[0], p[1]];
  };
  const z0 = cam.z + 7;
  const z1 = 520;
  const slow = on(t, lang, 0.25);
  const lanes = [
    { x: -12.5, c: "#eaf4ff", d: -1 },
    { x: -9, c: "#eaf4ff", d: -1 },
    { x: -5.5, c: "#ffe7c4", d: -1 },
    { x: -2.0, c: "#eaf4ff", d: -1 },
    { x: 2.0, c: C.gold, d: 1, me: true },
    { x: 5.5, c: C.red, d: 1 },
    { x: 9, c: C.red, d: 1 },
    { x: 12.5, c: "#ff5a3a", d: 1 },
  ];
  const zu = (u: number) => z0 + (z1 - z0) * Math.pow(u, 1.9);
  const dz = (z: number) => Math.max(1, z - cam.z);
  const meK = easeOut(inv(hur - 0.05, hur + 0.55, t));
  const hh = handheld(t, 0.4);
  const hz = P2d(0, 0, 3000)[1];
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.01, ...hh }}>
        <Sky horizon={hz + 10} top="#04060e" mid="#0c1730" bot="#3a4470" />
        <StarTrails px={820} py={240} t={lt * 2 + 3} n={60} rMax={800} op={0.5} />
        {/* skyline i horisonten */}
        {Array.from({ length: 46 }).map((_, i) => {
          const r = rng(i + 50);
          const x = -260 + i * 36 + r() * 16;
          const h = 20 + r() * 120 + (i % 9 === 0 ? 110 : 0);
          return (
            <g key={i}>
              <rect x={x} y={hz - h} width={32} height={h} fill={mix("#0d1428", "#283255", r())} />
              {Array.from({ length: Math.floor(h / 12) }).map((_, j) => (r() < 0.3 ? <rect key={j} x={x + 5 + (j % 2) * 13} y={hz - h + 5 + j * 11} width={5} height={4} fill={C.sodium} opacity={0.7} /> : null))}
            </g>
          );
        })}
        <ellipse cx={540} cy={hz} rx={900} ry={60} fill="#ffb98a" opacity={0.08} filter="url(#soft40)" />
        {/* vejbane */}
        <path d={poly([P2d(-15, 0, z0), P2d(15, 0, z0), P2d(15, 0, z1), P2d(-15, 0, z1)], true)} fill="#0a0d16" />
        <path d={poly([P2d(-0.5, 0, z0), P2d(0.5, 0, z0), P2d(0.5, 0, z1), P2d(-0.5, 0, z1)], true)} fill="#1c2232" />
        {/* vognbanestriber */}
        {[-10.8, -7.2, -3.6, 3.6, 7.2, 10.8].map((x) =>
          Array.from({ length: 50 }).map((_, j) => {
            const z = Math.floor(z0 / 10) * 10 + j * 10;
            if (z < z0 || z > z1) return null;
            const mine = x === 3.6 && t > bane;
            return <path key={`${x}-${j}`} d={poly([P2d(x - 0.1, 0, z), P2d(x + 0.1, 0, z), P2d(x + 0.1, 0, z + 4), P2d(x - 0.1, 0, z + 4)], true)} fill={mine ? C.gold : "#bdb6a4"} opacity={mine ? 0.95 : 0.28} />;
          }),
        )}
        {/* hans bane gløder på BANE */}
        {t > bane && <Trail fn={(u) => P2d(2.0, 0.02, zu(u))} u0={0} u1={easeOut((t - bane) / 0.35)} w={(u) => Math.min(150, (3.4 * cam.f) / dz(zu(u)))} color={C.gold} glow={0.6} op={0.16} />}
        {/* lysstriber */}
        {lanes.map((ln, i) => {
          const me = !!ln.me;
          const prog = me ? meK : clamp(0.6 + lt * 0.3);
          const u0 = ln.d === 1 ? 0 : 1 - prog;
          const u1 = ln.d === 1 ? prog : 1;
          const wd = (u: number) => Math.min(me ? 20 : 11, ((me ? 0.2 : 0.11) * cam.f) / dz(zu(u)));
          const dash = me ? 0 : slow > 0 ? 34 : 0;
          return (
            <g key={i} opacity={me ? 1 : 1 - slow * 0.5}>
              {[-0.6, 0.6].map((off) => (
                <Trail key={off} fn={(u) => P2d(ln.x + off, 0.7, zu(u))} u0={u0} u1={u1} w={wd} color={ln.c} glow={me ? 1.6 : 0.8} dash={dash} head={me && meK < 0.98} />
              ))}
              <g opacity={0.25}>
                <Trail fn={(u) => P2d(ln.x, -0.7, zu(u))} u0={u0} u1={u1} w={(u) => wd(u) * 2.6} color={ln.c} glow={0.4} dash={dash} />
              </g>
            </g>
          );
        })}
        {/* lygtemaster */}
        {Array.from({ length: 16 }).map((_, i) => {
          const z = 10 + i * 30;
          if (z < z0 + 4) return null;
          return [-17, 17].map((x) => {
            const b = P2d(x, 0, z);
            const tp = P2d(x, 11, z);
            const a = P2d(x * 0.84, 11.3, z);
            const wd = Math.max(1, (0.3 * cam.f) / dz(z));
            return (
              <g key={`${i}${x}`}>
                <path d={`M${b[0]},${b[1]}L${tp[0]},${tp[1]}L${a[0]},${a[1]}`} stroke="#0b0e16" strokeWidth={wd} fill="none" />
                <Halo x={a[0]} y={a[1]} r={Math.min(170, Math.max(22, (7 * cam.f) / dz(z)))} color={C.sodium} op={0.8} />
              </g>
            );
          });
        })}
        <Haze t={t} y={hz + 30} op={0.12} color="#7f93c8" />
        {/* broens rækværk i forgrunden (uskarpt) */}
        <g filter="url(#dof6)">
          <rect x={-100} y={1790} width={1300} height={300} fill="#05070c" />
          {Array.from({ length: 16 }).map((_, i) => (
            <rect key={i} x={-60 + i * 80} y={1700} width={20} height={200} fill="#070910" />
          ))}
          <rect x={-100} y={1680} width={1300} height={30} fill="#0d1018" />
          <rect x={-100} y={1680} width={1300} height={4} fill={C.amber} opacity={0.4} />
        </g>
      </Cam>
    </Frame>
  );
};

/* ───────────── S4 · ÅRTIER: kronofotografi – samme mand som barn → teen → nu, med datostempel ───────────── */
const Stamp: React.FC<{ x: number; y: number; txt: string; op: number }> = ({ x, y, txt, op }) => (
  <text x={x} y={y} fontFamily="SpaceMono" fontSize={44} fill="#ff8a2a" opacity={op} style={{ filter: "drop-shadow(0 0 8px #ff6a00)" }} textAnchor="middle" letterSpacing={4}>
    {txt}
  </text>
);

export const S4Aartier: React.FC<SP> = ({ t, lt }) => {
  const aar = at("årtier", 3);
  const foran = at("foran", 3);
  const manden = at("manden", 3);
  const barn = at("barndom", 3);
  const steps = [
    { x: 170, kid: true, s: 0.62, yr: "'98", t0: aar - 0.05 },
    { x: 410, kid: false, s: 0.64, yr: "'06", t0: aar + 0.08 },
    { x: 650, kid: false, s: 0.68, yr: "'14", t0: aar + 0.2 },
    { x: 890, kid: false, s: 0.72, yr: "'26", t0: foran - 0.02 },
  ];
  const pan = easeInOut(inv(at("jeg'", 3) - 0.2, manden + 0.1, t));
  const back = easeInOut(inv(barn - 0.35, barn + 0.1, t));
  const camX = lerp(lerp(380, 760, pan), 540, back);
  const camZ = lerp(lerp(1.25, 1.35, pan), 1.02, back);
  const kidGlow = pulse(t, barn, 3);
  const sharp = on(t, foran, 0.2);
  const yGround = 1500;
  return (
    <Frame>
      <Cam c={{ z: camZ, x: camX, y: 1080 + Math.sin(t * 0.8) * 5 }}>
        <Sky horizon={1000} top="#04060d" mid="#0d1832" bot="#33406a" />
        <StarTrails px={980} py={300} t={lt * 2 + 4} n={70} rMax={900} op={0.6} />
        {/* by over floden */}
        {Array.from({ length: 30 }).map((_, i) => {
          const r = rng(i + 300);
          const x = -300 + i * 62;
          const h = 80 + r() * 260;
          return (
            <g key={i}>
              <rect x={x} y={1000 - h} width={58} height={h} fill={mix("#0d1426", "#25304f", r())} />
              {Array.from({ length: Math.floor(h / 22) }).map((_, j) =>
                r() < 0.35 ? <rect key={j} x={x + 8 + (j % 3) * 16} y={1000 - h + 10 + j * 20} width={9} height={8} fill={r() < 0.8 ? C.sodium : "#bcd6ff"} opacity={0.75} /> : null,
              )}
            </g>
          );
        })}
        {/* silkeblødt vand (lang eksponering) med lange genskin */}
        <rect x={-400} y={1000} width={1900} height={300} fill="#0b1328" />
        {Array.from({ length: 30 }).map((_, i) => {
          const r = rng(i + 400);
          const x = -300 + i * 62 + 25;
          return <rect key={i} x={x} y={1004} width={10 + r() * 12} height={100 + r() * 160} fill={r() < 0.8 ? C.sodium : "#bcd6ff"} opacity={0.18 + r() * 0.15} filter="url(#glow3)" />;
        })}
        <Haze t={t} y={1010} op={0.25} />
        {/* gangbro */}
        <rect x={-400} y={yGround} width={1900} height={500} fill="#0b0e17" />
        <rect x={-400} y={yGround} width={1900} height={8} fill={C.amber} opacity={0.35} />
        <rect x={-400} y={1290} width={1900} height={14} fill="#161b28" />
        {Array.from({ length: 32 }).map((_, i) => (
          <rect key={i} x={-380 + i * 60} y={1300} width={8} height={200} fill="#121725" />
        ))}
        {/* lygter på broen */}
        {[-150, 290, 730, 1170].map((x, i) => (
          <g key={i}>
            <rect x={x - 6} y={1040} width={12} height={460} fill="#0a0d15" />
            <Halo x={x} y={1040} r={170} color={C.sodium} op={0.9} />
            <ellipse cx={x} cy={yGround + 30} rx={200} ry={30} fill={C.sodium} opacity={0.12} filter="url(#glow20)" />
          </g>
        ))}
        {/* gang-spor (spøgelseslinje mellem eksponeringerne) */}
        <Trail fn={(u) => [lerp(60, 960, u), yGround - 520 + Math.sin(u * 22) * 12]} u0={0} u1={easeOut(inv(aar - 0.1, foran + 0.2, t))} w={4} color={C.ghost} op={0.4} glow={0.5} />
        {steps.map((st, i) => {
          const k = on(t, st.t0, 0.16);
          if (k <= 0) return null;
          const last = i === 3;
          const isKid = i === 0;
          const op = last ? lerp(0.35, 1, sharp) : 0.32;
          return (
            <g key={i}>
              {last && sharp > 0 ? (
                <Figure x={st.x} y={yGround + 10} s={st.s} pose={walkPose(0.15)} rim={C.amber} rim2="#bcd6ff" op={op * k} />
              ) : (
                <Figure x={st.x} y={yGround + 10} s={st.s} kid={st.kid} pose={walkPose(0.15 + i * 0.27, st.kid)} ghost={isKid ? mix(C.ghost, C.amber, kidGlow) : C.ghost} op={(isKid ? 0.32 + kidGlow * 0.6 : op) * k} />
              )}
              {/* blitz-pop ved hver eksponering */}
              <Halo x={st.x} y={yGround - 400} r={300} color="#ffffff" op={pulse(t, st.t0, 8) * 0.6} />
              <Stamp x={st.x} y={yGround + 110} txt={st.yr} op={k * (isKid ? 0.7 + kidGlow * 0.3 : last ? 1 : 0.7)} />
            </g>
          );
        })}
        {t > manden && <Glint x={890} y={yGround + 10 - 0.72 * 660} s={60 * pulse(t, manden, 2.5) + 10} color={C.gold} />}
      </Cam>
    </Frame>
  );
};

/* ───────────── S5 · STOP: krydset – de andre holder for rødt, hans spor kører lige igennem ───────────── */
export const S5Stop: React.FC<SP> = ({ t, lt }) => {
  const tilb = at("tilbage;", 4);
  const stop = at("stop'", 4);
  const cam = { x: 1.2, y: 1.1, z: -1 + lt * 0.35, f: 1000, cx: 540, cy: 1160, yaw: 0.0 };
  const P = proj(cam);
  const P2d = (X: number, Y: number, Z: number): P2 => {
    const p = P(X, Y, Math.max(Z, cam.z + 0.4));
    return [p[0], p[1]];
  };
  const red = on(t, stop, 0.08);
  const meK = easeOut(inv(tilb - 0.25, tilb + 0.5, t));
  const zc = 22; // tværvejens midte
  const hh = handheld(t, 0.5);
  const punch = pulse(t, stop, 5);
  const dz = (z: number) => Math.max(0.5, z - cam.z);
  const cross = [
    { side: -1, z: zc - 2.2, c: "#e9f4ff", stopX: -9.5 },
    { side: -1, z: zc - 5.0, c: "#e9f4ff", stopX: -14 },
    { side: 1, z: zc + 2.2, c: C.red, stopX: 9.5 },
    { side: 1, z: zc + 5.0, c: C.red, stopX: 14 },
  ];
  const lightPos = { x: 3.3, z: 4.6, h: 3.7 };
  return (
    <Frame>
      <Cam c={{ z: 1.02 + punch * 0.05, ...hh }}>
        <Sky horizon={1160} />
        <StarTrails px={300} py={520} t={lt * 3 + 2} n={70} rMax={900} op={0.7} />
        <Moon x={300} y={520} r={30} />
        {/* tværgadens fjerne facader */}
        {Array.from({ length: 16 }).map((_, i) => {
          const r = rng(i + 500);
          const x = -400 + i * 120;
          const p = P2d(0, 0, zc + 14);
          const h = 120 + r() * 220;
          return (
            <g key={i}>
              <rect x={x} y={p[1] - h} width={112} height={h} fill={mix("#0e1528", "#26314f", r())} />
              {Array.from({ length: 8 }).map((_, j) => (r() < 0.35 ? <rect key={j} x={x + 10 + (j % 4) * 25} y={p[1] - h + 14 + Math.floor(j / 4) * 40} width={13} height={16} fill={C.sodium} opacity={0.75} /> : null))}
            </g>
          );
        })}
        <Street3D cam={cam} t={lt + 1} seed={41} halfW={12} trails={false} lamps={false} zMax={160} gap={[zc - 7, zc + 7]} />
        {/* tværvej */}
        <path d={poly([P2d(-90, 0.01, zc - 7), P2d(90, 0.01, zc - 7), P2d(90, 0.01, zc + 7), P2d(-90, 0.01, zc + 7)], true)} fill="#0c1019" />
        {/* fodgængerfelt */}
        {Array.from({ length: 11 }).map((_, i) => (
          <path key={i} d={poly([P2d(-10 + i * 2, 0.02, zc - 9), P2d(-9 + i * 2, 0.02, zc - 9), P2d(-9 + i * 2, 0.02, zc - 7.4), P2d(-10 + i * 2, 0.02, zc - 7.4)], true)} fill="#c9c2b0" opacity={0.42} />
        ))}
        <path d={poly([P2d(-10, 0.02, zc - 9.8), P2d(10, 0.02, zc - 9.8), P2d(10, 0.02, zc - 9.4), P2d(-10, 0.02, zc - 9.4)], true)} fill="#e9e2d0" opacity={0.6} />
        {/* de andre: tværgående spor der holder ved stoplinjen */}
        {cross.map(({ side, z, c, stopX }, i) => {
          const start = side * 90;
          const travel = clamp(0.35 + lt * 0.35 + i * 0.05);
          const xHead = lerp(start, stopX, travel);
          const fn = (u: number): P2 => P2d(lerp(start, xHead, u), 0.7, z);
          const hp = P2d(xHead, 0.7, z);
          return (
            <g key={i}>
              {[-0.5, 0.5].map((o) => (
                <Trail key={o} fn={(u) => P2d(lerp(start, xHead, u), 0.7, z + o)} u0={0} u1={1} w={Math.min(9, (0.12 * cam.f) / dz(z))} color={c} glow={0.8} />
              ))}
              <Halo x={hp[0]} y={hp[1]} r={70 + red * 90} color={c} op={0.35 + red * 0.6} />
              {void fn}
            </g>
          );
        })}
        {/* hans spor: lige igennem krydset */}
        <Trail
          fn={(u) => P2d(-1.0, 0.7, lerp(cam.z + 1.2, 150, Math.pow(u, 1.6)))}
          u0={0}
          u1={meK}
          w={(u) => Math.min(26, (0.24 * cam.f) / dz(lerp(cam.z + 1.2, 150, Math.pow(u, 1.6))))}
          color={C.gold}
          glow={1.8}
          head={meK < 0.98}
        />
        <Trail fn={(u) => P2d(0.4, 0.7, lerp(cam.z + 1.2, 150, Math.pow(u, 1.6)))} u0={0} u1={meK} w={(u) => Math.min(26, (0.24 * cam.f) / dz(lerp(cam.z + 1.2, 150, Math.pow(u, 1.6))))} color={C.gold} glow={1.2} />
        {/* lyskurv i forgrunden */}
        {(() => {
          const b = P2d(lightPos.x, 0, lightPos.z);
          const top = P2d(lightPos.x, lightPos.h, lightPos.z);
          const s = cam.f / dz(lightPos.z);
          const lampR = s * 0.13;
          const colors = [
            { c: C.red, on: 0.18 + red * 0.82 },
            { c: "#ffb347", on: 0.1 + pulse(t, stop - 0.5, 4) * 0.7 * (1 - red) },
            { c: "#3dff9a", on: 0.85 * (1 - on(t, stop - 0.55, 0.1)) },
          ];
          return (
            <g>
              <rect x={b[0] - s * 0.05} y={top[1]} width={s * 0.1} height={b[1] - top[1]} fill="#07090f" />
              <rect x={top[0] - s * 0.22} y={top[1] - s * 1.05} width={s * 0.44} height={s * 1.15} rx={s * 0.06} fill="#0b0d13" stroke="#2a3040" strokeWidth={4} />
              {colors.map((L, i) => (
                <g key={i}>
                  <circle cx={top[0]} cy={top[1] - s * 0.82 + i * s * 0.34} r={lampR * 1.15} fill="#05060a" />
                  <circle cx={top[0]} cy={top[1] - s * 0.82 + i * s * 0.34} r={lampR} fill={L.c} opacity={0.15 + L.on * 0.85} />
                  <Halo x={top[0]} y={top[1] - s * 0.82 + i * s * 0.34} r={lampR * 7} color={L.c} op={L.on} />
                </g>
              ))}
            </g>
          );
        })()}
        <rect x={-200} y={-200} width={1480} height={2320} fill={C.red} opacity={red * 0.07 + punch * 0.12} style={{ mixBlendMode: "screen" }} />
      </Cam>
    </Frame>
  );
};

/* ───────────── S6 · FRA BUNDEN TIL TOPPEN: elevator-lysspor op ad et tårn, $ malet med lys på toppen ───────────── */
export const S6Top: React.FC<SP> = ({ t, lt, dur }) => {
  const bund = at("bunden,", 5);
  const top = at("top-dollar", 5);
  const H0 = 5200; // verdenens højde
  const tilt = easeInOut(inv(bund + 0.1, top - 0.05, t));
  const camY = lerp(H0 - 900, 410, tilt);
  const climb = easeInOut(inv(bund - 0.1, top, t));
  const towerX0 = 300;
  const towerX1 = 800;
  const towerTop = 600;
  const elevX = 700;
  const elevY = lerp(H0 - 300, towerTop + 240, climb);
  const dollarK = easeOut(inv(top, top + 0.45, t));
  const dollar = (u: number): P2 => {
    // S-form af $: øvre bue mod uret, nedre bue med uret
    if (u < 0.5) {
      const a = lerp(-0.25 * Math.PI, -1.5 * Math.PI, u / 0.5);
      return [550 + Math.cos(a) * 105, 270 + Math.sin(a) * -82 * -1];
    }
    const a = lerp(-0.5 * Math.PI, 0.75 * Math.PI, (u - 0.5) / 0.5);
    return [550 + Math.cos(a) * 105, 434 + Math.sin(a) * 82];
  };
  const r = rng(61);
  return (
    <Frame>
      <Cam c={{ z: 1.0 + lt * 0.01, x: 540 + Math.sin(t * 0.7) * 6, y: camY }}>
        <defs>
          <linearGradient id="gTowerSky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#03040b" />
            <stop offset="0.6" stopColor="#0c1631" />
            <stop offset="1" stopColor="#2a3a63" />
          </linearGradient>
          <linearGradient id="gTower" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#0b1222" />
            <stop offset="0.7" stopColor="#141f38" />
            <stop offset="1" stopColor="#273659" />
          </linearGradient>
        </defs>
        <rect x={-600} y={-200} width={2300} height={H0 + 400} fill="url(#gTowerSky)" />
        <StarTrails px={900} py={200} t={lt * 3 + 3} n={90} rMax={1300} />
        <Moon x={900} y={200} r={34} />
        {/* naboer i baggrunden */}
        {Array.from({ length: 9 }).map((_, i) => {
          const x = -380 + i * 230;
          const h = 1200 + r() * 1600;
          if (x > towerX0 - 160 && x < towerX1) return null;
          return <rect key={i} x={x} y={H0 - h} width={200} height={h} fill={mix("#0a0f1d", "#1a2440", r())} />;
        })}
        {/* tårnet */}
        <rect x={towerX0} y={towerTop} width={towerX1 - towerX0} height={H0 - towerTop} fill="url(#gTower)" />
        <rect x={towerX0 + 40} y={towerTop - 40} width={towerX1 - towerX0 - 80} height={40} fill="#121a30" />
        {Array.from({ length: 70 }).map((_, row) =>
          Array.from({ length: 6 }).map((__, col) => {
            const y = towerTop + 60 + row * 64;
            const x = towerX0 + 30 + col * 62;
            if (x > elevX - 50) return null;
            const lit = r() < 0.3 + (row < 6 ? 0.6 : 0);
            return <rect key={`${row}-${col}`} x={x} y={y} width={42} height={36} fill={lit ? (row < 6 ? C.gold : C.sodium) : "#0a0f1b"} opacity={lit ? 0.85 : 1} />;
          }),
        )}
        {/* glaselevator-skakt */}
        <rect x={elevX - 34} y={towerTop + 40} width={68} height={H0 - towerTop - 80} fill="#0c1426" stroke="#2b3a5c" strokeWidth={3} />
        {/* elevator-lysspor fra bunden */}
        <Trail fn={(u) => [elevX, lerp(H0 - 300, elevY, u)]} u0={0} u1={1} w={16} color={C.gold} glow={1.6} head />
        <rect x={elevX - 30} y={elevY - 40} width={60} height={80} fill="#fff1c8" opacity={0.9} />
        {/* gade nederst */}
        <rect x={-600} y={H0 - 200} width={2300} height={400} fill="#090c15" />
        <Trail fn={(u) => [lerp(-300, 1400, u), H0 - 120]} u0={0} u1={1} w={10} color={C.red} glow={1} />
        <Trail fn={(u) => [lerp(1400, -300, u), H0 - 90]} u0={0} u1={1} w={10} color="#eaf4ff" glow={1} />
        {/* $ malet med lys over toppen */}
        <g>
          <Trail fn={dollar} u0={0} u1={dollarK} w={22} color={C.gold} glow={2} head={dollarK < 0.98} n={60} />
          {dollarK > 0 && <Trail fn={(u) => [550, lerp(130, 580, u)]} u0={0} u1={easeOut(inv(top + 0.2, top + 0.5, t))} w={16} color={C.gold} glow={1.5} />}
          {t > top + 0.4 && <Glint x={550} y={355} s={110 * pulse(t, top + 0.4, 2) + 20} color={C.gold} rot={t * 30} />}
        </g>
        <Dust t={t} n={40} area={[0, camY - 900, 1080, 1800]} color="#ffe7b0" />
      </Cam>
      {void dur}
    </Frame>
  );
};
