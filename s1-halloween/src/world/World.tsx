import React from "react";
import { Walls, StringLights, Door, Bar, Window, Calendar, FloorLamp, Sofa, CoffeeTable, Ghost, Pumpkin, RoomDefs, FLOOR, BAR, Neon, WIN } from "./Room";
import { BarDrinks, TablePhone, MoneyBags, Smoke, Glint, PhoneFlash } from "./Props";
import { Figure, LOOK } from "./Figure";
import { wordTimes, lineStart, LINES } from "../data/timing";
import { beatPulse, clamp, easeOut } from "../lib";

const w0 = (line: number, w: string, i = 0, fb = 0) => wordTimes(line, w)[i] ?? fb;
const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const win = (t: number, a: number, b: number, fi = 0.2, fo = 0.3) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));
const pulse = (t: number, a: number, d = 0.45) => (t >= a && t < a + d ? Math.sin(((t - a) / d) * Math.PI) : 0);
const lineEnd = (l: number) => LINES[l][LINES[l].length - 1].t;

export const T = {
  ayy: w0(0, "ayy"),
  braek: w0(1, "brækker"),
  gaaende: w0(1, "gående"),
  peger: w0(2, "peger"),
  faa: w0(2, "få"),
  ansigt: w0(3, "ansigt"),
  historie: w0(3, "historie"),
  player: w0(4, "player"),
  game: w0(4, "game"),
  bitches: w0(5, "bitches"),
  rapper: w0(5, "rapper"),
  godt: w0(5, "godt"),
  jack: w0(6, "jack"),
  cola: w0(6, "cola"),
  mixer: w0(6, "mixer"),
  dobbel: w0(6, "dobbel"),
  flasker: w0(7, "flasker"),
  nok: w0(7, "nok"),
  stiv: w0(8, "stiv"),
  flot: w0(8, "flot"),
  one: lineStart(9),
  s1: w0(10, "s1"),
  hold: w0(11, "hold"),
  lonely: w0(11, "lonely"),
  personlig: w0(12, "personlig"),
  hellig: w0(12, "hellig"),
  bags1: lineStart(13),
  racks1: w0(13, "racks"),
  bags2: lineStart(14),
  racks2: w0(14, "racks"),
  hende: lineStart(15),
  snapchat: w0(15, "snapchat"),
  traet: w0(16, "træt"),
  snap: w0(16, "snap"),
  easy: w0(17, "easy"),
  sov: w0(17, "sov"),
  loej: w0(18, "løj"),
  to: w0(18, "to"),
  bad: w0(18, "bad"),
  kiss: w0(19, "kiss"),
  taender: w0(19, "tænder"),
  demoner: w0(20, "demoner"),
  start: w0(20, "start"),
  oktober: w0(20, "oktober"),
  halloween: w0(20, "halloween"),
  hallo: lineStart(21),
  halloween2: w0(21, "halloween"),
  fin: w0(21, "fin"),
};

export const POS = { door: 470, heroBar: 1180, witchBar: 1880, witchWin: 2800, heroDance: 2640, sofaHero: 4140, cat: 3890, devil: 4420 };

export const World: React.FC<{ t: number }> = ({ t }) => {
  const bp = beatPulse(t);
  // ---------- dør + intro ----------
  const doorOpen = ap(t, T.ayy - 0.15, 0.5);
  // ---------- helten ----------
  const walkK = clamp((t - (T.ayy + 0.4)) / (T.gaaende + 0.3 - (T.ayy + 0.4)));
  const heroX = POS.door + (POS.heroBar - POS.door) * easeOut(walkK * 1.05);
  const walking = walkK > 0 && walkK < 0.98;
  const phase = (t - T.ayy) * 6.6;
  const atBar = t < T.hold - 0.3;
  const dancing = t >= T.hold - 0.3 && t < T.lonely + 0.15;
  const sofa = t >= T.lonely + 0.15;
  // ---------- hende (heksen) ----------
  const whip = clamp((t - (T.braek - 0.1)) / 0.22);
  const witchAtBar = t < lineStart(5) - 0.3;
  const point = win(t, T.peger - 0.15, T.faa + 0.4, 0.2, 0.3);
  const witchSmile = Math.max(win(t, T.faa - 0.1, 10.6, 0.2, 0.4), win(t, T.flot - 0.1, 99, 0.2, 0.3), win(t, T.hallo, 99, 0.3, 0.3));
  const blinkPh = (t % 3.3) / 3.3;
  const blink = blinkPh > 0.95 ? Math.sin(((blinkPh - 0.95) / 0.05) * Math.PI) : 0;
  // ---------- publikum ----------
  const crowdLook = ap(t, T.bitches - 0.1, 0.3);
  // ---------- bar ----------
  const pourJ = win(t, T.jack - 0.1, T.cola - 0.1, 0.35, 0.3);
  const pourC = win(t, T.cola - 0.05, T.mixer + 0.25, 0.3, 0.3);
  const mixK = win(t, T.mixer, 40, 0.15, 0.5);
  const dbl = ap(t, T.dobbel - 0.05, 0.3);
  const extra = clamp((t - T.flasker) / (T.nok - T.flasker));
  const overflow = ap(t, T.nok - 0.05, 0.5);
  // ---------- neon ----------
  const oneW = LINES[9].slice(0, 4).map((w) => w.t);
  const letters = "THE ONE N ONLY".split("");
  const neonOn = letters.map((_, i) => {
    const wi = i < 3 ? 0 : i < 7 ? 1 : i < 9 ? 2 : 3;
    return clamp((t - oneW[wi]) / 0.25);
  });
  const s1On = clamp((t - T.s1) / 0.2);
  const s1Flash = pulse(t, T.s1, 0.4);
  // ---------- spøgelse ----------
  const sad = win(t, T.lonely - 0.15, 99, 0.3, 0.3);
  // ---------- telefon ----------
  const halo = ap(t, T.hellig - 0.05, 0.35);
  const phoneMode = t < T.bags1 - 0.3 ? "profile" : "chat";
  const msgs = [
    { from: "her" as const, txt: "send snap? 👻", t: T.snapchat - 0.2 },
    { from: "her" as const, txt: "hvor er du", t: T.snapchat + 0.4 },
    { from: "me" as const, txt: "er træt 😴", typeFrom: w0(16, "jeg", 0) - 0.05, t: T.traet + 0.05 },
    { from: "pic" as const, txt: "", t: T.snap + 0.05 },
    { from: "her" as const, txt: "okay sov godt", t: T.easy },
    { from: "me" as const, txt: "godnat", typeFrom: w0(17, "jeg", 0), t: T.sov - 0.05 },
  ];
  const flash = pulse(t, T.snap, 0.35);
  const zz = ap(t, T.sov, 0.3);
  const phoneLit = 1 - clamp((t - (T.sov + 0.6)) / 0.4);
  // ---------- penge ----------
  const pops = [0, 1, 2].map((i) => {
    const a = [LINES[13][0].t, w0(13, "big", 0), w0(13, "big", 1)][i];
    return clamp((t - a) / 0.25);
  });
  const racks = Math.max(clamp((t - T.racks1) / 0.9) * (t < T.bags2 ? 1 : 0), clamp((t - T.racks2) / 0.9));
  const echo = win(t, T.bags2, 37.6, 0.2, 0.4);
  // ---------- sofa ----------
  const girls = ap(t, T.to - 0.1, 0.35);
  const shh = win(t, T.kiss - 0.1, T.taender - 0.25, 0.15, 0.15);
  const lighter = t > T.taender - 0.25 && t < T.halloween;
  const flameK = ap(t, T.taender - 0.02, 0.15);
  const demons = clamp((t - T.demoner) / 0.8);
  // ---------- kalender ----------
  const calK = clamp((t - T.start + 0.1) / (T.oktober + 0.5 - T.start));
  const calDay = 1 + calK * 30;
  const calFlip = (calDay * 1.0) % 1;
  // ---------- finale ----------
  const chain = clamp((t - T.halloween) / 0.9);
  const blood = ap(t, T.halloween - 0.05, 0.4);
  const bolt = pulse(t, T.halloween, 0.25) + pulse(t, T.halloween2, 0.2) * 0.7;
  const titleOn = "HALLOWEEN".split("").map((_, i) => clamp((t - (T.hallo + i * 0.06)) / 0.3));
  const witchWave = win(t, T.halloween2 - 0.2, 99, 0.3, 0.3);

  const heroLookBar = t > T.braek && t < lineStart(5) ? 0.75 : 0.5;
  return (
    <g>
      <RoomDefs />
      <Walls t={t} />
      {/* titelneon over vinduet */}
      <Neon text="HALLOWEEN" x={WIN.x + WIN.w / 2} y={190} size={150} col="#ff7a1a" on={titleOn} t={t} spacing={14} />
      <Window t={t} chain={chain} blood={blood} bolt={bolt} bats={blood} />
      <Door t={t} open={doorOpen} />
      <Bar t={t} neonOn={neonOn} s1On={s1On} s1Flash={s1Flash} />
      <Calendar t={t} day={calDay} flip={calK > 0 && calK < 1 ? calFlip : 0} />
      <FloorLamp x={3530} t={t} />
      <Ghost x={4720} t={t} sad={sad} alone={sad} />
      <StringLights t={t} boost={bp * 0.2 + blood * 0.3} />
      {/* publikum foran vinduet (mørke silhuetter med lyskant) */}
      {[
        { x: 2340, look: LOOK.g2, f: false, ph: 0 },
        { x: 2520, look: LOOK.g3, f: true, ph: 1.3 },
        { x: 3040, look: LOOK.g4, f: false, ph: 2.1 },
        { x: 3250, look: LOOK.g1, f: true, ph: 0.6 },
      ].map((c, i) => {
        const turn = crowdLook;
        const flashK = i % 2 === 0 ? pulse(t, T.rapper + i * 0.1, 0.4) : pulse(t, T.godt + i * 0.05, 0.4);
        const arm = flashK > 0 || (t > T.rapper - 0.2 && t < lineStart(6)) ? ([120, -880] as [number, number]) : undefined;
        return (
          <g key={i}>
            <Figure id={`c${i}`} x={c.x} y={FLOOR + 10} s={0.66} flip={turn > 0.5 ? true : c.f} look={c.look} t={t + c.ph} silhouette rim={i % 2 ? "#ff9a4a" : "#8ab0ff"} sway={Math.sin(t * 3.3 + c.ph) * 3 * (1 + bp)} face={0.6} armF={arm} armB={[60 + Math.sin(t * 3.3 + c.ph) * 40, -880]} />
            {arm && <PhoneFlash x={c.x + (turn > 0.5 ? -1 : 1) * 118 * 0.66} y={FLOOR + 10 - 930 * 0.66} k={flashK} />}
          </g>
        );
      })}
      {/* heksen ved vinduet */}
      {!witchAtBar && (
        <Figure id="witchW" x={dancing ? POS.witchWin - 20 : POS.witchWin} y={FLOOR + 30} s={0.78} flip look={LOOK.witch} t={t} face={dancing ? 0.9 : 0.35} smile={witchSmile} blink={blink} armF={dancing ? [200, -700] : witchWave > 0 ? [80, -980 + Math.sin(t * 9) * 30] : undefined} armB={dancing ? [180, -760] : undefined} sway={dancing ? Math.sin(t * 1.6) * 3 : 0} rim="#8ab0ff" />
      )}
      {dancing && <Figure id="heroD" x={POS.heroDance} y={FLOOR + 30} s={0.78} look={LOOK.s1} t={t} face={0.9} armF={[180, -560]} armB={[170, -640]} sway={Math.sin(t * 1.6) * 3} smile={0.4} />}
      <Glint x={POS.witchWin - 40} y={FLOOR + 30 - 860 * 0.78} k={clamp((t - T.flot) / 0.5)} s={1.2} />
      {/* bar-rekvisitter */}
      <BarDrinks t={t} pourJ={pourJ} pourC={pourC} mix={mixK} dbl={dbl} extra={extra} overflow={overflow} />
      <Pumpkin id="barP" x={2030} y={BAR.top} s={0.42} lit={1} t={t} wink={win(t, T.faa - 0.05, T.faa + 0.6, 0.05, 0.05)} grin={win(t, T.faa, T.faa + 0.8, 0.1, 0.3)} />
      {/* helten ved døren/baren */}
      {atBar && (
        <Figure
          id="hero"
          x={heroX}
          y={FLOOR + 30}
          s={0.78}
          look={LOOK.s1}
          t={t}
          walk={walking ? phase : undefined}
          face={heroLookBar}
          silhouette={t < T.ayy + 0.5}
          rim="#ffcf8a"
          holdF={t > T.player - 0.4 && t < lineStart(5) ? "card" : "none"}
          armF={t > T.player - 0.4 && t < lineStart(5) ? [90, -640] : undefined}
          smile={win(t, T.game - 0.1, 13, 0.2, 0.3) * 0.8}
        />
      )}
      {/* heksen ved baren */}
      {witchAtBar && (
        <Figure id="witchB" x={POS.witchBar} y={FLOOR + 30} s={0.78} flip look={LOOK.witch} t={t} face={-0.7 + whip * 1.6} hairWhip={pulse(t, T.braek - 0.05, 0.5) * (whip > 0 ? 1 : 0)} holdF={point > 0.1 ? "point" : "cup"} armF={point > 0.1 ? [80 + 200 * point, -640 - 60 * point] : [60, -560]} smile={witchSmile} blink={t > T.ansigt && t < T.historie ? Math.max(blink, pulse(t, T.historie - 0.4, 0.5)) : blink} rim="#ffb15c" />
      )}
      <Glint x={POS.witchBar + 30} y={FLOOR + 30 - 870 * 0.78} k={clamp((t - T.historie) / 0.6)} s={0.7} />
      <Glint x={POS.witchBar - 10} y={FLOOR + 30 - 920 * 0.78} k={clamp((t - T.historie - 0.2) / 0.6)} s={0.5} />
      {/* fod-pumpkin ved døren */}
      <Pumpkin id="p0" x={830} y={FLOOR + 40} s={1.1} lit={0.6 + ap(t, T.ayy - 0.05, 0.15) * 0.4} t={t} grin={pulse(t, T.ayy, 0.8)} />
      {/* lounge */}
      <Sofa part="back" />
      {sofa && (
        <g>
          <g transform={`translate(${(1 - girls) * -500},0)`} opacity={girls}>
            <Figure id="cat" x={POS.cat} y={1940} s={0.76} look={LOOK.cat} t={t} sit face={0.8} smile={0.7} blink={blink} armF={[200, -560]} lean={0.3} />
          </g>
          <Figure id="heroS" x={POS.sofaHero} y={1940} s={0.76} look={LOOK.s1} t={t} sit face={0.7} smile={win(t, T.loej, 99, 0.2, 0.3) * 0.7} holdF={lighter ? "lighter" : shh > 0 ? "shh" : "none"} armF={lighter ? [70, -870] : shh > 0 ? [30, -850] : [150, -560]} flame={flameK} />
          <g transform={`translate(${(1 - girls) * 500},0)`} opacity={girls}>
            <Figure id="devil" x={POS.devil} y={1940} s={0.76} flip look={LOOK.devil} t={t} sit face={0.85} smile={0.75} blink={blink} armF={[180, -600]} lean={0.3} />
          </g>
          <Smoke x={POS.sofaHero + 70} y={1940 - 1000 * 0.76} t={t} t0={T.taender + 0.2} demons={demons} />
        </g>
      )}
      <Sofa part="front" />
      <CoffeeTable />
      <TablePhone t={t} mode={phoneMode} halo={halo} msgs={msgs} lit={phoneLit} zz={zz} flash={flash} />
      <MoneyBags t={t} pops={pops.map((p) => p + (t > T.bags2 ? 0 : 0))} racks={racks} echo={echo} />
      {/* varm glød fra baren og koldt fra vinduet over hele rummet */}
      <rect x={-900} y={-700} width={7000} height={4000} fill="#0a0414" opacity={0.18} />
    </g>
  );
};

export { lineEnd };
