import React from "react";
import { beatPulse, clamp, easeOut, smooth } from "../lib";
import { T, L0, L1 } from "../data/timing";
import { Building, Bulb, FB, F1, F2, F3, ROOF, STAIR } from "./Building";
import { Roof } from "./Roof";
import { Man, ManPose, ManStyle, Woman, WomanPose } from "./People";
import { Crowd, Speaker, DjBooth, Lasers, Sneakers, Crates, ColaSponge, FirstClass, Money, Clock, Battery, Trophy, Sparkler } from "./Party";

const track = (t: number, keys: [number, number][]) => {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [a, va] = keys[i], [b, vb] = keys[i + 1];
    if (t <= b) return va + (vb - va) * smooth((t - a) / Math.max(0.001, b - a));
  }
  return keys[keys.length - 1][1];
};
const decay = (t: number, at: number, d = 0.4) => (t >= at && t < at + d ? 1 - (t - at) / d : 0);

// Portrætfigurer efter pressefoto: Munken (højre), Balken (midten), Englando (venstre)
export const MUNKEN: ManStyle = { skin: "#c8926a", top: "#d4cec4", topKind: "longsleeve", hat: "none", pants: "#22242c", hair: "short", hairC: "#131012", beardKind: "goatee", browC: "#151112", browW: 6.5, iris: "#2a1a10", faceW: 1.04, build: 1.1, neckTat: true, chain: "tag", lids: 0.32, nose: 1.2, lipC: "#a8705a" };
export const BALKEN: ManStyle = { skin: "#e8b9a0", top: "#141416", topKind: "tee", hat: "none", pants: "#1c1d22", hair: "bald", beardKind: "full", beardC: "#7a4e2e", browC: "#6a4428", browW: 8, iris: "#5a7a8a", faceW: 1.14, build: 1.18, neckTat: true, armTat: true, lids: 0.38, nose: 1.15, lipC: "#c08070" };
export const ENGLANDO: ManStyle = { skin: "#f2d2bc", top: "#ece6d8", topKind: "varsity", hat: "none", pants: "#16171c", hair: "fringe", hairC: "#d6ae68", beardKind: "none", browC: "#a8844e", browW: 5, iris: "#6a92b8", faceW: 0.95, build: 0.98, chain: "coin", lids: 0.22, nose: 0.9, lipC: "#d08c84" };

export const World: React.FC<{ t: number }> = ({ t }) => {
  const bp = beatPulse(t);
  const tBen = T(0, "ben");
  const tBass = T(2, "bassen");
  const tBank = T(5, "banker"), tNok = T(5, "nok");
  const tSko = T(6, "sko"), tCola = T(7, "coke"), tSvamp = T(7, "svampe");
  const tKlasse = T(8, "første"), tPenge = T(9, "penge"), tKasse = T(10, "kasse");
  const tStress = T(11, "stresse");
  const tEnergi = T(12, "følelse");
  const tInde = T(13, "indeni"), tVandt = T(14, "vandt"), tKant = T(15, "kant");
  const tHoved = T(16, "hoved"), tBen2 = T(17, "ben"), tVarm = T(17, "varmen");
  const tSol = T(18, "solen"), tForsv = T(18, "forsvinder");
  const tMinder = T(19, "minder"), tDag = T(20, "dag"), tKiste = T(21, "kiste");
  const tNemt = T(22, "nemt"), tKendt = T(23, "kendt");
  const tFlamme = T(24, "flamme"), tGlemt = T(25, "glemt"), tKendt2 = T(25, "kendt");

  // ---------- rystelser og lys ----------
  const shake = Math.max(decay(t, tBank, 0.5), decay(t, tNok, 0.6), t > L0(5) && t < tNok + 0.4 ? bp * 0.5 : 0, t > tSko && t < L0(7) ? bp * 0.4 : 0);
  const pump = t > tBass - 0.3 && t < L0(4) ? bp : bp * 0.4;
  const roofDoor = smooth((t - (L0(16) - 1.4)) / 0.5);
  const sun = smooth((t - (tSol - 0.4)) / 1.6) * 0.85 + smooth((t - tSol - 1.5) / 4) * 0.15;
  const warm = smooth((t - tVarm + 0.3) / 1.2);
  const roofSun = Math.max(sun, warm * 0.35);
  const clouds = 1 - smooth((t - tForsv + 0.2) / 1.0);
  const photos = clamp((t - tMinder + 0.3) / 1.4);
  const chest = easeOut((t - tKiste + 0.05) / 0.3);
  const signOn = Math.max(smooth((t - tKendt + 0.2) / 0.4), t > tKendt ? 1 : 0);
  const glemt = clamp((t - tKendt2 - 0.2) / (tGlemt - tKendt2 + 0.2));
  const calendar = t > tDag - 0.2 && t < L1(20) + 0.6 ? (t - tDag + 0.2) / (L1(20) - tDag + 0.8) : t >= L1(20) + 0.6 ? 1 : 0;
  const rain = smooth((t - L0(22) + 0.2) / 0.4) * (1 - smooth((t - tNemt - 0.4) / 0.5));

  // ---------- MUNKEN ----------
  // kælder (DJ) -> køkken -> stue -> løber op ad trapperne -> taget
  const mX = track(t, [[0, 1020], [L1(5), 1020], [L0(6) - 0.2, 750], [L0(12) - 0.2, 750], [L0(12), 730], [L1(15) + 0.4, 730], [L1(15) + 1.2, 260], [L0(16) - 1.8, 260], [L0(16) - 0.9, 480]]);
  const mY = track(t, [[0, FB], [L1(5), FB], [L0(6) - 0.2, F1], [L0(12) - 0.2, F1], [L0(12), F2], [L1(15) + 0.4, F2], [L1(15) + 1.2, F2], [L0(16) - 1.8, F3 - 200], [L0(16) - 1.5, F3], [L0(16) - 0.9, ROOF]]);
  let mPose: ManPose = "dj";
  let mK = 1;
  if (t > L1(5)) mPose = "dance";
  if (t > L0(16) - 2.6) mPose = "stand";
  if (t > L0(16) - 0.9 && t < tBen2) { mPose = "down"; mK = 1 - easeOut((t - tHoved + 0.1) / 0.4); }
  if (t >= tBen2 - 0.1) mPose = "stand";
  if (t >= tVarm) mPose = "dance";
  if (t >= L0(24) - 0.2) mPose = "hype";
  const mHeart = smooth((t - tInde + 0.4) / 0.4) * (1 - smooth((t - L0(14)) / 0.4));
  const mJumpY = t > tBen - 0.1 && t < tBen + 0.8 ? -Math.sin(clamp((t - tBen + 0.1) / 0.9) * Math.PI) * 60 : 0;

  // ---------- BALKEN ----------
  const bX = track(t, [[0, 1290], [L1(5), 1290], [L0(6) - 0.2, 1270], [L0(12) - 0.2, 1270], [L0(12), 1270], [L0(15) - 0.3, 1270], [L0(15), 1450], [tKant + 0.9, 1270], [L1(15) + 1.2, 1270], [L0(16) + 0.5, 1120]]);
  const bY = track(t, [[0, FB], [L1(5), FB], [L0(6) - 0.2, F1], [L0(12) - 0.2, F1], [L0(12), F2], [L0(15) - 0.3, F2], [L0(15), F2 - 250], [tKant - 0.1, F2 - 260], [tKant + 0.9, F2], [L1(15) + 1.2, F2], [L0(16) + 0.5, ROOF]]);
  let bPose: ManPose = "dj";
  if (t > L1(5)) bPose = "dance";
  if (t > tKasse - 0.6 && t < L0(11)) bPose = "toast";
  if (t > tVandt - 0.3 && t < L0(15)) bPose = "hype";
  if (t >= L0(15) && t < tKant + 0.9) bPose = "jump";
  if (t > L0(16) + 0.5) bPose = t > tVarm ? "dance" : "stand";
  if (t > L0(24) - 0.2) bPose = "hype";

  // ---------- ENGLANDO (hype-mand) ----------
  const eX = track(t, [[0, 780], [L1(5), 780], [L0(6) - 0.2, 1010], [L0(12) - 0.2, 1010], [L0(12), 1000], [L1(15) + 1.2, 1000], [L0(16) + 0.8, 800]]);
  const eY = track(t, [[0, FB], [L1(5), FB], [L0(6) - 0.2, F1], [L0(12) - 0.2, F1], [L0(12), F2], [L1(15) + 1.2, F2], [L0(16) + 0.8, ROOF]]);
  let ePose: ManPose = "hype";
  if (t > L1(5)) ePose = "dance";
  if (t > tVandt - 0.3 && t < L0(15)) ePose = "jump";
  if (t > L1(15) && t < tVarm) ePose = "stand";
  if (t >= tVarm) ePose = "dance";
  if (t > L0(24) - 0.2) ePose = "jump";
  const eJumpY = (t > tBen - 0.1 && t < tBen + 0.8 ? -Math.sin(clamp((t - tBen + 0.1) / 0.9) * Math.PI) * 70 : 0) + (ePose === "jump" ? -Math.abs(Math.sin(t * Math.PI * 2.15)) * 40 : 0);

  // ---------- HENDE (gul kjole) ----------
  const wX = track(t, [[0, 560], [L0(1) - 0.3, 560], [L0(1), 120], [L1(1) + 0.1, 380], [L1(1) + 0.4, 560], [L0(12) - 0.2, 560], [L0(12), 470], [L0(16) + 0.5, 470], [L0(16) + 1, 900]]);
  const wY = track(t, [[0, FB], [L0(1) - 0.3, FB], [L0(1), FB - 80], [L1(1) + 0.1, F1 + 60], [L1(1) + 0.4, F1], [L0(12) - 0.2, F1], [L0(12), F2], [L0(16) + 0.5, F2], [L0(16) + 1, ROOF]]);
  let wPose: WomanPose = t > tBen - 0.3 && t < L0(1) ? "jump" : "dance";
  if (t > L0(1) - 0.3 && t < L1(1) + 0.4) wPose = "stand";
  if (t > L0(24) - 0.2) wPose = "up";
  const wJump = t > tBen - 0.1 && t < tBen + 0.8 ? -Math.sin(clamp((t - tBen + 0.1) / 0.9) * Math.PI) * 80 : 0;
  const wBob = t > L0(1) && t < L1(1) + 0.4 ? -Math.abs(Math.sin(t * 9)) * 16 : 0;

  // ---------- etage-synlighed (spar tegning) ----------
  const showClub = t < L0(7) + 0.5;
  const showKitchen = t > L0(4) && t < L0(13);
  const showLiving = t > L0(11) && t < L0(16);
  const showRoof = t > L1(15);


  return (
    <g>
      {showRoof && <Roof t={t} sun={roofSun} clouds={clouds} photos={photos} chest={chest} chestAt={tKiste} sign={signOn} glemt={glemt} calendar={calendar} rain={rain} />}
      {!showRoof && <rect x={-1200} y={-2400} width={4000} height={ROOF + 2400} fill="#05071a" />}
      <Building t={t} shake={shake} disco={t > L0(12) ? 1 : 0.4} roofDoor={roofDoor} />

      {/* ---------- KÆLDER ---------- */}
      {showClub && (
        <g>
          <Lasers t={t} x={1150} y={F1 + 90} k={0.5 + bp * 0.5} />
          <Speaker x={600} y={FB} t={t} pump={pump} s={0.95} />
          <Speaker x={1560} y={FB} t={t} pump={pump} s={0.8} />
          <Man id="munk-dj" st={MUNKEN} x={t < L1(5) ? 1020 : mX} y={t < L1(5) ? FB : mY} s={0.72} pose={t < L1(5) ? "dj" : mPose} t={t} smile={0.6} turn={-0.1} />
          <Man id="balk-dj" st={BALKEN} x={1290} y={FB} s={0.72} pose="dj" t={t + 0.3} smile={0.7} turn={0.1} />
          <DjBooth x={1150} y={FB} t={t} sign={clamp((t - T(3, "munken") + 0.2) / (T(3, "balken") - T(3, "munken") + 0.6))} wave={t > L0(4) && t < L0(5) + 0.5 ? 1 : 0.3 + bp * 0.4} />
          <Crowd t={t} jump={t > tBen - 0.3 ? 1 : 0.3} beat={bp} x0={420} x1={1650} y={FB + 230} s={1.25} seed="c1" />
        </g>
      )}
      {/* hende: løber op ad kældertrappen */}
      {(t < L0(16) + 1.2) && (
        <Woman id="w" x={wX} y={wY + wJump + wBob} s={0.7} pose={wPose} t={t} dressC="#e0a81a" skinC="#9a6446" smile={0.8} turn={0.2} hairWind={t > L0(12) ? 0.3 : 0} />
      )}

      {/* ---------- KØKKEN ---------- */}
      {showKitchen && (
        <g>
          <Clock x={1420} y={F2 + 250} t={t} at={L0(11)} stopAt={tStress + 0.05} />
          <ColaSponge x={880} y={F1 - 380} t={t} colaAt={tCola} spongeAt={tSvamp} />
          <FirstClass x={820} y={F1} t={t} at={tKlasse} />
          <g transform={`translate(1440,${F1}) scale(0.55) translate(-1440,${-F1})`}><Crates x={1440} y={F1} t={t} at={tKasse - 0.4} /></g>
          <Sneakers x={700} y={F1} t={t} at={tSko} s={0.8} />
          <Money t={t} at={tPenge - 0.15} x0={450} x1={1550} y0={F2 + 80} y1={F1} />
        </g>
      )}

      {/* ---------- STUE ---------- */}
      {showLiving && <g transform={`translate(1380,${F3 + 300}) scale(0.6) translate(-1380,${-(F3 + 300)})`}><Battery x={1380} y={F3 + 300} t={t} at={tEnergi} /></g>}

      <Man id="eng" st={ENGLANDO} x={eX} y={eY + eJumpY} s={0.72} pose={ePose} t={t + 0.7} smile={0.7} turn={0.05} />
      {/* figurer der følger med op */}
      {t > L1(5) && (
        <Man id="munk" st={MUNKEN} x={mX} y={mY + mJumpY} s={0.72} pose={mPose} k={mK} t={t} smile={t > tHoved ? 0.8 : 0.2} turn={0.15} glow={mHeart} look={mPose === "down" ? 0 : 0} squint={mPose === "down" ? 0.8 * mK : 0}
          holdR={mPose === "hype" ? <Sparkler t={t} on={smooth((t - tFlamme + 0.2) / 0.3)} /> : undefined} />
      )}
      {t > L1(5) && (
        <Man id="balk" st={BALKEN} x={bX} y={bY} s={0.72} pose={bPose} t={t + 0.4} smile={0.8} turn={-0.15}
          holdR={bPose === "toast" ? <g><rect x={-14} y={-120} width={28} height={110} rx={8} fill="#5a3410" /><rect x={-8} y={-160} width={16} height={44} fill="#5a3410" /></g> : bPose === "hype" && t < L0(15) ? <Trophy s={0.7} t={t} /> : undefined} />
      )}

      {/* loftspære + trappelys */}
      {t > L0(14) && t < L0(17) && <Bulb x={900} y={ROOF + SLAB_Y} len={200} t={t} />}
      {/* ud over kanten: fartstriber */}
      {t > tKant - 0.2 && t < tKant + 0.9 && (
        <g opacity={1 - clamp((t - tKant) / 0.9)}>
          {Array.from({ length: 10 }).map((_, i) => <path key={i} d={`M${bX + 120},${bY - 300 - i * 60} l${220 + i * 10},${-40}`} stroke="#fff" strokeWidth={6} opacity={0.5} />)}
        </g>
      )}
      {/* lys fra loftslemmen ned i trappeopgangen */}
      {roofDoor > 0 && t < L0(17) && <rect x={STAIR + 40} y={ROOF} width={260} height={F3 - ROOF} fill="url(#gSunBeam)" opacity={roofDoor * 0.6} />}
    </g>
  );
};

const SLAB_Y = 60;
