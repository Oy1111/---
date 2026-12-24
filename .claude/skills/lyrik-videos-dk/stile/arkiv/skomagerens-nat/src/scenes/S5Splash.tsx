import React from "react";
import { at } from "../data/timing";
import { backOut, clamp, easeIn, easeOut, pulseAt, rng } from "../lib";
import { camKeys, CK, Dust, LightCone, Par } from "../world/fx";
import { Lamp } from "../world/props";

const TOP = 1310; // glasdiskens overflade

/** seddel set lidt fra oven */
const Bill: React.FC<{ x: number; y: number; r: number; s?: number; flat?: number }> = ({ x, y, r, s = 1, flat = 0 }) => (
  <g transform={`translate(${x},${y}) rotate(${r}) scale(${s},${s * (1 - flat * 0.65)})`}>
    <rect x={-60} y={-29} width={120} height={58} rx={4} fill="#cddbb0" />
    <rect x={-53} y={-22} width={106} height={44} rx={3} fill="none" stroke="#7d8c60" strokeWidth={2.5} />
    <circle cx={0} cy={0} r={13} fill="#9fb37f" />
  </g>
);
const Coin: React.FC<{ x: number; y: number; r: number; s?: number }> = ({ x, y, r, s = 1 }) => (
  <g transform={`translate(${x},${y}) rotate(${r}) scale(${s},${s * (0.35 + 0.65 * Math.abs(Math.cos(r / 40)))})`}>
    <circle r={22} fill="#b8862a" />
    <circle r={18} fill="#f2c14e" />
    <circle r={12} fill="none" stroke="#b8862a" strokeWidth={2} />
    <rect x={-10} y={-14} width={6} height={10} fill="#fff6c8" opacity={0.8} />
  </g>
);

/** penge-splash: krone af sedler og mønter med tyngdekraft, lander på disken */
const MoneySplash: React.FC<{ t: number; t0: number; x: number }> = ({ t, t0, x }) => {
  const d = t - t0;
  const items: React.ReactNode[] = [];
  // regnen før splash: en strøm af sedler der falder ned mod disken
  const r0 = rng(31);
  for (let i = 0; i < 26; i++) {
    const delay = r0() * 0.45;
    const tt = t - (t0 - 0.5 + delay);
    if (tt < 0 || tt > 0.5 - delay + 0.02) continue;
    const y = -200 + tt * tt * 0.5 * 9000;
    if (y > TOP) continue;
    items.push(<Bill key={`r${i}`} x={x + (r0() - 0.5) * 300} y={y} r={r0() * 360 + tt * 400} s={0.9} />);
  }
  if (d >= 0) {
    const r = rng(77);
    for (let i = 0; i < 60; i++) {
      const coin = i % 3 === 0;
      const ang = Math.PI * (0.08 + r() * 0.84); // opad-halvkugle
      const sp = 900 + r() * 1500;
      const vx = Math.cos(ang) * sp * (r() < 0.5 ? -1 : 1) * 0.9;
      const vy = -Math.sin(ang) * sp * (0.7 + r() * 0.6);
      const g = 4200;
      const tl = clamp(d, 0, 3);
      // landingstid hvor y returnerer til disken (+ lidt dybde)
      const depth = 20 + r() * 140;
      const tLand = (-vy + Math.sqrt(vy * vy + 2 * g * depth)) / g;
      const tc = Math.min(tl, tLand);
      const px = x + vx * tc * 0.55;
      const py = TOP + vy * tc + 0.5 * g * tc * tc;
      const landed = tl >= tLand;
      const rot = r() * 360 + (landed ? tLand : tc) * (r() - 0.5) * 1400;
      items.push(
        coin ? (
          <Coin key={i} x={px} y={py} r={landed ? 90 : rot} s={0.9 + r() * 0.5} />
        ) : (
          <Bill key={i} x={px} y={py} r={rot} s={0.8 + r() * 0.5} flat={landed ? 1 : 0} />
        ),
      );
    }
    // dråbe-krone (lys ring der udvider sig)
    const k = clamp(d / 0.35);
    if (k < 1)
      items.push(
        <ellipse key="ring" cx={x} cy={TOP + 20} rx={80 + k * 520} ry={20 + k * 90} fill="none" stroke="#fff2c0" strokeWidth={18 * (1 - k)} opacity={1 - k} filter="url(#b3)" />,
      );
  }
  return <g>{items}</g>;
};

/** guld-skohorn (stående, lidt skråt) – lokalt 0,0 = bunden */
const ShoeHorn: React.FC<{ shine: number; glow: number }> = ({ shine, glow }) => (
  <g>
    <defs>
      <linearGradient id="gGold" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#7a4f10" />
        <stop offset="0.35" stopColor="#f2c14e" />
        <stop offset="0.55" stopColor="#fff3c0" />
        <stop offset="0.8" stopColor="#d9a43a" />
        <stop offset="1" stopColor="#6a420c" />
      </linearGradient>
      <linearGradient id="gShine" x1="0" y1="0" x2="1" y2="1">
        <stop offset={Math.max(0, shine - 0.12)} stopColor="#fff" stopOpacity="0" />
        <stop offset={shine} stopColor="#fff" stopOpacity="0.95" />
        <stop offset={Math.min(1, shine + 0.12)} stopColor="#fff" stopOpacity="0" />
      </linearGradient>
      <clipPath id="hornClip">
        <path d="M-70 0 C-74 -120 -50 -230 -30 -300 C-24 -330 -28 -380 -26 -420 C-24 -450 24 -450 26 -420 C28 -380 24 -330 30 -300 C50 -230 74 -120 70 0 C30 18 -30 18 -70 0 Z" />
      </clipPath>
    </defs>
    {glow > 0 && <ellipse cx={0} cy={-220} rx={240} ry={300} fill="url(#gGlow)" opacity={glow * 0.6} />}
    <g clipPath="url(#hornClip)">
      <rect x={-80} y={-460} width={160} height={480} fill="url(#gGold)" />
      <path d="M-40 0 C-44 -110 -24 -220 -8 -300 L8 -300 C24 -220 44 -110 40 0 Z" fill="#7a4f10" opacity={0.35} />
      <rect x={-80} y={-460} width={160} height={480} fill="url(#gShine)" style={{ mixBlendMode: "screen" }} />
    </g>
    <circle cx={0} cy={-405} r={11} fill="#2a1608" />
    <text x={0} y={-330} textAnchor="middle" fontFamily="Anton" fontSize={26} fill="#7a4f10" opacity={0.7} transform="rotate(-90,0,-330)">
      USL 24K
    </text>
  </g>
);

/** S5: "Vi splash på noget bullshit" + "Bare for at bruge dem" */
export const S5Splash: React.FC<{ t: number }> = ({ t }) => {
  const tS = at(5, "splash");
  const tB = at(5, "bullshit");
  const tBare = at(6, "Bare");
  const tBr = at(6, "bruge");
  const tDem = at(6, "dem");
  const keys: CK[] = [
    [21.45, 540, 1080, 1.05],
    [tS, 540, 1180, 1.12],
    [tB - 0.02, 540, 1180, 1.12],
    [tB + 0.35, 540, 1080, 1.42],
    [tBare - 0.1, 540, 1050, 1.62, 1.5],
    [tBare + 0.4, 540, 1380, 1.28],
    [tBr, 540, 1430, 1.4],
    [26.25, 540, 1440, 1.55],
  ];
  const c = camKeys(t, keys, 0.7);
  const sd = t - tS;
  const sd2 = t - tBr;
  const shake = (sd > 0 && sd < 0.45 ? Math.exp(-sd * 8) * 24 : 0) + (sd2 > 0 && sd2 < 0.4 ? Math.exp(-sd2 * 10) * 20 : 0);
  c.sx = Math.sin(t * 83) * shake;
  c.sy = Math.cos(t * 61) * shake;
  const spot = t < tB ? 0.12 : 0.12 + 0.88 * easeOut(clamp((t - tB) / 0.08));
  const dome = easeIn(clamp((t - 23.49) / 0.7));
  const lev = easeOut(clamp((t - 23.7) / 1.0));
  const sw = (t0: number) => clamp((t - t0) / 0.6) * 1.4 - 0.2;
  const shine = t < 24.0 ? sw(tB) : sw(24.0);
  const tagSwing = Math.sin((t - tB) * 9) * Math.exp(-Math.max(0, t - tB) * 2) * 18;
  const rcpt = easeOut(clamp((t - tBare + 0.15) / 0.5));
  const stamp = clamp((t - tBr + 0.12) / 0.12);
  const stamp2 = clamp((t - tDem + 0.06) / 0.1);
  const lines = [
    ["USL SKO & REPARATION", ""],
    ["KVITTERING NR. 0100", ""],
    ["", ""],
    ["1 × GULD-SKOHORN 24K", "49.999,-"],
    ["1 × FLØJLSPUDE", "4.999,-"],
    ["1 × GLASKLOKKE", "2.500,-"],
    ["", ""],
    ["TOTAL", "57.498,-"],
  ];
  const shownLines = Math.floor(clamp((t - tBare) / 0.5) * lines.length + 0.5);
  return (
    <g>
      {/* bagvæg */}
      <Par c={c} p={0.55} filter="url(#b5)">
        <rect x={-600} y={-600} width={2400} height={3000} fill="url(#tPlaster)" />
        <rect x={-600} y={-600} width={2400} height={3000} fill="#120904" opacity={0.78} />
        {[640, 860].map((yy) => (
          <g key={yy}>
            <rect x={-200} y={yy} width={1500} height={14} fill="#5a3418" />
            {Array.from({ length: 9 }).map((_, i) => (
              <rect key={i} x={-180 + i * 165} y={yy - 100} width={140} height={100} fill="url(#tCard)" opacity={0.55} />
            ))}
          </g>
        ))}
        <ellipse cx={540} cy={900} rx={650} ry={500} fill="url(#gLampPool)" opacity={0.5 * (0.3 + spot)} style={{ mixBlendMode: "screen" }} />
      </Par>
      <Par c={c} p={0.85}>
        <Lamp x={540} y={360} s={0.75} on={spot} cord={900} />
        <LightCone x={540} y={400} w0={160} y1={1400} w1={760} k={spot * 1.1} />
      </Par>
      {/* glasdisk */}
      <Par c={c} p={1}>
        <rect x={-200} y={TOP} width={1480} height={900} fill="#1c0f07" />
        <rect x={-200} y={TOP + 24} width={1480} height={560} fill="#2a0c12" />
        <rect x={-200} y={TOP + 24} width={1480} height={560} fill="url(#gCool)" opacity={0.25} />
        {/* glas-front med refleksstriber */}
        {[0, 1, 2, 3].map((i) => (
          <path key={i} d={`M${-100 + i * 380} ${TOP + 30} l120 0 l-180 540 l-120 0 Z`} fill="#fff" opacity={0.05} />
        ))}
        {/* fløjlsbakke med sko-tilbehør i montren */}
        {[0, 1, 2].map((i) => (
          <g key={i} transform={`translate(${160 + i * 380},${TOP + 300})`}>
            <rect x={-120} y={0} width={240} height={50} rx={10} fill="#4a0f1c" />
            <ellipse cx={0} cy={0} rx={90} ry={22} fill="#c9852f" opacity={0.6} />
          </g>
        ))}
        <rect x={-200} y={TOP} width={1480} height={24} fill="#8a5a2c" />
        <rect x={-200} y={TOP} width={1480} height={5} fill="#ffe2a8" opacity={0.6} />
        <rect x={-200} y={TOP + 584} width={1480} height={40} fill="#3a2010" />
        <ellipse cx={540} cy={TOP + 6} rx={420} ry={30} fill="#ffd38a" opacity={0.35 * spot} filter="url(#b12)" />
      </Par>
      {/* pude + skohorn + klokke */}
      <Par c={c} p={1}>
        <g transform={`translate(540,${TOP})`}>
          <ellipse cx={0} cy={4} rx={230} ry={22} fill="#000" opacity={0.5} filter="url(#b8)" />
          <path d="M-210 0 C-220 -40 -190 -66 -150 -66 L150 -66 C190 -66 220 -40 210 0 Z" fill="#7a1020" />
          <path d="M-200 -10 C-200 -44 -170 -60 -140 -60 L140 -60 C170 -60 200 -44 200 -10" fill="none" stroke="#b0283c" strokeWidth={6} opacity={0.7} />
          <ellipse cx={0} cy={-52} rx={150} ry={12} fill="#a01a2e" opacity={0.8} />
          {[-206, 206].map((xx) => (
            <g key={xx}>
              <circle cx={xx} cy={-10} r={9} fill="#f2c14e" />
              <path d={`M${xx} -2 l-8 34 l16 0 Z`} fill="#d9a43a" />
            </g>
          ))}
          <g transform={`translate(0,${-58 - lev * 70}) rotate(${-16 + lev * 10 + Math.sin(t * 2) * 3 * lev})`}>
            <ShoeHorn shine={shine} glow={spot * (0.5 + lev * 0.5)} />
            {/* prisskilt */}
            <g transform={`translate(0,-405) rotate(${30 + tagSwing})`}>
              <line x1={0} y1={0} x2={0} y2={90} stroke="#e8dcc0" strokeWidth={3} />
              <g transform="translate(0,90)">
                <path d="M-70 0 L50 0 L80 30 L50 60 L-70 60 Z" fill="#f2ead8" />
                <circle cx={60} cy={30} r={6} fill="#2a1608" />
                <text x={-8} y={40} textAnchor="middle" fontFamily="Anton" fontSize={32} fill="#8a1a1a">
                  49.999,-
                </text>
              </g>
            </g>
          </g>
          {/* glasklokke */}
          <g transform={`translate(0,${-dome * 1200})`} opacity={1 - dome * 0.3}>
            <path d="M-230 -6 L-230 -360 C-230 -560 230 -560 230 -360 L230 -6" fill="#cfe0ff" opacity={0.07} />
            <path d="M-230 -6 L-230 -360 C-230 -560 230 -560 230 -360 L230 -6" fill="none" stroke="#e8f0ff" strokeWidth={4} opacity={0.35} />
            <path d="M-190 -60 L-190 -360 C-190 -460 -120 -500 -60 -510" fill="none" stroke="#fff" strokeWidth={14} opacity={0.22} strokeLinecap="round" />
            <path d="M170 -120 L170 -300" fill="none" stroke="#fff" strokeWidth={6} opacity={0.15} strokeLinecap="round" />
            <ellipse cx={0} cy={-6} rx={232} ry={14} fill="none" stroke="#e8f0ff" strokeWidth={3} opacity={0.3} />
            <circle cx={0} cy={-540} r={22} fill="#d9a43a" />
          </g>
        </g>
        <MoneySplash t={t} t0={tS} x={540} />
        {/* gnister omkring det løftede horn */}
        {lev > 0 &&
          Array.from({ length: 14 }).map((_, i) => {
            const r = rng(500 + i);
            const a = r() * Math.PI * 2 + t * (0.6 + r());
            const rr = 160 + r() * 140;
            const tw = 0.5 + 0.5 * Math.sin(t * 9 + i * 2);
            return (
              <g key={i} transform={`translate(${540 + Math.cos(a) * rr},${TOP - 330 + Math.sin(a) * rr * 0.8}) scale(${tw * lev})`}>
                <path d="M0 -18 L4 -4 L18 0 L4 4 L0 18 L-4 4 L-18 0 L-4 -4 Z" fill="#fff3c0" />
              </g>
            );
          })}
      </Par>
      <Par c={c} p={0.95}>
        <Dust t={t} x={200} y={500} w={700} h={900} n={26} seed={22} k={spot} />
      </Par>
      {/* kvittering i forgrunden */}
      {rcpt > 0 && (
        <Par c={c} p={1.15}>
          <g transform={`translate(540,${2350 - rcpt * 860}) rotate(${-3 + (1 - rcpt) * 6})`}>
            <rect x={-260} y={0} width={520} height={900} fill="#000" opacity={0.4} filter="url(#b12)" transform="translate(16,24)" />
            <path d={`M-250 0 ${Array.from({ length: 20 })
              .map((_, i) => `L${-250 + (i + 0.5) * 25} ${i % 2 ? 0 : -12}`)
              .join(" ")} L250 0 L250 900 L-250 900 Z`} fill="#f4efe2" />
            <rect x={-250} y={0} width={500} height={900} fill="url(#tCard)" opacity={0.12} />
            {lines.slice(0, shownLines).map(([a, b], i) => (
              <g key={i} fontFamily="SpaceMonoB" fontSize={i < 2 ? 24 : 22} fill="#2a2018">
                <text x={i < 2 ? 0 : -220} y={60 + i * 44} textAnchor={i < 2 ? "middle" : "start"}>
                  {a}
                </text>
                <text x={220} y={60 + i * 44} textAnchor="end">
                  {b}
                </text>
              </g>
            ))}
            <line x1={-220} y1={60 + 6 * 44 - 10} x2={220} y2={60 + 6 * 44 - 10} stroke="#2a2018" strokeDasharray="6 6" strokeWidth={2} />
            {stamp > 0 && (
              <g transform={`translate(0,${370}) rotate(-12) scale(${1 + (1 - backOut(stamp, 1.2)) * 1.6})`} opacity={stamp}>
                <rect x={-200} y={-80} width={400} height={160} rx={14} fill="none" stroke="#c8202a" strokeWidth={12} opacity={0.9} />
                <text x={0} y={36} textAnchor="middle" fontFamily="Anton" fontSize={110} letterSpacing={8} fill="#c8202a" opacity={0.92}>
                  BRUGT
                </text>
                {stamp2 > 0 && (
                  <text x={0} y={150} textAnchor="middle" fontFamily="Anton" fontSize={50} fill="#c8202a" opacity={stamp2 * 0.9}>
                    ÉN GANG
                  </text>
                )}
              </g>
            )}
          </g>
        </Par>
      )}
      {pulseAt(t, tS, 6) > 0.01 && <rect width={1080} height={1920} fill="#fff1c8" opacity={pulseAt(t, tS, 6) * 0.35} style={{ mixBlendMode: "screen" }} />}
      {pulseAt(t, tB, 7) > 0.01 && <rect width={1080} height={1920} fill="#fff1c8" opacity={pulseAt(t, tB, 7) * 0.3} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
