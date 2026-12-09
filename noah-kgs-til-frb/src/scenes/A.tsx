import React from "react";
import { PAL, back, clamp, easeInOut, easeOut, lerp, pulse, rnd, win } from "../lib";
import { wt } from "../data/timing";
import { Benz, Block, Puff, Room, Sky, Snow } from "../world/Env";
import { Bro, Guest, Noah, NoahBack } from "../world/Noah";

export type SP = { t: number; lt: number; d: number };
export const cam = (cx: number, cy: number, z = 1, r = 0) => `translate(540,1150) rotate(${r}) scale(${z}) translate(${-cx},${-cy})`;

const Street: React.FC<{ t: number; party?: number }> = ({ t, party = 0 }) => (
  <g>
    <Block x={-700} y={1500} w={620} h={1500} t={t} seed="a" col="#161b2e" />
    <Block x={-60} y={1500} w={760} h={1750} t={t} seed="b" col="#1d2238" party={party} partyWin={[3, 3]} />
    <Block x={720} y={1500} w={640} h={1400} t={t} seed="c" col="#151a2b" />
    <Block x={1380} y={1500} w={700} h={1600} t={t} seed="d" col="#191e31" />
    {/* fortov + vej */}
    <rect x={-1200} y={1500} width={3600} height={120} fill="#c9d4e8" />
    <rect x={-1200} y={1620} width={3600} height={1200} fill="#0c0f18" />
    <rect x={-1200} y={1620} width={3600} height={1200} fill="url(#brick)" opacity=".05" />
    {Array.from({ length: 12 }).map((_, i) => (
      <rect key={i} x={-1100 + i * 320} y={1900} width={160} height={14} fill="#e8f1ff" opacity=".35" />
    ))}
    {/* lygtepæle */}
    {[-300, 1000, 2100].map((x) => (
      <g key={x}>
        <rect x={x - 8} y={900} width={16} height={620} fill="#080a10" />
        <path d={`M${x},900 q40,-30 90,-10`} stroke="#080a10" strokeWidth="12" fill="none" />
        <ellipse cx={x + 92} cy={900} rx={26} ry={10} fill={PAL.sodium} />
        <path d={`M${x + 70},905 L${x - 120},1620 L${x + 300},1620 L${x + 114},905Z`} fill={PAL.sodium} opacity=".09" />
        <circle cx={x + 92} cy={905} r={90} fill={PAL.sodium} opacity=".35" filter="url(#soft14)" />
        <ellipse cx={x + 90} cy={1640} rx={200} ry={30} fill={PAL.sodium} opacity=".12" />
      </g>
    ))}
    {/* gadeskilt */}
    <g transform="translate(220,1260)">
      <rect x={-8} y={0} width={16} height={250} fill="#0a0c12" />
      <rect x={-150} y={-70} width={300} height={80} rx={8} fill="#f1f1ee" stroke="#1d2238" strokeWidth="6" />
      <text x={0} y={-17} textAnchor="middle" fontFamily="Anton" fontSize="46" fill="#1d2238" letterSpacing="2">2200 KBH N</text>
    </g>
  </g>
);

/** S0: Okay min bror, hva' går vi ind til – Noah og bror ved opgangen, kamera skubber ind */
export const S0: React.FC<SP> = ({ t, lt, d }) => {
  const k = easeInOut(lt / d);
  const z = lerp(0.55, 0.8, k);
  return (
    <g>
      <Sky />
      <g transform={cam(lerp(560, 640, k), lerp(1200, 1140, k), z)}>
        <Street t={t} party={0.3} />
        <g transform="translate(360,1720) scale(.62)">
          <Bro t={t} />
        </g>
        <g transform="translate(700,1740) scale(.66)">
          <NoahBack t={t} tint={PAL.sodium} />
        </g>
        <Puff x={700} y={1080} t={t} t0={0.9} />
        <Puff x={380} y={1100} t={t} t0={2.2} />
      </g>
      <Snow t={t} />
    </g>
  );
};

/** S1: 22, 2200, hvem holder festen – vinduet, ur 22:00, festlys bryder ud */
export const S1: React.FC<SP> = ({ t, lt, d }) => {
  const f = wt(1, "festen");
  const p = win(t, f - 0.1, f + 0.3);
  const k = easeOut(lt / d);
  const z = lerp(1.2, 1.55, k) + pulse(t, f, 6) * 0.1;
  return (
    <g>
      <Sky />
      <g transform={cam(560, 820, z)}>
        <Street t={t} party={p} />
        {/* digitalt ur i vinduet ved siden af */}
        <g transform="translate(560,1180)">
          <rect x={-170} y={-70} width={340} height={130} rx={12} fill="#05060a" stroke="#2a2f45" strokeWidth="6" />
          <text x={0} y={36} textAnchor="middle" fontFamily="SpaceMonoB" fontSize="96" fill="#ff3d4f" style={{ filter: "drop-shadow(0 0 12px #ff3d4f)" }}>
            {t < wt(1, "2200") ? "22:00" : "22:00"}
          </text>
        </g>
      </g>
      {p > 0 && (
        <g opacity={p}>
          {Array.from({ length: 26 }).map((_, i) => {
            const a = (i / 26) * Math.PI * 2;
            const r = 140 + (t - f) * 900 * (0.6 + rnd(`r${i}`) * 0.6);
            return <rect key={i} x={540 + Math.cos(a) * r} y={980 + Math.sin(a) * r} width={14} height={30} fill={[PAL.pink, PAL.violet, PAL.amber, PAL.ice][i % 4]} transform={`rotate(${i * 37 + t * 300} ${540 + Math.cos(a) * r} ${980 + Math.sin(a) * r})`} />;
          })}
        </g>
      )}
      <Snow t={t} />
    </g>
  );
};

/** S2: Tjekker hel' lokalet – POV-scanning af stuen */
export const S2: React.FC<SP> = ({ t, lt, d }) => {
  const k = lt / d;
  const sweep = lerp(-80, 1160, easeInOut(win(lt, 0.2, d - 0.3)));
  const pan = lerp(380, 700, easeInOut(k));
  const guests = [
    [160, 1700, 1.05, 1],
    [430, 1640, 0.9, 0],
    [700, 1720, 1.1, 1],
    [960, 1660, 0.95, 0],
    [1180, 1700, 1, 1],
  ];
  return (
    <g>
      <g transform={cam(pan, 1150, 1.0)}>
        <Room t={t} wall="#241f33" party={0.4} />
        {/* sofa */}
        <rect x={-100} y={1420} width={620} height={180} rx={40} fill="#3b2f4a" />
        <rect x={-120} y={1320} width={80} height={280} rx={30} fill="#3b2f4a" />
        {guests.map(([x, y, s, c], i) => (
          <g key={i}>
            <Guest x={x} y={y} s={s * 0.9} t={t} seed={i} cap={!!c} col="#0b0d16" />
            {Math.abs(x - pan - (sweep - 540)) < 140 && (
              <g transform={`translate(${x},${y - 420 * s})`}>
                <rect x={-90} y={-100} width={180} height={200} fill="none" stroke={PAL.ice} strokeWidth="5" strokeDasharray="30 110" />
                <text x={0} y={-118} textAnchor="middle" fontFamily="SpaceMonoB" fontSize="28" fill={PAL.ice}>OK</text>
              </g>
            )}
          </g>
        ))}
      </g>
      {/* scanner-HUD */}
      <rect x={sweep - 4} y={600} width={8} height={1320} fill={PAL.ice} opacity=".8" />
      <rect x={sweep - 120} y={600} width={120} height={1320} fill={PAL.ice} opacity=".08" />
      <g stroke={PAL.ice} strokeWidth="6" fill="none" opacity=".8">
        <path d="M80,700 v-60 h60 M1000,700 v-60 h-60 M80,1820 v60 h60 M1000,1820 v60 h-60" />
      </g>
      <text x={90} y={1860} fontFamily="SpaceMonoB" fontSize="30" fill={PAL.ice} opacity=".8">
        SCAN {Math.round(clamp(k) * 100)}% · INSTINKT
      </text>
      <circle cx={980} cy={1846} r={10} fill="#ff3d4f" opacity={Math.sin(t * 10) > 0 ? 1 : 0.2} />
    </g>
  );
};

/** S3: Helt uden at overdrive… overle-le-le-leve – Noah i sofaen, EKG-linje der hakker */
export const S3: React.FC<SP> = ({ t, lt, d }) => {
  const ov = wt(3, "overle-le-le-le-leve");
  const k = easeInOut(lt / d);
  const stut = t > ov && t < ov + 1.6;
  const ph = stut ? Math.floor((t - ov) / 0.3) : -1;
  const z = lerp(0.7, 0.85, k) + (stut ? ((t - ov) % 0.3 < 0.08 ? 0.04 : 0) : 0);
  // EKG
  const pts: string[] = [];
  for (let i = 0; i <= 120; i++) {
    const x = i * 9;
    const tt = t * 1.6 - i * 0.02;
    const beat = tt % 0.8;
    let y = 0;
    if (beat < 0.05) y = -beat * 900;
    else if (beat < 0.1) y = -45 + (beat - 0.05) * 2600;
    else if (beat < 0.15) y = 85 - (beat - 0.1) * 1700;
    if (stut && i > 60) y += Math.sin(i * 1.3 + ph) * 30;
    pts.push(`${x},${1520 + y}`);
  }
  return (
    <g>
      <g transform={cam(560, 1150, z)}>
        <Room t={t} wall="#1f2234" />
        <rect x={60} y={1380} width={960} height={240} rx={50} fill="#3b2f4a" />
        <rect x={30} y={1260} width={110} height={360} rx={40} fill="#33283f" />
        <rect x={940} y={1260} width={110} height={360} rx={40} fill="#33283f" />
        <g transform="translate(540,1700) scale(.72)">
          <Noah t={t} armL={{ a: 30, b: -40 }} armR={{ a: 30, b: -40 }} look={Math.sin(t * 1.5) * 0.6} eyes="lid" mouth={t > wt(3, "prøver") && t < ov + 1.5 ? "talk" : "closed"} />
        </g>
        <rect x={0} y={1590} width={1080} height={300} rx={0} fill="#2c2238" />
      </g>
      <g opacity=".95">
        <rect x={0} y={1440} width={1080} height={170} fill="#04060c" opacity=".55" />
        <polyline points={pts.join(" ")} fill="none" stroke={stut ? "#ff3d4f" : "#5cff9d"} strokeWidth="6" style={{ filter: `drop-shadow(0 0 10px ${stut ? "#ff3d4f" : "#5cff9d"})` }} />
        <text x={40} y={1475} fontFamily="SpaceMonoB" fontSize="28" fill={stut ? "#ff3d4f" : "#5cff9d"}>
          {stut ? "OVERLEVER…" : "PULS 88"}
        </text>
      </g>
    </g>
  );
};

/** S4: Hopper ud af Benz'en, knæk en smøg og t-t-t-tænd den */
export const S4: React.FC<SP> = ({ t, lt, d }) => {
  const bz = wt(4, "benzen");
  const sm = wt(4, "smøg");
  const td = wt(4, "t-t-t-tænd");
  const arrive = easeOut(win(t, 12.2, bz));
  const door = easeOut(win(t, bz - 0.1, bz + 0.4));
  const out = easeOut(win(t, bz + 0.1, bz + 0.8));
  // tre flimmer før flammen
  let fl = 0;
  const st = td - 0.62;
  if (t > st) {
    const i = Math.floor((t - st) / 0.16);
    if (i < 3) fl = (t - st) % 0.16 < 0.06 ? 0.6 : 0;
    else fl = 1;
  }
  const z = lerp(0.62, 1.15, easeInOut(win(t, sm - 0.4, td)));
  const cx = lerp(600, 760, easeInOut(win(t, sm - 0.4, td)));
  const cy = lerp(1300, 1000, easeInOut(win(t, sm - 0.4, td)));
  return (
    <g>
      <Sky />
      <g transform={cam(cx, cy, z)}>
        <Street t={t} />
        <g transform={`translate(${lerp(-800, 560, arrive)},1800) scale(.75)`}>
          <Benz t={t} door={door} wheelRot={-arrive * 720} />
        </g>
        {out > 0 && (
          <g transform={`translate(${lerp(560, 760, out)},1830) scale(.72)`} opacity={clamp(out * 3)}>
            <Noah
              t={t}
              hood={0}
              armR={t > sm - 0.3 ? { a: -30, b: -120, item: "cig" } : { a: 10, b: 5 }}
              armL={t > td - 0.8 ? { a: -38, b: -105, item: "lighter" } : { a: 10, b: 5 }}
              ember={fl * (t > td ? 0.6 : 0.2)}
              look={0.1}
              mouth={t > sm ? "smirk" : "closed"}
            />
          </g>
        )}
      </g>
      {fl > 0.5 && <rect x={0} y={0} width={1080} height={1920} fill="#ffb347" opacity={0.08 * fl} />}
      <Snow t={t} />
    </g>
  );
};

/** S5: Nej faktisk, rist den – ekstrem close-up af glød */
export const S5: React.FC<SP> = ({ t, lt, d }) => {
  const r = wt(5, "rist");
  const g = easeOut(win(t, r - 0.05, r + 0.35));
  const z = lerp(1, 1.25, easeOut(lt / d)) + pulse(t, r, 7) * 0.12;
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="#07060a" />
      <g transform={`translate(540,1180) scale(${z}) rotate(-12)`}>
        <circle r={420 + g * 300} fill="url(#glowA)" opacity={0.5 + g * 0.5} />
        {/* cigaret */}
        <rect x={-700} y={-40} width={700} height={80} rx={30} fill="#f3eee4" />
        <rect x={-700} y={-40} width={200} height={80} rx={20} fill="#d9a35c" />
        {Array.from({ length: 8 }).map((_, i) => (
          <line key={i} x1={-680 + i * 24} y1={-36} x2={-690 + i * 24} y2={36} stroke="#b07a3a" strokeWidth="3" />
        ))}
        <path d="M0,-40 C30,-44 60,-30 70,0 C60,30 30,44 0,40Z" fill="#2a1a12" />
        <path d="M6,-34 C30,-36 52,-24 60,0 C52,24 30,36 6,34Z" fill="#ff5a1c" opacity={0.5 + g * 0.5} />
        <path d="M14,-24 C32,-24 44,-14 48,0 C44,14 32,24 14,24Z" fill="#ffd27a" opacity={g} />
        {/* flamme fra lighter */}
        <g transform={`translate(110,10) rotate(-78) scale(${0.6 + g * 1.4})`} opacity={g}>
          <path d="M0,0 C-40,-50 -26,-120 0,-170 C26,-120 40,-50 0,0Z" fill="#ffb347" />
          <path d="M0,0 C-20,-30 -14,-70 0,-100 C14,-70 20,-30 0,0Z" fill="#fff4cc" />
          <path d="M0,0 C-8,-10 -6,-26 0,-36 C6,-26 8,-10 0,0Z" fill="#6ab8ff" />
        </g>
        {/* gnister */}
        {Array.from({ length: 22 }).map((_, i) => {
          const a = rnd(`sa${i}`) * Math.PI - Math.PI;
          const s = (t - r) * (300 + rnd(`ss${i}`) * 700);
          if (t < r) return null;
          return <circle key={i} cx={60 + Math.cos(a) * s} cy={Math.sin(a) * s + (t - r) * (t - r) * 400} r={4 + rnd(`sr${i}`) * 5} fill="#ffcf86" opacity={Math.max(0, 1 - (t - r) * 1.2)} />;
        })}
      </g>
      <Puff x={600} y={1120} t={t} t0={r + 0.2} s={2.2} col="#9a9aa8" />
    </g>
  );
};

/** S6: Vent lidt, den er på hovedet, bror, vend den – billedet vender rundt */
export const S6: React.FC<SP> = ({ t }) => {
  const hv = wt(6, "hovedet");
  const vd = wt(6, "vend");
  const flip = easeInOut(win(t, vd - 0.1, vd + 0.35));
  const rot = lerp(180, 360, flip) - 180;
  const inR = easeOut(win(t, 17.3, hv));
  return (
    <g>
      <Sky top="#0a0710" mid="#1b1230" bot="#3a1f3e" />
      <g transform={`translate(540,1240) rotate(${rot + (1 - inR) * -40}) translate(-540,-1240)`}>
        <g transform={cam(560, 1180, 0.82)}>
          <g transform="translate(560,1900) scale(.95)">
            <Noah t={t} armR={{ a: -25, b: -118, item: "cig" }} armL={{ a: 10, b: 5 }} phoneFlip={1 - flip} ember={0.4} look={-0.2} eyes={t > hv ? "wide" : "normal"} mouth={t > hv && t < vd ? "o" : "smirk"} />
          </g>
          <g transform="translate(120,1900) scale(.9)">
            <Bro t={t} armUp={easeOut(win(t, hv, hv + 0.3)) * 0.7} />
          </g>
        </g>
      </g>
      <g opacity={flip < 1 && flip > 0 ? 1 : 0}>
        <path d={`M540,1240 m-560,0 a560,560 0 0,1 1120,0`} stroke="#fff" strokeWidth="10" fill="none" strokeDasharray="40 40" opacity=".35" transform={`rotate(${t * 400} 540 1240)`} />
      </g>
      <Snow t={t} op={0.6} />
    </g>
  );
};

/** S7: Hætte på som '09, helt glemt at jeg' kendis – VHS 2009, så blitz-regn */
export const S7: React.FC<SP> = ({ t, lt, d }) => {
  const h = wt(7, "hætte");
  const ke = wt(7, "kendis");
  const hood = easeOut(win(t, h - 0.1, h + 0.45));
  const vhs = t > wt(7, "som") - 0.05 && t < wt(7, "helt");
  const z = lerp(1.05, 1.3, easeInOut(lt / d)) + pulse(t, ke, 6) * 0.1;
  return (
    <g>
      <Sky top="#05070e" mid="#121a35" bot="#24345f" />
      <g transform={cam(540, 1060, z)}>
        <Block x={-200} y={1600} w={1500} h={1400} t={t} seed="k" col="#141a2e" />
        <g transform="translate(540,1900) scale(.95)">
          <Noah t={t} hood={hood} armR={t < h + 0.5 ? { a: 160 - hood * 20, b: 30 } : { a: 10, b: 5 }} armL={t < h + 0.5 ? { a: 160 - hood * 20, b: 30 } : { a: 10, b: 5 }} look={t > ke ? 0.6 : 0} mouth={t > ke ? "smirk" : "closed"} eyes={t > ke ? "lid" : "normal"} />
        </g>
      </g>
      {/* blitz fra telefoner */}
      {t > ke - 0.1 &&
        Array.from({ length: 9 }).map((_, i) => {
          const ft = ke - 0.1 + rnd(`ft${i}`) * 0.7;
          const a = clamp(1 - (t - ft) * 5);
          if (t < ft) return null;
          const x = 80 + rnd(`fx${i}`) * 920, y = 760 + rnd(`fy${i}`) * 1100;
          return (
            <g key={i}>
              <circle cx={x} cy={y} r={160} fill="url(#glowW)" opacity={a} />
              <rect x={x - 40} y={y - 70} width={80} height={140} rx={12} fill="#111" opacity={0.9} />
              <circle cx={x} cy={y - 40} r={10} fill="#fff" opacity={a} />
            </g>
          );
        })}
      {vhs && (
        <g>
          <rect x={0} y={0} width={1080} height={1920} fill="#2a4fff" opacity=".12" />
          {Array.from({ length: 30 }).map((_, i) => (
            <rect key={i} x={0} y={(i * 67 + t * 600) % 1920} width={1080} height={3} fill="#fff" opacity=".12" />
          ))}
          <text x={70} y={1820} fontFamily="SpaceMonoB" fontSize="52" fill="#fff" opacity=".9">▶ PLAY</text>
          <text x={1010} y={1820} textAnchor="end" fontFamily="SpaceMonoB" fontSize="44" fill="#fff" opacity=".9">JAN. 2009</text>
        </g>
      )}
      <Snow t={t} op={0.7} />
    </g>
  );
};

/** S8: Kom uden booze – Noah viser tomme hænder, flasker krydses ud */
export const S8: React.FC<SP> = ({ t, lt, d }) => {
  const bz = wt(8, "booze");
  const be = wt(8, "bekendt");
  const z = lerp(0.8, 0.9, easeInOut(lt / d));
  const palms = easeOut(win(t, bz - 0.2, bz + 0.2));
  return (
    <g>
      <g transform={cam(540, 1150, z)}>
        <Room t={t} wall="#2a2236" party={0.3} />
        {/* dør åben */}
        <rect x={60} y={560} width={360} height={940} fill="#0c0a12" />
        <rect x={60} y={560} width={360} height={940} fill="none" stroke="#d9d2c2" strokeWidth="14" />
        <g transform="translate(560,1880) scale(.9)">
          <Noah t={t} hood={1} armL={{ a: lerp(10, 60, palms), b: lerp(5, -70, palms), open: palms > 0.5 }} armR={{ a: lerp(10, 60, palms), b: lerp(5, -70, palms), open: palms > 0.5 }} mouth={t > be ? "smirk" : "talk"} />
        </g>
      </g>
      {/* flasker der krydses ud */}
      {[0, 1, 2].map((i) => {
        const a = easeOut(win(t, bz + i * 0.12, bz + 0.3 + i * 0.12));
        const x = 260 + i * 280;
        return (
          <g key={i} opacity={a} transform={`translate(${x},${880}) scale(${0.6 + a * 0.4}) rotate(${(i - 1) * 10})`}>
            <path d="M-36,120 L-36,-20 C-36,-50 -14,-60 -14,-90 L-14,-140 L14,-140 L14,-90 C14,-60 36,-50 36,-20 L36,120Z" fill="#2f6b3a" stroke="#9fe0aa" strokeWidth="4" opacity=".9" />
            <rect x={-30} y={10} width={60} height={50} fill="#e8e0c8" />
            <line x1={-90} y1={-120} x2={90} y2={130} stroke="#ff3d4f" strokeWidth="18" strokeLinecap="round" opacity={easeOut(win(t, bz + 0.25 + i * 0.12, bz + 0.45 + i * 0.12))} />
          </g>
        );
      })}
    </g>
  );
};

/** S9: Ahh, jeg' helt lam, hva' stemningen? – stemnings-måler falder */
export const S9: React.FC<SP> = ({ t, lt, d }) => {
  const lm = wt(9, "lam");
  const stg = wt(9, "stemningen");
  const needle = lerp(-60, 70, 0) + (t > lm ? -easeOut(win(t, lm, lm + 0.5)) * 0 : 0);
  const v = lerp(60, -70, back(win(t, lm - 0.1, lm + 0.5)));
  const wob = t > stg ? Math.sin(t * 30) * 4 * Math.exp(-(t - stg) * 3) : 0;
  const z = lerp(0.72, 0.8, easeInOut(lt / d));
  return (
    <g>
      <g transform={cam(540, 1150, z)}>
        <Room t={t} wall="#1d1c26" dull={1} />
        {[
          [150, 1740, 0.95, 1],
          [380, 1700, 0.85, 0],
          [720, 1720, 0.9, 1],
          [940, 1690, 0.85, 0],
        ].map(([x, y, s, c], i) => (
          <Guest key={i} x={x} y={y} s={s} t={t * 0.2} seed={i + 3} cap={!!c} col="#0e1018" />
        ))}
        <g transform="translate(560,1900) scale(.85)">
          <Noah t={t} hood={1} armL={{ a: 10, b: 5 }} armR={{ a: 10, b: 5 }} eyes="lid" mouth="closed" look={Math.sin(t * 0.8) * 0.5} />
        </g>
      </g>
      {/* måler */}
      <g transform="translate(540,1880)">
        <path d="M-260,0 A260,260 0 0,1 260,0" fill="#0a0b12" stroke="#d9d2c2" strokeWidth="8" opacity=".95" />
        <path d="M-230,0 A230,230 0 0,1 -115,-199" stroke="#ff3d4f" strokeWidth="26" fill="none" />
        <path d="M-115,-199 A230,230 0 0,1 115,-199" stroke="#ffb347" strokeWidth="26" fill="none" />
        <path d="M115,-199 A230,230 0 0,1 230,0" stroke="#5cff9d" strokeWidth="26" fill="none" />
        <g transform={`rotate(${v + wob + needle * 0})`}>
          <path d="M-8,0 L0,-210 L8,0Z" fill="#fff" />
        </g>
        <circle r={18} fill="#fff" />
        <text x={0} y={-90} textAnchor="middle" fontFamily="SpaceMonoB" fontSize="30" fill="#d9d2c2">STEMNING</text>
      </g>
    </g>
  );
};
