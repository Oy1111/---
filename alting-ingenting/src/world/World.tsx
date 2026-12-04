import React from "react";
import { clamp, easeOut, smooth } from "../lib";
import { T, L0 } from "../data/timing";
import { Room, Chandelier, FLOOR, DOOR, BED, SEAM, WIN } from "./Room";
import { Man, Woman, ManPose, WomanPose } from "./People";
import { Champagne, Cigar, Crown, FlyingSheet, GoldRain, Hanger, LightArrow, Pancakes, PolaroidWall, Suitcase, Tickets, Toucan, Polaroid } from "./Props";
import { ViewMode } from "./View";

/** stykkevis lineær bane: [tid, værdi] */
const track = (t: number, keys: [number, number][]) => {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [a, va] = keys[i], [b, vb] = keys[i + 1];
    if (t <= b) return va + (vb - va) * smooth((t - a) / Math.max(0.001, b - a));
  }
  return keys[keys.length - 1][1];
};
const moving = (t: number, keys: [number, number][]) => {
  for (let i = 0; i < keys.length - 1; i++) {
    const [a, va] = keys[i], [b, vb] = keys[i + 1];
    if (t > a && t < b && Math.abs(vb - va) > 20) return 1;
  }
  return 0;
};
const decay = (t: number, at: number, d = 0.4) => (t >= at && t < at + d ? 1 - (t - at) / d : 0);

export const World: React.FC<{ t: number }> = ({ t }) => {
  // ---------- nøgletider ----------
  const hey = [0, 1, 2, 3].map((n) => T(0, "hey", n));
  const vents = [0, 1, 2].map((n) => T(1, "vent", n));
  const tMer = T(1, "mer");
  const tChamp = T(2, "champagne"), tRio = T(2, "rio");
  const tChi = T(3, "chicago"), tSirup = T(3, "sirup");
  const tLag = T(4, "lagner");
  const tTuk = T(5, "tukaner");
  const tBlitz = T(6, "blitzen"), tBl = T(6, "blænder");
  const tHand = T(7, "hånd"), tDenne = T(7, "denne");
  const tNogen = T(9, "nogen"), tSteder = T(9, "steder");
  const tBlive = T(11, "blive"), tHer = T(11, "her");
  const tHalv1 = T(12, "halvdelen"), tKong1 = T(12, "kongerige");
  const tAlt1 = T(13, "alting"), tIng1 = T(13, "ingenting");
  const tKong2 = T(14, "kongerige");
  const tAlt2 = T(15, "alting"), tIng2 = T(15, "ingenting");
  const lala2 = tHer + 1.0;

  // ---------- udsigt / lys ----------
  const view: ViewMode = t < tRio ? "night" : t < tChi ? "rio" : t < tBlitz ? "chicago" : "night";
  const morning = clamp((t - tChi) / 0.4) * (1 - clamp((t - tBlitz) / 0.3));
  const doorOpen = 1 - smooth((t - (tBlive - 0.05)) / 0.35);

  // ---------- HENDE ----------
  const wX = track(t, [
    [0, 500], [3.0, 500], [3.2, 700], [tBlitz - 1.2, 700], [tBlitz - 0.25, 1150], [L0(7) - 0.1, 1150], [tHand - 0.25, 1350],
    [tDenne - 0.1, 1350], [L0(8) + 0.2, 860], [L0(10) - 6, 860], [L0(10) - 4.5, 930], [L0(10) - 1.2, 930], [L0(10) - 0.6, 860],
    [lala2, 860], [L0(12) - 0.6, 2450],
  ]);
  const wKeys: [number, number][] = [[tBlitz - 1.2, 700], [tBlitz - 0.25, 1150], [L0(7) - 0.1, 1150], [tHand - 0.25, 1350], [tDenne - 0.1, 1350], [L0(8) + 0.2, 860], [lala2, 860], [L0(12) - 0.6, 2450]];
  const wWalk = moving(t, wKeys);
  let wPose: WomanPose = "stand";
  let wFlip = false;
  let wTurn = 0.3;
  if (t < hey[0] - 0.5) wPose = "stand";
  else if (t < T(0, "her")) wPose = "camera";
  else if (t < 3.0) wPose = "wave";
  else if (t > tBlitz - 0.3 && t < L0(7) - 0.2) wPose = "camera";
  else if (t >= tHand - 0.3 && t < L0(8) + 0.2) { wPose = "lead"; wFlip = true; }
  else if (t >= L0(10) - 6 && t < L0(10) - 0.6) wPose = "dance";
  else if (t >= lala2 && t < L0(12) - 0.6) wPose = "dance";
  if (t > L0(8) && t < L0(12)) wTurn = 0.55;
  if (t >= L0(12) - 0.6) wTurn = -0.45;
  const wFlash = Math.max(...hey.map((h) => decay(t, h, 0.3)), decay(t, tBlitz, 0.4) * 0.6, decay(t, tBl, 0.5) * 0.6);
  const bob = wWalk ? -Math.abs(Math.sin(t * 7)) * 10 : 0;

  // ---------- HAM ----------
  const mX = track(t, [[0, 1750], [tHand, 1750], [tHand + 0.3, 1800], [tDenne - 0.1, 1800], [L0(8) + 0.2, 1240], [L0(10) - 6, 1240], [L0(10) - 4.5, 1140], [L0(10) - 1.2, 1140], [L0(10) - 0.6, 1240], [lala2, 1240], [L0(12) - 0.6, 2050]]);
  const mKeys: [number, number][] = [[tDenne - 0.1, 1800], [L0(8) + 0.2, 1240], [lala2, 1240], [L0(12) - 0.6, 2050]];
  const mWalk = moving(t, mKeys);
  let mPose: ManPose = "sit";
  let mK = 1;
  let mFlip = false;
  let reach: [number, number] | undefined;
  if (t >= vents[0] - 0.1 && t < tMer) {
    mPose = "stop";
    mK = 0.4 + 0.6 * Math.max(...vents.map((v) => easeOut((t - v + 0.05) / 0.15) * (t < v + 0.6 ? 1 : 0.6)));
  } else if (t >= tMer && t < tMer + 2.0) {
    mPose = "fall";
    mK = easeOut((t - tMer) / 0.35) * (1 - smooth((t - tMer - 1.4) / 0.5));
  }
  if (t >= tHand - 0.2) {
    mPose = "stand";
    mFlip = true;
    if (t < L0(8) + 0.2) reach = [215, -680];
    else if (t < L0(12) - 0.6) mPose = (t > L0(10) - 6 && t < L0(10) - 0.6) || t > lala2 ? "dance" : "talk";
    else { mPose = "offer"; mK = easeOut((t - tHalv1 + 0.3) / 0.5); mFlip = false; }
    if (t >= L0(12) - 0.6) mFlip = false;
  }
  const mSquint = Math.max(decay(t, tBl, 1.4), decay(t, tBlitz, 0.6) * 0.5);
  const mTurn = t > L0(8) && t < L0(12) - 0.6 ? 0.5 : t >= L0(12) - 0.6 ? 0.4 : 0;
  const mBob = mWalk ? -Math.abs(Math.sin(t * 7 + 1)) * 10 : 0;

  // ---------- kuffert ----------
  const suitX = track(t, [[0, 900], [L0(8), 900], [L0(8) + 0.1, 1080], [tNogen - 0.2, 1080], [tSteder + 0.05, 960]]);

  // ---------- split / kongerige ----------
  const seamGlow = clamp((t - (lala2 + 1.5)) / 2.5);
  const goldL = Math.max(smooth((t - tHalv1) / 0.4) * 0.35, decay(t, tAlt1, 1.6) * 0.35 + (t > tAlt1 ? 0.35 : 0), decay(t, tAlt2, 1.6) * 0.4 + (t > tAlt2 ? 0.4 : 0));
  const darkR =
    t < tHalv1 ? 0 : t < tIng1 ? 0.45 * smooth((t - tHalv1) / 0.4) : t < L0(14) - 0.2 ? 0.88 : t < tIng2 ? 0.5 : 0.9;
  const blackAll = smooth((t - tIng2 - 0.05) / 0.35);
  const crownSplit = t < tKong1 ? 0 : t < L0(14) - 0.2 ? easeOut((t - tKong1) / 0.5) : t < tKong2 ? 1 - easeOut((t - L0(14) + 0.2) / 0.5) : easeOut((t - tKong2) / 0.5);
  const crownIn = easeOut((t - tHalv1 + 0.2) / 0.5);

  const chandGlow = 0.8 + 0.2 * Math.sin(t * 2) + (t > L0(12) ? 0.3 : 0);

  return (
    <g>
      <Room t={t} doorOpen={doorOpen} view={view} morning={morning} lamp={1} />
      <Chandelier x={1750} t={t} glow={chandGlow} />
      <PolaroidWall t={t} times={[...hey.map((h) => h + 0.2), tRio, tChi, tTuk, tBl]} x0={BED.x0 + 40} x1={BED.x1 - 40} y={700} />
      {/* dørskilt */}
      {doorOpen < 0.5 && <Hanger x={DOOR.x0 + (DOOR.x1 - DOOR.x0) * (1 - doorOpen * 0.82) - 40} y={1196} flip={smooth((t - tHer + 0.1) / 0.3)} t={t} />}
      {/* rekvisitter */}
      <Champagne x={3060} y={1500} t={t} popAt={tChamp} />
      <Tickets x={3360} y={1460} t={t} at={tRio} />
      <Pancakes x={3560} y={1500} t={t} at={tSirup} />
      <Cigar x={2440} y={1490} t={t} at={T(4, "duften")} />
      <Suitcase x={suitX} t={t} tagAt={T(0, "turen")} roll={t > tNogen - 0.2 && t < tSteder + 0.05 ? 0.5 : 0} />

      {/* lagen svæver op bag ham */}
      <FlyingSheet x={(BED.x0 + BED.x1) / 2} y={BED.top + 40} t={t} at={tLag} />
      {/* ham på sengekanten / stående */}
      <Man id="m" x={mX} y={FLOOR + mBob} s={0.95} pose={mPose} k={mK} t={t} turn={mTurn} squint={mSquint} smile={t > tHand ? 0.7 : 0.35} look={t > tLag - 0.3 && t < tLag + 1.5 ? -0.3 : 0} reachTo={reach} flip={mFlip} />
      {/* hende */}
      <Woman id="w" x={wX} y={FLOOR + bob} s={0.93} pose={wPose} k={1} t={t} turn={wTurn} smile={0.75} flash={wFlash} flip={wFlip} hairWind={t > lala2 ? 0.3 : 0} />
      {/* polaroid glider ud af kameraet på hvert "hey" */}
      {hey.map((h, i) => {
        const d = t - h;
        if (d < 0 || d > 0.9 || t > 3) return null;
        return <Polaroid key={i} x={wX - 20 + i * 4} y={FLOOR - 760 * 0.98 + 170 + d * 120 + d * d * 500} rot={-10 + i * 7 + d * 40} s={0.32} motif={i} k={clamp(d / 0.8)} />;
      })}

      {/* tukaner flyver fra vinduet hen over rummet */}
      {t > tTuk - 0.6 && t < tTuk + 2.4 && (
        <g>
          <Toucan x={WIN.x0 + 700 - (t - tTuk + 0.6) * 900} y={950 + Math.sin(t * 3) * 40} s={1.6} t={t} />
          <Toucan x={WIN.x0 + 1000 - (t - tTuk + 0.4) * 860} y={760 + Math.sin(t * 3 + 1) * 40} s={1.3} t={t + 0.1} />
          <Toucan x={WIN.x0 + 1200 - (t - tTuk + 0.2) * 950} y={1150 + Math.sin(t * 3 + 2) * 30} s={1.1} t={t + 0.2} />
        </g>
      )}
      <LightArrow x={1250} y={FLOOR + 120} t={t} at={tDenne} />

      {/* ---------- KONGERIGET DELES ---------- */}
      {seamGlow > 0 && (
        <g>
          <rect x={SEAM - 5} y={300} width={10} height={1600} fill="#fff4d0" opacity={seamGlow} />
          <rect x={SEAM - 60} y={300} width={120} height={1600} fill="url(#gGoldSide)" opacity={seamGlow * 0.6} filter="url(#fBlur14)" />
        </g>
      )}
      {goldL > 0 && <rect x={-600} y={-400} width={SEAM + 600} height={3200} fill="#ffb02e" opacity={goldL} style={{ mixBlendMode: "overlay" }} />}
      {goldL > 0 && <rect x={-600} y={-400} width={SEAM + 600} height={3200} fill="url(#gGoldSide)" opacity={goldL * 0.5} style={{ mixBlendMode: "screen" }} />}
      <GoldRain t={t} at={tAlt1} x0={600} x1={SEAM} strength={(t > tAlt1 ? 1 : 0) * (t < tIng2 + 0.3 ? 1 : 0)} />
      {darkR > 0 && <rect x={SEAM} y={-400} width={4000} height={3200} fill="#03040a" opacity={darkR} />}
      {crownIn > 0 && <Crown x={SEAM} y={640} s={0.85 * crownIn} split={crownSplit} t={t} glow={1} />}
      {blackAll > 0 && <rect x={-2000} y={-2000} width={9000} height={7000} fill="#000" opacity={blackAll} />}
    </g>
  );
};
