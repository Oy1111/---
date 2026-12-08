import React from "react";
import { random } from "remotion";
import { GROUND } from "./Building";
import { Block, BlockSpec, blockTop } from "./Estate";
import { StreetLamp } from "./Props";
import {
  Mailboxes, Tally, Poster, SignPost, PuddleScene, PoliceCar, policeX, Deal, Kiosk, Shelter, Flashes, GodRays, GlobeLamp, GLOBES,
  Waiting, BenchScene, Living, Chess, Signal, SpotHero, T, ap,
} from "./Sets";
import { Court, RoofNeon, hookTimes } from "./Court";
import { beatPulse, clamp } from "../lib";

export const BLOCKS: BlockSpec[] = [
  { id: "A", x: -700, w: 2200, floors: 7, lit: 0.42, tone: "#8e8a80", stair: [200], sign: "12" },
  { id: "B", x: 2200, w: 1700, floors: 6, lit: 0.45, tone: "#9a8e7a", stair: [300] },
  { id: "C", x: 7700, w: 1700, floors: 6, lit: 0.4, tone: "#8a8e92", stair: [1200] },
  { id: "D", x: 10250, w: 3200, floors: 8, lit: 0.3, tone: "#7e8288", stair: [500, 2700] },
];
const LAMPS = [-260, 2050, 3020, 7600, 9350, 10050, 13300];

const Sky: React.FC<{ t: number }> = ({ t }) => (
  <g>
    <rect x={-3000} y={-4000} width={19500} height={7000} fill="url(#gNightSky)" />
    {Array.from({ length: 260 }).map((_, i) => (
      <circle key={i} cx={-3000 + random(`sx${i}`) * 19500} cy={-4000 + random(`sy${i}`) * 4200} r={1.6 + random(`sr${i}`) * 3} fill="#e6ecff" opacity={0.2 + 0.5 * Math.abs(Math.sin(t * (0.5 + random(`st${i}`)) + i))} />
    ))}
    <GodRays t={t} />
    {/* fjerne blokke i dis */}
    {Array.from({ length: 46 }).map((_, i) => {
      const x = -3000 + i * 430 + random(`fx${i}`) * 120;
      const h = 900 + random(`fh${i}`) * 1500;
      const w = 300 + random(`fw${i}`) * 200;
      return (
        <g key={i}>
          <rect x={x} y={GROUND - 120 - h} width={w} height={h + 120} fill="#121831" />
          {Array.from({ length: 24 }).map((__, j) => (random(`fl${i}-${j}`) < 0.3 ? <rect key={j} x={x + 24 + (j % 4) * (w / 4.4)} y={GROUND - h - 60 + Math.floor(j / 4) * 150} width={26} height={34} fill="#ffcf86" opacity={0.45} /> : null))}
        </g>
      );
    })}
    <rect x={-3000} y={300} width={19500} height={2300} fill="url(#gHaze)" opacity={0.6} />
  </g>
);

const Street: React.FC = () => (
  <g>
    <rect x={-3000} y={GROUND} width={19500} height={170} fill="url(#pSlab)" />
    <rect x={-3000} y={GROUND} width={19500} height={170} fill="#0a0812" opacity={0.45} />
    <rect x={-3000} y={GROUND + 160} width={19500} height={22} fill="#6a6670" />
    <rect x={-3000} y={GROUND + 182} width={19500} height={12} fill="#000" opacity={0.6} />
    <rect x={-3000} y={GROUND + 194} width={19500} height={420} fill="url(#pAsphalt)" />
    <rect x={-3000} y={GROUND + 194} width={19500} height={420} fill="#0a0c18" opacity={0.35} />
    {Array.from({ length: 80 }).map((_, i) => <rect key={i} x={-3000 + i * 240} y={GROUND + 400} width={120} height={10} fill="#d8d4c8" opacity={0.5} />)}
    <g filter="url(#fBlur14)" opacity={0.5}>
      {[-260, 600, 2050, 3020, 3400, 4260, 4900, 5460, 7600, 8300, 9350, 10050].map((x, i) => (
        <rect key={i} x={x - 50} y={GROUND + 200} width={100 + (i % 3) * 40} height={360} fill="#ffb867" opacity={0.32} />
      ))}
    </g>
    <rect x={-3000} y={GROUND + 614} width={19500} height={900} fill="#06050a" />
    <rect x={-3000} y={GROUND + 614} width={19500} height={14} fill="#2a2830" />
  </g>
);

/** Opgangsdør i blok A + husnummer */
const Door: React.FC<{ x: number }> = ({ x }) => (
  <g>
    <rect x={x - 20} y={GROUND - 420} width={240} height={30} fill="#2a2c34" />
    <rect x={x} y={GROUND - 390} width={200} height={390} fill="url(#gWinLitCool)" opacity={0.85} />
    <rect x={x} y={GROUND - 390} width={200} height={390} fill="none" stroke="#1a1c22" strokeWidth={12} />
    <rect x={x + 96} y={GROUND - 390} width={8} height={390} fill="#1a1c22" />
    <circle cx={x + 100} cy={GROUND - 300} r={300} fill="url(#rCool)" opacity={0.55} />
    <rect x={x + 60} y={GROUND - 470} width={80} height={44} rx={4} fill="#1a3a8a" />
    <text x={x + 100} y={GROUND - 436} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#f4f1ea">12</text>
  </g>
);

/** Parkens buske/hække mellem blokkene */
const Park: React.FC = () => (
  <g>
    <rect x={3900} y={GROUND - 20} width={3800} height={40} fill="#0e1a14" />
    {Array.from({ length: 22 }).map((_, i) => {
      const x = 4650 + i * 140 + random(`bu${i}`) * 50;
      return <ellipse key={i} cx={x} cy={GROUND - 30} rx={110 + random(`bw${i}`) * 50} ry={70 + random(`bh${i}`) * 40} fill="#0c1612" />;
    })}
    {Array.from({ length: 22 }).map((_, i) => {
      const x = 4650 + i * 140 + random(`bu${i}`) * 50;
      return <ellipse key={`h${i}`} cx={x - 20} cy={GROUND - 70} rx={60} ry={20} fill="#2a4a3a" opacity={0.35} />;
    })}
  </g>
);

export const World: React.FC<{ t: number; view: [number, number, number, number] }> = ({ t, view }) => {
  const [vx0, , vx1] = view;
  const near = (a: number, b: number) => b > vx0 - 200 && a < vx1 + 200;
  const H = hookTimes();
  const casc = H.omkring - 0.3;
  const blue = t > T(5, "og", 12.2) - 0.4 && t < T(5, "knaldet", 13.7) + 1.4;
  const blink = Math.sin(t * 28) > 0 ? 1 : 0.35;
  const pX = policeX(t);
  return (
    <g>
      <Sky t={t} />
      {BLOCKS.map((b) => (near(b.x, b.x + b.w) ? <Block key={b.id} b={b.id === "D" ? { ...b, cascade: casc } : b} t={t} /> : null))}
      {near(10200, 13500) && <RoofNeon t={t} x={11850} y={blockTop(BLOCKS[3]) - 50} />}
      {near(-200, 1600) && (
        <g>
          <Door x={60} />
          <Mailboxes t={t} />
          <Tally t={t} />
          <Poster t={t} />
        </g>
      )}
      {near(3100, 3800) && <Kiosk t={t} />}
      {near(7900, 8700) && <Living t={t} />}
      {near(3900, 7700) && <Park />}
      {LAMPS.map((x) => (near(x - 300, x + 300) ? <StreetLamp key={x} x={x} y={GROUND + 150} /> : null))}
      {near(1300, 1800) && <SignPost t={t} x={1300} />}
      {near(3900, 4700) && <Shelter t={t} />}
      {GLOBES.map((x, i) => (near(x - 300, x + 300) ? <GlobeLamp key={x} t={t} x={x} i={i} /> : null))}
      <Street />
      {/* blåt lys der fejer over facaderne når politibilen kører forbi */}
      {blue && near(pX - 1600, pX + 1600) && <ellipse cx={pX} cy={GROUND - 600} rx={1500} ry={1100} fill="url(#rBlue)" opacity={0.55 * blink} style={{ mixBlendMode: "screen" }} />}
      {near(1400, 2400) && <PuddleScene t={t} />}
      {near(2100, 3200) && <Deal t={t} />}
      {near(5800, 6900) && <Waiting t={t} />}
      {near(6600, 7900) && <BenchScene t={t} />}
      {near(8600, 9300) && <Chess t={t} />}
      {near(9100, 10100) && <Signal t={t} />}
      {near(10000, 10800) && <SpotHero t={t} />}
      {near(10200, 13600) && <Court t={t} />}
      {blue && near(pX - 400, pX + 400) && <PoliceCar t={t} />}
      {near(3700, 5200) && <Flashes t={t} />}
      {/* dis i forgrunden */}
      <rect x={-3000} y={GROUND - 300} width={19500} height={500} fill="url(#gHaze)" opacity={0.25 + beatPulse(t) * 0.05} />
      {/* kaskade-glimt i outroen */}
      {t > casc && near(10200, 13600) && <rect x={10000} y={-1500} width={3600} height={4200} fill="url(#rWarm)" opacity={0.15 * clamp((t - casc) / 0.6)} />}
      {ap(t, 0, 0) < 0 && null}
    </g>
  );
};
