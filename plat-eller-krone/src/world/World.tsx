import React from "react";
import { random } from "remotion";
import { Facade, Ground, Zone, ZONE, Flood, StreetLamp, GROUND, FRONT, TOP, X0, X1, NINE_C0, winX } from "./Block";
import { Car, Bills, Bubble, Posters, ShopSign, RoadSign, Graffiti, Playground, Hatch, Bag, Basement, BASE } from "./Props";
import { Person, LOOKS, Look } from "./Person";
import { Coin } from "./Coin";
import { T } from "./T";
import { clamp, easeOut, smooth } from "../lib";

const win = (t: number, a: number, b: number, fi = 0.3, fo = 0.4) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

export const HERO: Look = { skin: "#7a4e34", top: "#17181e", topKind: "puffer", pants: "#121216", pantsKind: "track", shoes: "#f2f2f2", hair: "hood" };
const RIVAL: Look = { skin: "#b07a56", top: "#5a1e1e", topKind: "puffer", pants: "#1a1a22", pantsKind: "track", shoes: "#111", hair: "cap", cap: "#0d0d12", beard: true };

/** Mønt-vinkel over tid: flip på plat/kron, dig/mig, plata/plomo – og faldet til sidst */
export const coinState = (t: number) => {
  let ang = Math.sin(t * 0.7) * 0.25;
  const flip = (a: number, b: number, halfTurns: number) => {
    ang += Math.PI * halfTurns * smooth((t - a) / Math.max(0.05, b - a));
  };
  flip(T.plat1 - 0.1, T.kron1 + 0.15, 6);
  flip(T.dig1, T.dig1 + 0.25, 1);
  flip(T.mig1, T.mig1 + 0.25, 1);
  flip(T.plomo1 - 0.05, T.plomo1 + 0.3, 1);
  flip(T.nogen1, T.nogen1 + 0.6, 1);
  flip(T.plat2 - 0.1, T.kron2 + 0.15, 6);
  flip(T.dig2, T.dig2 + 0.25, 1);
  flip(T.mig2, T.mig2 + 0.25, 1);
  flip(T.plomo2 - 0.05, T.plomo2 + 0.3, 1);
  flip(T.nogen2, T.nogen2 + 0.6, 1);
  // til sidst: kastes, snurrer og lander på krone
  flip(T.og - 0.2, T.born, 14);
  const lead = Math.max(win(t, T.plomo1 - 0.05, T.plomo1 + 1.4, 0.15, 0.8), win(t, T.plomo2 - 0.05, T.plomo2 + 1.4, 0.15, 0.8));
  return { ang, lead };
};

const Runners: React.FC<{ t: number; t0: number; dir: 1 | -1; x0: number }> = ({ t, t0, dir, x0 }) => {
  const d = t - t0;
  if (d < -0.2 || d > 3.2) return null;
  return (
    <g>
      {[0, 1, 2].map((i) => {
        const x = x0 + dir * (d * 620 - i * 210);
        const look = [LOOKS.runner, LOOKS.g3, LOOKS.q2][i];
        const s = 1.35 + i * 0.05;
        return (
          <g key={i}>
            <Person id={`run${i}`} x={x} y={GROUND + 150 + i * 46} s={s} pose="walk" t={t * 1.7 + i} look={look} flip={dir < 0} light={-1} rim="#bcd4ff" />
            {/* trøjenummer 9 */}
            <text x={x + (dir < 0 ? -2 : 2) * s} y={GROUND + 150 + i * 46 - 132 * s} textAnchor="middle" fontFamily="Anton" fontSize={44 * s} fill="#f2efe6" opacity={0.92}>9</text>
          </g>
        );
      })}
    </g>
  );
};

/** Skygge-silhuet på facaden (dig eller mig) */
const WallShadow: React.FC<{ x: number; flip: boolean; s: number; pose: "stand" | "crossed" | "talk"; t: number; op: number }> = ({ x, flip, s, pose, t, op }) =>
  op > 0 ? (
    <g filter="url(#fSil)" opacity={op}>
      <Person id={`sh${x}`} x={x} y={GROUND - 10} s={s} pose={pose} t={t} look={HERO} flip={flip} />
    </g>
  ) : null;

export const World: React.FC<{ t: number; cx: number; cy: number; zc: number }> = ({ t, cx, cy, zc }) => {
  const { ang, lead } = coinState(t);

  // facade-styring
  const nine = Math.max(win(t, T.nine1 - 0.05, T.nogen1 + 0.4, 0.12, 0.5), win(t, T.nine2 - 0.05, T.nogen2 + 0.4, 0.12, 0.5));
  const dark = Math.max(win(t, T.stoler1, T.plat2 - 0.3, 0.9, 0.6), win(t, T.stoler2, T.prover + 0.6, 0.9, 0.8));
  const police = clamp((t - (T.politi - 0.3)) / 0.5) * (1 - clamp((t - (T.gor + 0.5)) / 0.8));
  const darkX = winX(NINE_C0 + 1);

  // mønt-måne: følger kameraet vandret (uendelig langt væk), lander til sidst
  const fallK = smooth((t - (T.og - 0.2)) / (T.born - (T.og - 0.2)));
  const LAND = { x: 9010, y: GROUND + 205 };
  const mx0 = cx + 300 / zc, my0 = Math.min(600, cy - 300 / zc);
  const arc = Math.sin(fallK * Math.PI) * -160;
  const mx = lerp(mx0, LAND.x, fallK);
  const my = lerp(my0, LAND.y, fallK * fallK) + arc;
  const landed = t >= T.born;
  const bounce = landed ? Math.abs(Math.sin((t - T.born) * 14)) * Math.exp(-(t - T.born) * 6) * 30 : 0;
  const coinR = lerp(120, 70, fallK);
  const flatten = landed ? 0.35 + 0.65 * Math.exp(-(t - T.born) * 8) : 1; // lægger sig ned på asfalten

  // personer
  const rivalX = lerp(1560, 1130, smooth((t - (T.dig1 - 0.6)) / 0.9));
  const heroWalkK = smooth((t - T.grinder) / (T.herfra - T.grinder));
  const heroX =
    t < T.render1 ? 720 : t < T.prover - 0.3 ? 2860 : t < T.grinder ? 3720 : t < T.snakker - 0.5 ? lerp(3760, 4380, heroWalkK) : t < T.politi ? 7720 : 7720;
  const heroPose = t < T.render1 ? (t > T.plat1 - 0.15 && t < T.plat1 + 0.35 ? "dap" : "stand") : t >= T.grinder && t < T.herfra + 0.2 ? "walk" : "stand";

  // kælder
  const swing = 0.15 + win(t, T.willy - 0.2, T.willy + 1.6, 0.2, 0.8) * 1.2;
  const stress = win(t, T.stress - 0.1, T.hjaelp, 0.2, 0.6);
  const smokeK = win(t, T.juuen - 0.2, T.politi, 0.6, 0.6);
  const clockSpeed = 0.15 + stress * 2.5;

  // gade/kloak
  const hatchOpen = win(t, T.hurtig - 0.2, T.forbi - 0.2, 0.3, 0.35);
  const bagK = smooth((t - T.vaek2) / (T.stash - T.vaek2 + 0.25));
  const copX = t < T.forbi - 0.4 ? 10600 : t < T.ingen ? lerp(10400, 8500, easeOut((t - (T.forbi - 0.4)) / 1.3)) : lerp(8420, 11200, smooth((t - T.bumser) / 1.8));
  const carX = lerp(6620, 8600, Math.pow(clamp((t - (T.videre - 0.35)) / 1.4), 2));

  return (
    <g>
      <defs>
        <filter id="fSil" x="-50%" y="-50%" width="200%" height="200%">
          <feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.75 0" />
          <feGaussianBlur stdDeviation="4" />
        </filter>
      </defs>
      {/* himmel */}
      <rect x={X0} y={-2600} width={X1 - X0} height={TOP + 2600} fill="url(#gNightSky)" />
      {Array.from({ length: 160 }).map((_, i) => (
        <circle key={i} cx={X0 + random(`sx${i}`) * (X1 - X0)} cy={-1200 + random(`sy${i}`) * (TOP + 900)} r={1.5 + random(`sr${i}`) * 2.5} fill="#e8eeff" opacity={0.25 + 0.5 * Math.abs(Math.sin(t * (0.5 + random(`st${i}`)) + i))} />
      ))}
      {/* fjern by-silhuet bag blokken */}
      <path d={`M${X0},${TOP + 10} ${Array.from({ length: 60 }).map((_, i) => `L${X0 + i * 200},${TOP - 120 - random(`cty${i}`) * 260} L${X0 + i * 200 + 160},${TOP - 120 - random(`cty${i}`) * 260}`).join(" ")} L${X1},${TOP + 10}Z`} fill="#0c1228" opacity={0.9} />
      {/* mønt-månen (bag blokken så længe den hænger på himlen) */}
      {fallK < 0.25 && <Coin id="moon" x={mx} y={my} r={coinR} ang={ang} lead={lead} glow={1} />}

      <Facade nine={nine} dark={dark} darkX={darkX} t={t} police={police} />
      <Ground />

      {/* gaden: lygter og projektør */}
      <Flood x={380} />
      <StreetLamp x={3150} />
      <StreetLamp x={4750} />
      <StreetLamp x={7300} />
      <StreetLamp x={8650} on={0.8} />

      {/* zonen */}
      <Zone glow={Math.max(win(t, T.zone1 - 0.05, T.plata1, 0.1, 0.3), win(t, T.zone2 - 0.05, T.plata2, 0.1, 0.3))} t={t} />

      {/* ESCOBAR-graffiti + sedler */}
      <Graffiti x={3260} y={GROUND - 30} txt="ESCOBAR" reveal={clamp((t - (T.escobar - 0.5)) / 0.6)} />
      <Bills t={t} t0={T.flous - 0.25} x={3300} w={700} />

      {/* vejskilt VÆK HERFRA */}
      <RoadSign x={4560} on={win(t, T.vaek1 - 0.05, T.snakker, 0.15, 0.5)} />

      {/* kiosken der lukker */}
      <g>
        <rect x={5230} y={GROUND - 430} width={460} height={430} fill="#1a1c24" />
        <rect x={5210} y={GROUND - 450} width={500} height={24} fill="#2a2e3a" />
        <ShopSign x={5250} y={GROUND - 410} change={clamp((t - (T.forandret - 0.15)) / 0.5)} t={t} />
      </g>

      {/* plakatplank */}
      <rect x={5830} y={GROUND - 300} width={700} height={300} fill="#2a2420" />
      <rect x={5830} y={GROUND - 300} width={700} height={8} fill="#5a4a3a" />
      <Posters x={5880} y={GROUND - 270} t={t} change={clamp((t - (T.aendret - 0.3)) / 0.8)} />

      {/* bilen der "kom videre" */}
      <Car x={carX} y={GROUND + 230} s={0.95} lights={clamp((t - (T.videre - 1.2)) / 0.3)} wheelRot={(carX - 6620) * 0.6} />

      {/* kloak + taske */}
      <Hatch x={7920} y={GROUND + 215} open={hatchOpen} />
      <ellipse cx={7920} cy={GROUND + 215} rx={190} ry={50} fill="url(#rWarm)" opacity={0.5} />
      {t < T.stash + 0.3 && (
        <g opacity={1 - clamp((bagK - 0.85) / 0.15)}>
          <Bag x={lerp(7740, 7900, bagK)} y={GROUND + 200 + bagK * bagK * 40} s={0.9 - bagK * 0.3} rot={bagK * 30} />
        </g>
      )}

      {/* politibil */}
      {copX < 10500 && <Car x={copX} y={GROUND + 290} s={1.0} dir={-1} t={t} police={1} lights={1} color="url(#gPoliceCar)" wheelRot={copX * 0.6} />}

      {/* legeplads */}
      <Playground x={9250} t={t} swing={0.5 + win(t, T.og, 60, 0.6, 1) * 0.8} />

      {/* figurer */}
      {t < T.render1 && <Person id="rival" x={rivalX} y={ZONE.y + 30} s={1.5} pose={t > T.dig1 ? "talk" : "walk"} t={t} look={RIVAL} flip light={-1} rim="#bcd4ff" />}
      <Person id="hero" x={heroX} y={t < T.render1 ? ZONE.y + 30 : t > T.politi ? GROUND + 205 : GROUND + 140} s={1.5} pose={heroPose as "stand" | "walk" | "dap"} k={0.9} t={t} look={HERO} light={-1} rim="#cfe0ff" />
      {/* hero: sølvkæde */}
      <Runners t={t} t0={T.render1 - 0.6} dir={-1} x0={2900} />
      <Runners t={t} t0={T.render2 - 0.6} dir={1} x0={1450} />

      {/* dig eller mig – skygger på muren (omkvæd 2) */}
      {t > T.kron2 && t < T.render2 && (
        <g>
          <WallShadow x={2780} flip={false} s={3.0} pose="crossed" t={t} op={win(t, T.dig2 - 0.2, T.plata2, 0.2, 0.3)} />
          <WallShadow x={3300} flip s={3.0} pose="talk" t={t} op={win(t, T.mig2 - 0.2, T.plata2, 0.2, 0.3)} />
          <Person id="rival2" x={3300} y={GROUND + 230} s={1.55} pose="talk" t={t} look={RIVAL} flip light={1} rim="#bcd4ff" />
        </g>
      )}
      {/* gruppen der snakker stort */}
      {t > T.grinder && t < T.samme && (
        <g>
          {[
            [4900, LOOKS.g1, false],
            [5060, LOOKS.g4, true],
            [5200, LOOKS.g6, true],
          ].map(([x, lk, fl], i) => (
            <Person key={i} id={`grp${i}`} x={x as number} y={GROUND + 150 + i * 20} s={1.4} pose={i === 0 ? "talk" : "crossed"} t={t + i} look={lk as Look} flip={fl as boolean} />
          ))}
          <Bubble x={4930} y={GROUND - 260} t={t} t0={T.snakker - 0.1} pop={T.eksempler} s={1.2} txt="$$$" />
          <Bubble x={5110} y={GROUND - 330} t={t} t0={T.stort - 0.05} pop={T.eksempler + 0.05} s={1.0} txt="!!" />
          <Bubble x={5250} y={GROUND - 250} t={t} t0={T.stort + 0.15} pop={T.eksempler + 0.1} s={0.9} txt="..." />
        </g>
      )}
      {/* mennesker på gaden (samme gade) */}
      {t > T.samme - 1 && t < T.nogenkom && <Person id="walker" x={lerp(5900, 5150, (t - T.samme + 1) / 4)} y={GROUND + 170} s={1.35} pose="walk" t={t} look={LOOKS.g5} flip />}

      {/* kælderen */}
      <Basement t={t} swing={swing} stress={stress} smoke={smokeK} clockSpeed={clockSpeed} />
      {t > T.videre && (
        <g>
          <Person id="sitter" x={BASE.x0 + 520} y={BASE.y1 - 70} s={1.5} pose="sit" t={t} look={LOOKS.sitter} light={1} rim="#ffc27a" />
          {/* politilys gennem kældervinduet */}
          {police > 0 && <rect x={BASE.x0} y={BASE.y0} width={BASE.x1 - BASE.x0} height={BASE.y1 - BASE.y0} fill={Math.sin(t * 16) > 0 ? "#2a5aff" : "#ff2a3c"} opacity={police * 0.16} />}
        </g>
      )}

      {/* landet mønt (foran alt) */}
      {fallK >= 0.25 && (
        <g transform={`translate(${mx},${my - bounce}) scale(1,${flatten}) translate(${-mx},${-(my - bounce)})`}>
          {landed && <ellipse cx={mx} cy={my + coinR * 0.95} rx={coinR * 1.2} ry={coinR * 0.25} fill="#000" opacity={0.5} />}
          <Coin id="fall" x={mx} y={my - bounce} r={coinR} ang={landed ? 0 : ang} lead={0} glow={0.6} />
        </g>
      )}
      {landed && <circle cx={mx} cy={my} r={260} fill="url(#rCold)" opacity={Math.exp(-(t - T.born) * 2) * 0.9} />}

      {/* forgrund: dis */}
      <rect x={X0} y={GROUND - 600} width={X1 - X0} height={900} fill="url(#gHaze)" />
      <rect x={X0} y={FRONT - 40} width={X1 - X0} height={60} fill="#000" opacity={0.25} />
    </g>
  );
};
