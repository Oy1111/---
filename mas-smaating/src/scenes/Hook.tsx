import React from "react";
import { C, P2, clamp, easeInOut, easeOut, inv, lerp, mix, on, pulse, rng } from "../lib";
import { at } from "../data/timing";
import { Cam, Frame, SP, handheld } from "../engine/Scene";
import { Bokeh, Dust, Glint, Halo, Haze, Moon, StarTrails, Trail } from "../engine/Light";
import { Sky } from "../engine/City";
import { Figure, POSES, walkPose } from "../engine/Figure";

/** hook-linjer: hook 1 = linje 12–17, hook 2 = 18–23 (v=2) */
const HL = (v: number | undefined, i: number) => (v === 2 ? 18 : 12) + i;

/* ───────────── H1 · TRYK KOBLING: pedalerne – sneakeren trykker koblingen; billedet dobbelt-eksponeres ───────────── */
const Pedals: React.FC<{ t: number; press: number; hue: string }> = ({ t, press, hue }) => {
  // fodrum set fra siden: pedalarm hænger fra omdrejningspunktet, skoen træder koblingen ind mod skærmvæggen
  const P = [790, 640];
  const ang = (-press * 20 * Math.PI) / 180;
  const arm = [-120, 610];
  const pad = [P[0] + arm[0] * Math.cos(ang) - arm[1] * Math.sin(ang), P[1] + arm[0] * Math.sin(ang) + arm[1] * Math.cos(ang)];
  const heel = [190 + press * 150, 1525 - press * 30];
  const toe = [pad[0] - 34, pad[1] + 40];
  const sa = Math.atan2(toe[1] - heel[1], toe[0] - heel[0]);
  const ss = Math.hypot(toe[0] - heel[0], toe[1] - heel[1]) / 540;
  const loc = (x: number, y: number) => [heel[0] + (x * Math.cos(sa) - y * Math.sin(sa)) * ss, heel[1] + (x * Math.sin(sa) + y * Math.cos(sa)) * ss];
  const hemL = loc(-30, -150);
  const hemR = loc(215, -150);
  const knee = [150 + press * 120, 1000 - press * 20];
  const deg = (sa * 180) / Math.PI;
  return (
    <g>
      <rect x={-200} y={-200} width={1480} height={2320} fill="#05060b" />
      {/* skærmvæg + gulv */}
      <path d="M930,380 L1280,300 L1280,1480 L1120,1450Z" fill="#0b0e17" />
      <path d="M930,380 L1120,1450" stroke="#262d40" strokeWidth={6} />
      <path d="M-200,1560 L1120,1450 L1280,1480 L1280,2200 L-200,2200Z" fill="#0c0f19" />
      <path d="M-200,1560 L1120,1450" stroke={hue} strokeWidth={4} opacity={0.35} />
      {Array.from({ length: 14 }).map((_, i) => (
        <line key={i} x1={-160 + i * 95} y1={1600 - i * 8} x2={-260 + i * 110} y2={2150} stroke="#141828" strokeWidth={9} />
      ))}
      <Halo x={260} y={1700} r={900} color={hue} op={0.3} />
      <Halo x={1000} y={900} r={500} color="#7fa6ff" op={0.12} />
      {/* bremse + speeder bagved (mørkere) */}
      <g opacity={0.55}>
        <path d={`M${P[0] + 90},${P[1] - 30} L${P[0] - 10},${P[1] + 560}`} stroke="#1b2030" strokeWidth={34} strokeLinecap="round" />
        <rect x={P[0] - 60} y={P[1] + 540} width={44} height={200} rx={14} fill="#1e2333" stroke="#373e55" strokeWidth={3} />
        <path d={`M${P[0] + 210},${P[1] + 40} L${P[0] + 180},${P[1] + 640}`} stroke="#1b2030" strokeWidth={22} strokeLinecap="round" />
        <rect x={P[0] + 150} y={P[1] + 560} width={36} height={300} rx={12} fill="#1e2333" stroke="#373e55" strokeWidth={3} />
      </g>
      {/* koblingspedal */}
      <g transform={`translate(${P[0]},${P[1]}) rotate(${-press * 20})`}>
        <path d="M18,-40 Q60,250 -120,610" stroke="#232a3d" strokeWidth={40} fill="none" strokeLinecap="round" />
        <path d="M30,-40 Q72,250 -108,610" stroke={hue} strokeWidth={5} fill="none" opacity={0.55} />
        <g transform="translate(-120,610) rotate(10)">
          <rect x={-46} y={-130} width={56} height={260} rx={18} fill="#262c40" stroke={hue} strokeWidth={5} />
          {Array.from({ length: 7 }).map((_, j) => (
            <rect key={j} x={-56} y={-112 + j * 34} width={18} height={14} rx={6} fill="#3a425a" />
          ))}
        </g>
        <circle cx={0} cy={0} r={22} fill="#2c3346" stroke="#4a536c" strokeWidth={4} />
      </g>
      {/* sneaker i profil */}
      <g transform={`translate(${heel[0]},${heel[1]}) rotate(${deg}) scale(${ss})`}>
        <ellipse cx={270} cy={18} rx={300} ry={22} fill="#000" opacity={0.6} filter="url(#glow8)" />
        <path d="M-6,-45 L-18,-150 Q-14,-196 40,-200 L150,-196 Q205,-190 236,-152 L310,-122 Q430,-110 505,-88 Q560,-72 560,-44Z" fill="#e9e2d2" />
        <path d="M-6,-45 L-18,-150 Q-14,-196 40,-200 L80,-198 Q40,-140 60,-45Z" fill="#cfc7b5" />
        <path d="M150,-196 Q205,-190 236,-152 L320,-120 Q300,-150 250,-185Z" fill="#d8d0bf" />
        {[0, 1, 2, 3].map((j) => (
          <line key={j} x1={170 + j * 36} y1={-182 + j * 12} x2={196 + j * 36} y2={-150 + j * 10} stroke="#2e3341" strokeWidth={9} strokeLinecap="round" />
        ))}
        <path d="M90,-70 Q230,-150 400,-100" stroke={hue} strokeWidth={14} fill="none" strokeLinecap="round" />
        <path d="M-14,0 L535,0 Q566,-6 566,-30 L560,-48 L-20,-48 Q-30,-22 -14,0Z" fill="#f6f1e6" />
        <path d="M-14,0 L535,0 Q566,-6 566,-30" stroke="#a9a293" strokeWidth={5} fill="none" />
        {Array.from({ length: 11 }).map((_, j) => (
          <line key={j} x1={10 + j * 50} y1={-4} x2={10 + j * 50} y2={-16} stroke="#b9b2a3" strokeWidth={5} />
        ))}
        <path d="M-18,-150 Q-14,-196 40,-200 L150,-196 Q205,-190 236,-152 L310,-122 Q430,-110 505,-88 Q560,-72 560,-44" stroke={hue} strokeWidth={5} fill="none" opacity={0.8} />
      </g>
      {/* bukseben (baggy) – hælder ned over skoens skaft */}
      <defs>
        <linearGradient id="gPant" x1="0" y1="0" x2="1" y2="0.3">
          <stop offset="0" stopColor="#0a0e18" />
          <stop offset="1" stopColor="#1b2338" />
        </linearGradient>
      </defs>
      <path d={`M-300,${knee[1] - 190} Q${knee[0] - 120},${knee[1] - 200} ${knee[0] + 20},${knee[1] - 70} L${knee[0] + 110},${knee[1] + 40} L${hemR[0]},${hemR[1]} Q${(hemL[0] + hemR[0]) / 2},${(hemL[1] + hemR[1]) / 2 + 40} ${hemL[0]},${hemL[1]} L${knee[0] - 60},${knee[1] + 120} L-300,${knee[1] + 130}Z`} fill="url(#gPant)" />
      <path d={`M-300,${knee[1] - 190} Q${knee[0] - 120},${knee[1] - 200} ${knee[0] + 20},${knee[1] - 70} L${knee[0] + 110},${knee[1] + 40} L${hemR[0]},${hemR[1]}`} stroke={hue} strokeWidth={6} fill="none" opacity={0.75} strokeLinejoin="round" />
      <path d={`M${knee[0] + 10},${knee[1] - 20} L${(knee[0] + hemR[0]) / 2},${(knee[1] + hemR[1]) / 2}`} stroke="#2a3450" strokeWidth={5} opacity={0.8} />
      <path d={`M${knee[0] - 160},${knee[1] - 120} Q${knee[0] - 60},${knee[1] - 100} ${knee[0] + 20},${knee[1] - 40}`} stroke="#2a3450" strokeWidth={5} fill="none" opacity={0.8} />
      <Dust t={t} n={30} area={[0, 600, 1080, 1100]} color="#ffe2b0" op={0.4} />
    </g>
  );
};

export const H1Kobling: React.FC<SP> = ({ t, lt, v }) => {
  const L = HL(v, 0);
  const tryk = at("tryk", L);
  const kob = at("kobling,", L);
  const ford = at("fordobling", L);
  const press = easeOut(inv(tryk - 0.05, kob + 0.05, t));
  const dbl = easeOut(inv(ford - 0.04, ford + 0.25, t));
  const copies = v === 2 ? 4 : 2;
  const hue = v === 2 ? C.red : C.amber;
  const punch = pulse(t, kob, 6);
  const hh = handheld(t, 0.7, 540, 1050);
  const body = <Pedals t={t} press={press} hue={hue} />;
  return (
    <Frame>
      <Cam c={{ z: 1.05 + lt * 0.02 + punch * 0.04, ...hh }}>
        {dbl <= 0 ? (
          body
        ) : (
          <g>
            {body}
            {Array.from({ length: copies - 1 }).map((_, i) => {
              const off = (i + 1) * 90 * dbl * (i % 2 === 0 ? 1 : -1);
              return (
                <g key={i} transform={`translate(${off},${-off * 0.25})`} opacity={0.55} style={{ mixBlendMode: "screen" }}>
                  {body}
                </g>
              );
            })}
          </g>
        )}
        {/* ×2 malet med lys */}
        {dbl > 0 && (
          <g transform="translate(420,780)" opacity={dbl}>
            <Trail fn={(u) => [lerp(-120, 0, u), lerp(-110, 0, u)]} u0={0} u1={clamp(dbl * 2)} w={14} color={hue} glow={1.8} />
            <Trail fn={(u) => [lerp(-120, 0, u), lerp(0, -110, u)]} u0={0} u1={clamp(dbl * 2 - 0.4)} w={14} color={hue} glow={1.8} />
            <text x={40} y={0} fontFamily="Anton" fontSize={200} fill="#fff3dc" style={{ filter: `drop-shadow(0 0 20px ${hue})` }}>
              {v === 2 ? "4" : "2"}
            </text>
          </g>
        )}
      </Cam>
    </Frame>
  );
};

/* ───────────── H2 · HOP IND: bilen på våd gade – døren går op, han hopper ind (multipel eksponering) ───────────── */
const CarSide: React.FC<{ x: number; y: number; s: number; door: number; inside: number; drive?: number }> = ({ x, y, s, door, inside }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <defs>
      <linearGradient id="gCar" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#2a3146" />
        <stop offset="0.35" stopColor="#0d1019" />
        <stop offset="0.6" stopColor="#05060a" />
        <stop offset="1" stopColor="#11141e" />
      </linearGradient>
    </defs>
    {/* genskin i vejen */}
    <g transform="translate(0,470) scale(1,-1)" opacity={0.25}>
      <path d="M0,150 Q10,115 120,110 L300,100 L380,35 Q410,22 470,20 L620,20 Q670,22 700,50 L760,105 L880,120 Q905,130 905,170 L905,205 Q905,232 880,235 L25,235 Q0,232 0,205Z" fill="#1a2030" filter="url(#glow8)" />
    </g>
    <ellipse cx={452} cy={240} rx={470} ry={22} fill="#000" opacity={0.7} filter="url(#glow8)" />
    <path d="M0,150 Q10,115 120,110 L300,100 L380,35 Q410,22 470,20 L620,20 Q670,22 700,50 L760,105 L880,120 Q905,130 905,170 L905,205 Q905,232 880,235 L815,235 A72,72 0 0 0 671,235 L253,235 A72,72 0 0 0 109,235 L25,235 Q0,232 0,205Z" fill="url(#gCar)" stroke="#3a4360" strokeWidth={3} />
    {/* lak-refleks: lyslinje langs siden */}
    <path d="M30,150 L880,140" stroke="#cfd9ee" strokeWidth={4} opacity={0.5} />
    <path d="M30,150 L880,140" stroke={C.amber} strokeWidth={10} opacity={0.15} filter="url(#glow3)" />
    {/* ruder */}
    <path d="M318,98 L392,40 Q410,30 460,29 L520,29 L520,100Z" fill="#0a1222" stroke="#2b3550" strokeWidth={3} />
    <path d="M535,29 L615,29 Q655,31 680,55 L728,100 L535,100Z" fill={mix("#0a1222", "#ffd9a0", inside)} stroke="#2b3550" strokeWidth={3} />
    {/* kabinelys når døren åbner */}
    {door > 0 && <rect x={530} y={30} width={205} height={180} fill="#ffd9a0" opacity={door * 0.85} />}
    {/* fordør (svinger ud: bliver smallere mod hængslet) */}
    <g transform={`translate(740,0) scale(${1 - door * 0.55},1) translate(-740,0)`}>
      <path d="M530,100 L535,29 L615,29 Q655,31 680,55 L728,100 L740,105 L745,210 L530,212Z" fill={door > 0 ? "url(#gCar)" : "none"} stroke="#4a5577" strokeWidth={3} />
      <rect x={560} y={128} width={50} height={10} rx={5} fill="#8a93aa" />
    </g>
    {/* fælge */}
    {[181, 743].map((wx) => (
      <g key={wx}>
        <circle cx={wx} cy={235} r={64} fill="#050608" />
        <circle cx={wx} cy={235} r={44} fill="#1a1e2a" stroke="#9aa3b8" strokeWidth={4} />
        {Array.from({ length: 6 }).map((_, i) => (
          <line key={i} x1={wx} y1={235} x2={wx + Math.cos((i * Math.PI) / 3) * 40} y2={235 + Math.sin((i * Math.PI) / 3) * 40} stroke="#b9c1d4" strokeWidth={6} />
        ))}
        <Glint x={wx - 18} y={215} s={18} color="#ffffff" op={0.8} />
      </g>
    ))}
    {/* lygter */}
    <Halo x={898} y={150} r={160} color="#eaf4ff" op={0.9} />
    <ellipse cx={890} cy={150} rx={18} ry={10} fill="#ffffff" />
    <Halo x={6} y={140} r={120} color={C.red} op={0.9} />
    <rect x={0} y={128} width={14} height={24} fill={C.red} />
  </g>
);

export const H2Hop: React.FC<SP> = ({ t, lt, v }) => {
  const L = HL(v, 1);
  const bil = at("bilen,", L);
  const hop = at("hop", L);
  const ind = at("ind", L);
  const door = easeOut(inv(bil - 0.1, bil + 0.25, t)) * (1 - easeOut(inv(ind + 0.05, ind + 0.3, t)));
  const inside = on(t, bil, 0.3) * (1 - on(t, ind + 0.4, 0.4) * 0.5);
  const drive = v === 2 ? easeOut(inv(ind, ind + 0.9, t)) : 0;
  const carX = 90 + drive * 900;
  const hh = handheld(t, 0.5, 540, 1100);
  // hop-sekvens: 3 eksponeringer der bevæger sig hen mod døren
  const seq = [
    { k: 0, x: 420, y: 1500, pose: walkPose(0.1) },
    { k: 1, x: 560, y: 1490, pose: walkPose(0.45) },
    { k: 2, x: 700, y: 1480, pose: { ...walkPose(0.2), crouch: 0.35, lean: 26, legL: [30, 50] as [number, number], legR: [-10, 20] as [number, number] } },
  ];
  return (
    <Frame>
      <Cam c={{ z: 1.03 + lt * 0.02, ...hh }}>
        <Sky horizon={1150} top="#04060d" mid="#0b1530" bot="#2a3760" />
        <StarTrails px={820} py={520} t={lt * 3 + 3} n={60} rMax={800} op={0.6} />
        {/* facader bag bilen */}
        {Array.from({ length: 9 }).map((_, i) => {
          const r = rng(i + 700);
          const x = -150 + i * 160;
          const h = 400 + r() * 380;
          return (
            <g key={i}>
              <rect x={x} y={1260 - h} width={150} height={h} fill={mix("#0d1324", "#202b48", r())} />
              {Array.from({ length: 12 }).map((_, j) => (r() < 0.4 ? <rect key={j} x={x + 16 + (j % 3) * 44} y={1260 - h + 30 + Math.floor(j / 3) * 80} width={26} height={40} fill={r() < 0.8 ? C.sodium : "#bcd6ff"} opacity={0.8} /> : null))}
            </g>
          );
        })}
        {/* fortov + vej */}
        <rect x={-200} y={1260} width={1480} height={80} fill="#141a28" />
        <rect x={-200} y={1340} width={1480} height={900} fill="#0a0d16" />
        {/* trafik bag: lysstriber */}
        <Trail fn={(u) => [lerp(-200, 1300, u), 1350]} u0={0} u1={1} w={9} color={C.red} glow={1} />
        <Trail fn={(u) => [lerp(1300, -200, u), 1375]} u0={0} u1={1} w={9} color="#eaf4ff" glow={1} />
        <g opacity={0.25}>
          <Trail fn={(u) => [lerp(-200, 1300, u), 1460]} u0={0} u1={1} w={30} color={C.red} glow={0.6} />
        </g>
        {/* lygtepæl */}
        <rect x={930} y={720} width={14} height={560} fill="#090b12" />
        <Halo x={937} y={720} r={260} color={C.sodium} op={0.9} />
        <ellipse cx={900} cy={1600} rx={300} ry={60} fill={C.sodium} opacity={0.1} filter="url(#glow20)" />
        {/* bilens røde spor når den kører (hook 2) */}
        {drive > 0 && <Trail fn={(u) => [lerp(96, carX + 6, u), 1520 + 140 * 0.98]} u0={0} u1={1} w={16} color={C.red} glow={1.6} />}
        <CarSide x={carX} y={1380} s={0.98} door={door} inside={inside} />
        {/* spøgelses-hop */}
        {seq.map((q) => {
          const k = on(t, hop - 0.25 + q.k * 0.12, 0.1);
          const gone = on(t, ind + 0.05, 0.2);
          if (k <= 0 || drive > 0.3) return null;
          const last = q.k === 2;
          return last ? (
            <Figure key={q.k} x={q.x} y={q.y + 170} s={0.5} pose={q.pose} rim={C.amber} rim2="#ffd9a0" op={k * (1 - gone)} />
          ) : (
            <Figure key={q.k} x={q.x} y={q.y + 170} s={0.5} pose={q.pose} ghost={C.ghost} op={0.3 * k * (1 - gone)} />
          );
        })}
        {t < hop - 0.2 && <Figure x={330} y={1670} s={0.5} pose={walkPose(lt * 1.4)} ghost={C.ghost} op={0.28} />}
        <Haze t={t} y={1250} op={0.12} />
      </Cam>
    </Frame>
  );
};

/* ───────────── H3 · URET: lang eksponering af et ur – viserne smøres ud, tiden løber ───────────── */
export const H3Uret: React.FC<SP> = ({ t, lt, v }) => {
  const L = HL(v, 2);
  const dag = at("dagen", L);
  const rush = on(t, dag - 0.1, 0.3);
  const speed = 1 + rush * (v === 2 ? 14 : 8);
  const cx = 540;
  const cy = 1180;
  const R = 400;
  const secA = (lt * 6 + rush * (t - dag) * 40) * speed * 0.15;
  const minA = lt * 0.6 + rush * Math.max(0, t - dag) * 6;
  const hourA = minA / 12;
  const red = v === 2 ? 1 : rush;
  const hh = handheld(t, 0.5, 540, 1080);
  const fan = Math.min(Math.PI * 1.9, 0.6 + rush * 3);
  const handPt = (a: number, l: number): P2 => [cx + Math.sin(a) * l, cy - Math.cos(a) * l];
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.03 + pulse(t, dag, 4) * 0.05, ...hh }}>
        <Sky horizon={1700} top="#03050b" mid="#0a1226" bot="#1c2645" />
        <StarTrails px={cx} py={cy} t={lt * 4 + 4 + rush * 6} n={120} rMax={1300} />
        {/* urkasse + pæl */}
        <rect x={cx - 22} y={cy + R} width={44} height={800} fill="#0a0c13" />
        <circle cx={cx} cy={cy} r={R + 46} fill="#0b0d14" stroke="#2c3346" strokeWidth={10} />
        <circle cx={cx} cy={cy} r={R} fill="#f1ead8" />
        <circle cx={cx} cy={cy} r={R} fill={C.sodium} opacity={0.2} />
        <circle cx={cx} cy={cy} r={R} fill="none" stroke={mix(C.amber, C.red, red)} strokeWidth={10} opacity={0.6} filter="url(#glow8)" />
        {/* streger */}
        {Array.from({ length: 60 }).map((_, i) => {
          const a = (i / 60) * Math.PI * 2;
          const big = i % 5 === 0;
          const p0 = handPt(a, R - (big ? 54 : 26));
          const p1 = handPt(a, R - 12);
          return <line key={i} x1={p0[0]} y1={p0[1]} x2={p1[0]} y2={p1[1]} stroke="#1a1e28" strokeWidth={big ? 12 : 4} />;
        })}
        {/* time-/minutviser */}
        <line x1={cx} y1={cy} x2={handPt(hourA + 1.2, R * 0.5)[0]} y2={handPt(hourA + 1.2, R * 0.5)[1]} stroke="#11141c" strokeWidth={26} strokeLinecap="round" />
        {/* minutviseren smøres ud når tiden løber */}
        {rush > 0 && (
          <path
            d={`M${cx},${cy} L${handPt(minA - Math.min(5.5, rush * 4), R * 0.78)[0]},${handPt(minA - Math.min(5.5, rush * 4), R * 0.78)[1]} A${R * 0.78},${R * 0.78} 0 ${Math.min(5.5, rush * 4) > Math.PI ? 1 : 0} 1 ${handPt(minA, R * 0.78)[0]},${handPt(minA, R * 0.78)[1]}Z`}
            fill="#11141c"
            opacity={0.25}
          />
        )}
        <line x1={cx} y1={cy} x2={handPt(minA, R * 0.78)[0]} y2={handPt(minA, R * 0.78)[1]} stroke="#11141c" strokeWidth={16} strokeLinecap="round" />
        {/* sekundviser: vifte (lang eksponering) */}
        <path
          d={`M${cx},${cy} L${handPt(secA - fan, R * 0.9)[0]},${handPt(secA - fan, R * 0.9)[1]} A${R * 0.9},${R * 0.9} 0 ${fan > Math.PI ? 1 : 0} 1 ${handPt(secA, R * 0.9)[0]},${handPt(secA, R * 0.9)[1]}Z`}
          fill={C.red}
          opacity={0.22}
        />
        <line x1={cx} y1={cy} x2={handPt(secA, R * 0.9)[0]} y2={handPt(secA, R * 0.9)[1]} stroke={C.red} strokeWidth={6} />
        <circle cx={cx} cy={cy} r={20} fill={C.red} />
        {/* glas-refleks */}
        <path d={`M${cx - R * 0.7},${cy - R * 0.5} Q${cx - R * 0.2},${cy - R * 0.95} ${cx + R * 0.5},${cy - R * 0.75}`} stroke="#ffffff" strokeWidth={22} fill="none" opacity={0.25} strokeLinecap="round" />
        <Halo x={cx} y={cy} r={760} color={mix(C.sodium, C.red, red * 0.6)} op={0.25 + rush * 0.2} />
        <Dust t={t} n={30} />
      </Cam>
    </Frame>
  );
};

/* ───────────── H4 · SHOPPING: pengene regner ned som lysstriber; poser i hænderne ───────────── */
const Bag: React.FC<{ x: number; y: number; s: number; c: string; rot?: number }> = ({ x, y, s, c, rot = 0 }) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`}>
    <path d="M-40,-90 Q0,-150 40,-90" stroke="#d9cfa8" strokeWidth={8} fill="none" />
    <rect x={-70} y={-90} width={140} height={170} rx={6} fill={c} />
    <rect x={-70} y={-90} width={40} height={170} fill="#000" opacity={0.25} />
    <rect x={-70} y={-90} width={140} height={16} fill="#fff" opacity={0.15} />
  </g>
);

export const H4Shopping: React.FC<SP> = ({ t, lt, v }) => {
  const L = HL(v, 3);
  const penge = at("penge", L);
  const shop = at("shopping", L);
  const rain = on(t, penge - 0.1, 0.2);
  const bags = on(t, shop, 0.25);
  const r = rng(v === 2 ? 131 : 121);
  const notes = Array.from({ length: v === 2 ? 48 : 34 }).map(() => ({ x: r() * 1080, sp: 700 + r() * 600, ph: r() * 3, rot: r() * 360, w: 0.6 + r() * 0.5 }));
  const walk = Math.min(1, lt / 1.6);
  const figX = lerp(360, 620, walk);
  const hh = handheld(t, 0.5, 540, 1060);
  return (
    <Frame>
      <Cam c={{ z: (v === 2 ? 1.15 : 1.03) + lt * 0.02, ...hh }}>
        <Sky horizon={1100} top="#04050c" mid="#0e1530" bot="#2d2a4a" />
        {/* butiksfacader med lyse vinduer */}
        {Array.from({ length: 5 }).map((_, i) => {
          const x = -140 + i * 280;
          return (
            <g key={i}>
              <rect x={x} y={300} width={270} height={1060} fill={i % 2 ? "#161a2a" : "#12162a"} />
              <rect x={x + 20} y={880} width={230} height={420} fill="#ffe2b0" opacity={0.92} />
              <rect x={x + 20} y={880} width={230} height={420} fill={i % 2 ? "#ffb36a" : "#ffd59a"} opacity={0.4} />
              {/* udstillingsdukker (silhuetter) */}
              <Figure x={x + 90} y={1290} s={0.3} pose={POSES.stand} ghost="#3a2a1e" op={0.7} />
              <Figure x={x + 190} y={1290} s={0.3} pose={POSES.wide} ghost="#3a2a1e" op={0.7} />
              <rect x={x + 20} y={820} width={230} height={50} fill="#0b0d16" />
              <rect x={x + 60} y={836} width={150} height={18} rx={9} fill={i === 2 ? C.gold : "#e9e1cf"} opacity={0.85} />
              {Array.from({ length: 6 }).map((_, j) => (
                <rect key={j} x={x + 30 + (j % 3) * 76} y={360 + Math.floor(j / 3) * 200} width={50} height={110} fill={r() < 0.5 ? C.sodium : "#10142a"} opacity={0.8} />
              ))}
            </g>
          );
        })}
        <Halo x={540} y={1100} r={900} color="#ffcf86" op={0.25} />
        {/* gade */}
        <rect x={-200} y={1360} width={1480} height={900} fill="#0c0e17" />
        <rect x={-200} y={1360} width={1480} height={900} fill="#ffcf86" opacity={0.05} />
        {/* genskin af vinduerne */}
        {Array.from({ length: 5 }).map((_, i) => (
          <rect key={i} x={-120 + i * 280} y={1370} width={230} height={260} fill="#ffd59a" opacity={0.12} filter="url(#glow8)" />
        ))}
        {/* spøgelses-shoppere */}
        {[0, 1, 2, 3].map((i) => (
          <Figure key={i} x={((lt * (120 + i * 30) + i * 280) % 1300) - 100} y={1700 + i * 20} s={0.5} pose={walkPose(lt * 1.6 + i * 0.3)} ghost={C.ghost} op={0.14} blur flip={i % 2 === 1} />
        ))}
        {/* Mas går – spøgelsesspor bag ham, skarp til sidst */}
        {[3, 2, 1].map((k) => (
          <Figure key={k} x={figX - k * 70} y={1760} s={0.62} pose={walkPose(lt * 1.6 - k * 0.15)} ghost={C.ghost} op={0.12} />
        ))}
        <Figure x={figX} y={1760} s={0.62} pose={walkPose(lt * 1.6)} rim={C.amber} rim2="#ffe2b0" chain={0.5} />
        {bags > 0 && (
          <g opacity={bags}>
            <Bag x={figX + 70} y={1500} s={0.75} c="#f2ece0" rot={-6} />
            <Bag x={figX - 60} y={1510} s={0.7} c="#1a1a1a" rot={5} />
            <Bag x={figX + 120} y={1530} s={0.6} c="#c8202a" rot={-10} />
            <Glint x={figX + 90} y={1430} s={40 * pulse(t, shop, 3) + 6} color={C.gold} />
          </g>
        )}
        {/* pengeregn: sedler med korte spor */}
        {rain > 0 &&
          notes.map((n, i) => {
            const k = (t - penge + n.ph * 0.1) * n.sp;
            const y = -100 + ((k + n.ph * 400) % 2000);
            const x = n.x + Math.sin(t * 2 + i) * 30;
            return (
              <g key={i} opacity={rain}>
                <Trail fn={(u) => [x, y - 120 + u * 120]} u0={0} u1={1} w={10 * n.w} color="#d6f0c0" glow={0.5} op={0.5} />
                <rect x={x - 30 * n.w} y={y - 15 * n.w} width={60 * n.w} height={30 * n.w} fill="#c9d6b4" transform={`rotate(${n.rot + t * 200} ${x} ${y})`} stroke="#7f8f6a" strokeWidth={2} />
              </g>
            );
          })}
      </Cam>
    </Frame>
  );
};

/* ───────────── H5 · SMÅTING: han står helt stille og skarp – menneskemængden er kun striber ───────────── */
export const H5Smaating: React.FC<SP> = ({ t, lt, v }) => {
  const L = HL(v, 4);
  const stress = at("stress", L);
  const smaa = at("småting", L);
  const calm = on(t, smaa, 0.4);
  const r = rng(141);
  const crowd = Array.from({ length: 22 }).map(() => ({ y: 1480 + r() * 380, x0: r() * 1400 - 200, sp: (r() < 0.5 ? -1 : 1) * (200 + r() * 260), s: 0.42 + r() * 0.3, c: r() < 0.3 ? "#ffd7a8" : C.ghost }));
  const smalls = Array.from({ length: 16 }).map(() => ({ a: r() * Math.PI * 2, d: 260 + r() * 160, s: 6 + r() * 10 }));
  const hh = handheld(t, 0.3, 540, 1080);
  return (
    <Frame>
      <Cam c={{ z: 1.04 + lt * 0.04, ...hh }}>
        <Sky horizon={1300} top="#04060d" mid="#0d1730" bot="#2b3862" />
        <StarTrails px={540} py={620} t={lt * 3 + 5} n={90} rMax={1100} />
        <Moon x={540} y={620} r={32} />
        {/* plads med facader */}
        {Array.from({ length: 10 }).map((_, i) => {
          const rr = rng(i + 900);
          const x = -150 + i * 140;
          const h = 300 + rr() * 300;
          return (
            <g key={i}>
              <rect x={x} y={1300 - h} width={132} height={h} fill={mix("#0e1528", "#222d4c", rr())} />
              {Array.from({ length: 9 }).map((_, j) => (rr() < 0.4 ? <rect key={j} x={x + 14 + (j % 3) * 40} y={1300 - h + 24 + Math.floor(j / 3) * 70} width={24} height={36} fill={C.sodium} opacity={0.8} /> : null))}
            </g>
          );
        })}
        <rect x={-200} y={1300} width={1480} height={900} fill="#0b0e17" />
        {/* brosten i perspektiv */}
        {Array.from({ length: 12 }).map((_, i) => (
          <line key={i} x1={-200} y1={1320 + i * i * 6} x2={1280} y2={1320 + i * i * 6} stroke="#121726" strokeWidth={3} />
        ))}
        <Halo x={540} y={1300} r={700} color={C.sodium} op={0.25} />
        {/* menneskemængden: bevægelses-striber */}
        {crowd.map((c, i) => {
          const x = c.x0 + c.sp * lt;
          return (
            <g key={i}>
              {[0, 1, 2, 3, 4, 5].map((k) => (
                <Figure key={k} x={x - Math.sign(c.sp) * k * 40} y={c.y} s={c.s} pose={walkPose(lt * 2 + k * 0.1 + i)} ghost={c.c} op={0.07} blur flip={c.sp < 0} />
              ))}
            </g>
          );
        })}
        {/* små ting (lysprikker) der svæver omkring – forsvinder på SMÅTING */}
        {smalls.map((s, i) => {
          const a = s.a + lt * 0.8;
          const x = 540 + Math.cos(a) * s.d;
          const y = 1250 + Math.sin(a) * s.d * 0.6;
          const shrink = 1 - calm;
          const stressy = on(t, stress, 0.2) * (1 - calm);
          return <circle key={i} cx={x + Math.sin(t * 20 + i) * 6 * stressy} cy={y} r={s.s * shrink} fill={i % 2 ? C.red : C.cyan} opacity={0.75 * shrink} />;
        })}
        <Figure x={540} y={1760} s={0.72} pose={POSES.pockets} rim={mix(C.amber, C.gold, calm)} rim2="#bcd6ff" chain={0.5 + calm * 0.5} />
        {calm > 0 && <Halo x={540} y={1300} r={520} color={C.gold} op={calm * 0.35} />}
        <Haze t={t} y={1500} op={0.1} />
        {void v}
      </Cam>
    </Frame>
  );
};

/* ───────────── H6 · MÅNE → DAG: månen i en multipel-eksponeringsrække hen over byen; sidste skive bliver solen ───────────── */
export const H6Maane: React.FC<SP> = ({ t, lt }) => {
  const dag = at("dagen", 17);
  const echo = at("dagen)", 17);
  const n = 11;
  const k = easeInOut(inv(at("jeg", 17) - 0.2, dag + 0.1, t));
  const dawn = on(t, dag, 0.6);
  const hh = handheld(t, 0.4, 540, 1000);
  const pos = (i: number): P2 => {
    const u = i / (n - 1);
    return [lerp(80, 1000, u), 1350 - Math.sin(u * Math.PI * 0.9 + 0.15) * 620];
  };
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.02, ...hh }}>
        <defs>
          <linearGradient id="gDawn" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={mix("#03050c", "#14213f", dawn)} />
            <stop offset="0.6" stopColor={mix("#0c1530", "#3f4a78", dawn)} />
            <stop offset="1" stopColor={mix("#25305a", "#e0905a", dawn)} />
          </linearGradient>
        </defs>
        <rect x={-200} y={-200} width={1480} height={2320} fill="url(#gDawn)" />
        <StarTrails px={540} py={300} t={lt * 3 + 6} n={80} rMax={1200} op={1 - dawn * 0.7} />
        {Array.from({ length: n }).map((_, i) => {
          const show = on(k * (n - 1), i, 0.4);
          if (show <= 0) return null;
          const [x, y] = pos(i);
          const last = i === n - 1;
          if (last && dawn > 0) return <Halo key={i} x={x} y={y} r={300 + dawn * 300} color="#ffd9a0" op={0.95} core />;
          const phase = i / (n - 1);
          return (
            <g key={i} opacity={show}>
              <Moon x={x} y={y} r={30} op={0.9} />
              <circle cx={x + 30 * (1 - phase * 2)} cy={y} r={28} fill="#0a1226" opacity={i < n / 2 ? 0.6 - phase : 0} />
            </g>
          );
        })}
        {/* skyline */}
        <path d="M-200,1500 L-200,1380 L-60,1380 L-60,1300 L80,1300 L80,1410 L200,1410 L200,1240 L300,1240 L300,1360 L460,1360 L460,1280 L540,1200 L620,1280 L620,1360 L760,1360 L760,1230 L880,1230 L880,1330 L1000,1330 L1000,1260 L1280,1260 L1280,2200 L-200,2200Z" fill="#05070d" />
        {Array.from({ length: 30 }).map((_, i) => {
          const rr = rng(i + 1100);
          return rr() < 0.6 ? <rect key={i} x={-150 + i * 46} y={1300 + rr() * 150} width={14} height={18} fill={C.sodium} opacity={0.8 * (1 - dawn * 0.5)} /> : null;
        })}
        <rect x={-200} y={1560} width={1480} height={700} fill="#04050a" />
        {/* lysstriber på broen nederst */}
        <Trail fn={(u) => [lerp(-200, 1300, u), 1600]} u0={0} u1={1} w={9} color={C.red} glow={1} />
        <Trail fn={(u) => [lerp(1300, -200, u), 1630]} u0={0} u1={1} w={9} color="#eaf4ff" glow={1} />
        {t > echo && <Glint x={pos(n - 1)[0]} y={pos(n - 1)[1]} s={60 * pulse(t, echo, 2) + 10} color="#fff1c8" />}
      </Cam>
    </Frame>
  );
};

/* ───────────── H5b · TAGET (hook 2 · småting): han sidder på tagkanten, byen er bittesmå lys ───────────── */
export const H5Tag: React.FC<SP> = ({ t, lt }) => {
  const smaa = at("småting", 22);
  const calm = on(t, smaa, 0.5);
  const r = rng(151);
  const lights = Array.from({ length: 260 }).map(() => ({ x: r() * 1300 - 110, y: 1180 + Math.pow(r(), 1.6) * 700, c: r() < 0.7 ? C.sodium : r() < 0.85 ? "#bcd6ff" : C.red, s: 1.5 + r() * 3 }));
  const hh = handheld(t, 0.3, 540, 1000);
  return (
    <Frame>
      <Cam c={{ z: 1.03 + lt * 0.03, ...hh }}>
        <Sky horizon={1180} top="#03050c" mid="#0b1430" bot="#2c3a66" />
        <StarTrails px={760} py={480} t={lt * 3 + 8} n={140} rMax={1300} />
        <Moon x={760} y={480} r={36} />
        {/* byen langt nede: tusind småting */}
        <rect x={-200} y={1180} width={1480} height={1000} fill="#070a14" />
        {lights.map((l, i) => (
          <circle key={i} cx={l.x} cy={l.y} r={l.s * (1 - calm * 0.4)} fill={l.c} opacity={0.85 - calm * 0.3 + 0.1 * Math.sin(t * 5 + i)} />
        ))}
        {/* vejstriber i byen */}
        <Trail fn={(u) => [lerp(-200, 1300, u), 1420 + u * 120]} u0={0} u1={1} w={5} color={C.red} glow={0.8} />
        <Trail fn={(u) => [lerp(1300, -100, u), 1560 - u * 60]} u0={0} u1={1} w={5} color="#eaf4ff" glow={0.8} />
        <Haze t={t} y={1250} op={0.15} />
        {/* Mas sidder på kanten (set bagfra) – benene hænger ud over kanten */}
        <Figure x={430} y={1700 + 470 * 0.7} s={0.7} pose={{ ...POSES.stand, armL: [30, -16], armR: [26, -12], lean: -3 }} rim={C.amber} rim2="#bcd6ff" />
        {/* tagkant i forgrunden (dækker benene) */}
        <path d="M-200,1690 L1280,1650 L1280,2200 L-200,2200Z" fill="#05060a" />
        <path d="M-200,1690 L1280,1650" stroke={C.amber} strokeWidth={4} opacity={0.45} />
        <path d="M-200,1700 L1280,1660" stroke="#1a2032" strokeWidth={14} />
        {calm > 0 && <Halo x={430} y={1400} r={420} color={C.gold} op={calm * 0.3} />}
      </Cam>
    </Frame>
  );
};

/* ───────────── H6b · SLUT: han går væk ad gaden ind i striberne; lukkeren lukker for sidste gang ───────────── */
export const H6Vaek: React.FC<SP> = ({ t, lt }) => {
  const dag = at("dagen", 23);
  const VP: P2 = [540, 1060];
  const walk = lt;
  const d = Math.min(1, walk / 2.2);
  const s = lerp(0.7, 0.18, Math.pow(d, 0.7));
  const y = lerp(1780, 1150, Math.pow(d, 0.7));
  const hh = handheld(t, 0.3, 540, 1000);
  return (
    <Frame>
      <Cam c={{ z: 1.02 + lt * 0.03, ...hh }}>
        <Sky horizon={1060} />
        <StarTrails px={540} py={690} t={lt * 3 + 10} rMax={1200} />
        <Moon x={540} y={690} r={38} />
        {/* gade (simpel version af åbningsbilledet) */}
        {[-1, 1].map((sd) =>
          Array.from({ length: 10 }).map((_, i) => {
            const k0 = Math.pow(0.8, i);
            const k1 = Math.pow(0.8, i + 1);
            const x0 = VP[0] + sd * 760 * k0;
            const x1 = VP[0] + sd * 760 * k1;
            const top0 = VP[1] - 1400 * k0;
            const top1 = VP[1] - 1400 * k1;
            const rr = rng(i * 7 + (sd + 3));
            return (
              <g key={`${sd}-${i}`}>
                <path d={`M${x0},${VP[1] + 900 * k0} L${x0},${top0} L${x1},${top1} L${x1},${VP[1] + 900 * k1}Z`} fill={mix("#141a2a", "#26314f", i / 10)} />
                {Array.from({ length: 6 }).map((_, j) =>
                  rr() < 0.45 ? (
                    <path
                      key={j}
                      d={`M${lerp(x0, x1, 0.2)},${lerp(top0, top1, 0.2) + (j + 1) * 150 * lerp(k0, k1, 0.2)} l${(x1 - x0) * 0.35},${(top1 - top0) * 0.35 * 0.2} l0,${70 * k0} l${-(x1 - x0) * 0.35},${-(top1 - top0) * 0.35 * 0.2}Z`}
                      fill={C.sodium}
                      opacity={0.85}
                    />
                  ) : null,
                )}
              </g>
            );
          }),
        )}
        <path d={`M-200,2200 L${VP[0] - 4},${VP[1]} L${VP[0] + 4},${VP[1]} L1280,2200Z`} fill="#0a0d16" />
        {/* striber på begge sider */}
        {[-1, 1].map((sd) =>
          [0.35, 0.6].map((o) => (
            <Trail key={`${sd}${o}`} fn={(u) => [lerp(VP[0] + sd * 1400 * o, VP[0] + sd * 6, Math.pow(u, 0.5)), lerp(2300, VP[1] + 4, Math.pow(u, 0.5))]} u0={0} u1={1} w={(u) => lerp(14, 1.5, u)} color={sd < 0 ? "#eaf4ff" : C.red} glow={1} />
          )),
        )}
        {/* han går væk (spøgelser bag ham) */}
        {[3, 2, 1].map((k) => {
          const dk = Math.max(0, Math.min(1, (walk - k * 0.18) / 2.2));
          return <Figure key={k} x={540} y={lerp(1780, 1150, Math.pow(dk, 0.7))} s={lerp(0.7, 0.18, Math.pow(dk, 0.7))} pose={walkPose(walk * 1.5 - k * 0.2)} ghost={C.ghost} op={0.14} />;
        })}
        <Figure x={540} y={y} s={s} pose={walkPose(walk * 1.5)} rim={C.red} rim2="#eaf4ff" />
        {t > dag && <Halo x={540} y={y - s * 500} r={300} color={C.amber} op={0.3 * pulse(t, dag, 1.5)} />}
      </Cam>
    </Frame>
  );
};

export { Bokeh, Haze };
