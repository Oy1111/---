import React from "react";
import { random } from "remotion";
import { GROUND } from "./Building";
import { Person } from "./Person";
import { Hero, L, Note, T, ap, Star } from "./Sets";
import { clamp, lerp } from "../lib";

/** Boldbanen foran blok D – omkvædet. */
export const COURT = { x0: 10900, x1: 12700, hero: 11800 };
const r = (s: string) => random(s);

export const hookTimes = () => ({
  knokler: T(19, "knokler", 37.9),
  haardt: T(19, "hårdt", 38.5),
  ind: T(19, "ind", 38.8),
  sedler: T(20, "sedler", 39.6),
  alting: T(20, "alting", 40.8),
  broedre: T(21, "brødre", 41.6),
  falsk: T(21, "falsk", 42.4),
  ven: T(21, "ven", 42.7),
  snakker: T(22, "snakker", 43.6),
  ingenting: T(22, "ingenting", 44.4),
  knokler2: T(23, "knokler", 45.2),
  trykker: T(23, "trykker", 45.8),
  sedler2: T(23, "sedler", 46.2),
  omkring: T(23, "omkring", 46.9),
});

/** Projektørmaster – tænder med et "klonk" på KNOKLER */
const Flood: React.FC<{ x: number; on: number }> = ({ x, on }) => {
  const hy = GROUND - 1500;
  return (
    <g>
      <rect x={x - 12} y={hy} width={24} height={GROUND - hy + 60} fill="#1a1e2a" />
      <rect x={x - 90} y={hy - 30} width={180} height={60} rx={6} fill="#22252e" />
      {[-60, 0, 60].map((d) => <rect key={d} x={x + d - 24} y={hy - 22} width={48} height={44} rx={4} fill={on > 0 ? "#f6fbff" : "#3a3e48"} opacity={0.4 + on * 0.6} />)}
      {on > 0 && (
        <g opacity={on}>
          <polygon points={`${x - 90},${hy + 20} ${x + 90},${hy + 20} ${x + 900},${GROUND + 200} ${x - 900},${GROUND + 200}`} fill="url(#gFlood)" style={{ mixBlendMode: "screen" }} />
          <circle cx={x} cy={hy} r={420} fill="url(#rWhite)" opacity={0.7} />
        </g>
      )}
    </g>
  );
};

export const Court: React.FC<{ t: number }> = ({ t }) => {
  const H = hookTimes();
  const { x0, x1, hero } = COURT;
  const on = t < H.knokler - 0.02 ? 0 : 1;
  const surge = ap(t, H.knokler - 0.02, 0.08) * (1 - clamp((t - H.knokler - 0.1) / 0.5));
  const fy = GROUND + 30;
  const els: React.ReactNode[] = [];
  // banen
  els.push(<path key="floor" d={`M${x0 - 200},${fy} L${x1 + 200},${fy} L${x1 + 260},${fy + 520} L${x0 - 260},${fy + 520}Z`} fill="#26324a" />);
  els.push(<path key="floor2" d={`M${x0 - 200},${fy} L${x1 + 200},${fy} L${x1 + 260},${fy + 520} L${x0 - 260},${fy + 520}Z`} fill="url(#pAsphalt)" opacity={0.35} />);
  els.push(<path key="lines" d={`M${x0},${fy + 40} L${x1},${fy + 40} L${x1 + 40},${fy + 460} L${x0 - 40},${fy + 460}Z M${(x0 + x1) / 2},${fy + 40} L${(x0 + x1) / 2},${fy + 460}`} fill="none" stroke="#e8e4d8" strokeWidth={6} opacity={0.6} />);
  els.push(<ellipse key="circ" cx={(x0 + x1) / 2} cy={fy + 250} rx={180} ry={60} fill="none" stroke="#e8e4d8" strokeWidth={6} opacity={0.6} />);
  // hegn bagved
  els.push(<rect key="fence" x={x0 - 200} y={GROUND - 520} width={x1 - x0 + 400} height={550} fill="url(#pFence)" opacity={0.8} />);
  els.push(<rect key="fencet" x={x0 - 200} y={GROUND - 530} width={x1 - x0 + 400} height={12} fill="#2a2e3a" />);
  for (let px = x0 - 200; px <= x1 + 200; px += 300) els.push(<rect key={`fp${px}`} x={px - 6} y={GROUND - 530} width={12} height={560} fill="#2a2e3a" />);
  // kurv
  const hoop = (hx: number, dir: 1 | -1) => (
    <g key={`h${hx}`}>
      <rect x={hx - 10} y={GROUND - 760} width={20} height={790} fill="#2a2e3a" />
      <rect x={hx + dir * 10} y={GROUND - 780} width={dir * 90} height={14} fill="#2a2e3a" />
      <rect x={hx + dir * 90 - 70} y={GROUND - 900} width={140} height={110} fill="#e8ecf2" opacity={0.85} />
      <rect x={hx + dir * 90 - 30} y={GROUND - 860} width={60} height={46} fill="none" stroke="#c22" strokeWidth={5} />
      <ellipse cx={hx + dir * 90 + dir * 40} cy={GROUND - 805} rx={40} ry={10} fill="none" stroke="#ff6a2a" strokeWidth={6} />
      <path d={`M${hx + dir * 130 - 36},${GROUND - 803} l10,50 l52,0 l10,-50`} stroke="#ddd" strokeWidth={2} fill="none" opacity={0.6} />
    </g>
  );
  els.push(hoop(x0 - 60, 1), hoop(x1 + 60, -1));
  els.push(<Flood key="fl1" x={x0 - 260} on={on} />, <Flood key="fl2" x={x1 + 260} on={on} />);
  if (surge > 0) els.push(<rect key="surge" x={x0 - 1500} y={GROUND - 2400} width={x1 - x0 + 3000} height={3200} fill="#f2f8ff" opacity={surge * 0.5} />);

  // --- "Tænker på min' sedler": sedler daler ned over banen ---
  const rain = t - H.sedler + 0.2;
  if (rain > 0) {
    for (let i = 0; i < 46; i++) {
      const st = r(`nr${i}`) * 1.4;
      const a = rain - st;
      if (a < 0) continue;
      const nx = x0 - 300 + r(`nx${i}`) * (x1 - x0 + 600) + Math.sin(a * 2 + i) * 60;
      const ny = GROUND - 1600 + a * (380 + r(`nv${i}`) * 200);
      if (ny > fy + 480) continue;
      els.push(<Note key={`n${i}`} x={nx} y={ny} rot={a * 140 + i * 30} s={0.38 + r(`ns${i}`) * 0.2} sx={Math.cos(a * 4 + i)} op={0.95} />);
    }
  }

  // --- brødre + falsk ven ---
  const dapK = ap(t, H.broedre - 0.25, 0.3) * (1 - ap(t, H.falsk + 0.2, 0.4));
  const fakeK = ap(t, H.falsk - 0.05, 0.35);
  els.push(<Person key="br1" id="br1" x={hero - 330 + dapK * 40} y={GROUND + 150} s={1.28} pose="dap" look={L.br1} t={t} k={dapK} light={1} rim="#ffc27a" />);
  els.push(<Person key="br2" id="br2" x={hero + 330 - dapK * 40} y={GROUND + 156} s={1.3} pose="dap" look={L.br2} t={t + 0.4} k={dapK} flip light={-1} rim="#ffc27a" />);
  // falsk ven: grånes, kantlyset bliver koldt, glider bagud og blegner
  els.push(
    <g key="fake" opacity={1 - fakeK * 0.75} style={{ filter: fakeK > 0 ? `grayscale(${fakeK}) blur(${fakeK * 2}px)` : undefined }} transform={`translate(${-fakeK * 160},${-fakeK * 30})`}>
      <Person id="fake" x={hero - 640} y={GROUND + 110} s={1.2} pose="phone" look={L.fake} t={t} flip={false} light={1} rim={fakeK > 0.2 ? "#6a8aff" : "#ffc27a"} />
    </g>,
  );
  // maske der falder af på "ven"
  const maskT = t - H.ven;
  if (maskT > -0.4 && maskT < 1.4) {
    const mx = hero - 640 + 8 - fakeK * 160, my = GROUND + 110 - 270 - fakeK * 30 + Math.max(0, maskT) ** 2 * 800;
    els.push(
      <g key="mask" transform={`translate(${mx},${my}) rotate(${Math.max(0, maskT) * 200})`} opacity={1 - clamp(maskT)}>
        <path d="M-26,-20 Q0,-36 26,-20 Q30,10 0,34 Q-30,10 -26,-20Z" fill="#f4f1ea" />
        <ellipse cx={-10} cy={-6} rx={6} ry={4} fill="#111" />
        <ellipse cx={10} cy={-6} rx={6} ry={4} fill="#111" />
        <path d="M-12,12 Q0,22 12,12" stroke="#111" strokeWidth={3} fill="none" />
      </g>,
    );
  }

  // --- rivaler ved hegnet: snakker ---
  const rivals: [string, number][] = [["riv1", x1 - 180], ["riv2", x1 - 40], ["riv3", x1 + 100]];
  rivals.forEach(([id, rx], i) => {
    els.push(<Person key={id} id={id} x={rx} y={GROUND + 40} s={1.08} pose={i === 1 ? "talk" : i === 0 ? "phone" : "crossed"} look={L[id]} t={t + i} flip light={-1} rim="#7ab8ff" />);
  });
  const bubK = ap(t, H.snakker - 0.15, 0.2);
  const empty = t > H.ingenting - 0.05;
  if (bubK > 0 && t < H.knokler2 + 0.2) {
    rivals.forEach(([, rx], i) => {
      const by = GROUND - 380 - i * 60 + Math.sin(t * 5 + i) * 6;
      const pop = empty ? clamp((t - H.ingenting - i * 0.08) / 0.18) : 0;
      if (pop >= 1) return;
      els.push(
        <g key={`bub${i}`} transform={`translate(${rx - 30},${by}) scale(${bubK * (1 + pop * 0.4)})`} opacity={1 - pop}>
          <path d="M-90,-50 Q-90,-80 -60,-80 L60,-80 Q90,-80 90,-50 L90,-10 Q90,20 60,20 L10,20 L-10,50 L-10,20 L-60,20 Q-90,20 -90,-10Z" fill="#f4f1ea" />
          <text x={0} y={-14} textAnchor="middle" fontFamily="Anton" fontSize={44} fill="#1a1c24">{empty ? "…" : ["BLA", "BLA", "BLA"][i]}</text>
        </g>,
      );
    });
  }

  // --- tællemaskine på bænken: "trykker sedler" ---
  const bx = hero + 640;
  const ctK = ap(t, H.knokler2 - 0.3, 0.3);
  const flipping = t > H.trykker - 0.1;
  const count = flipping ? Math.min(99000, Math.floor((t - H.trykker + 0.1) * 26000)) : 0;
  els.push(
    <g key="bench" opacity={ctK}>
      <rect x={bx - 220} y={GROUND - 20} width={440} height={22} rx={4} fill="url(#gWood)" />
      <rect x={bx - 200} y={GROUND} width={14} height={90} fill="#1a1c22" />
      <rect x={bx + 186} y={GROUND} width={14} height={90} fill="#1a1c22" />
      <g transform={`translate(${bx},${GROUND - 20})`}>
        <path d="M-110,0 L110,0 L100,-110 L-100,-110Z" fill="#2a2c34" />
        <path d="M-100,-110 L100,-110 L80,-150 L-80,-150Z" fill="#3a3e48" />
        <rect x={-70} y={-92} width={140} height={44} rx={4} fill="#0a1a10" />
        <text x={0} y={-58} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={30} fill="#5aff8a">{String(count).padStart(5, "0")}</text>
        <circle cx={0} cy={-70} r={120} fill="url(#rGreen)" opacity={flipping ? 0.5 : 0.15} />
        {/* bunken der bladres */}
        {Array.from({ length: 6 }).map((_, i) => {
          const ph = flipping ? ((t * 9 + i / 6) % 1) : 0;
          return <Note key={i} x={-10 + ph * 40} y={-160 - ph * 40 - i * 3} rot={-ph * 150} s={0.6} sx={Math.cos(ph * Math.PI)} op={flipping ? 1 - ph * 0.3 : (i < 1 ? 1 : 0)} />;
        })}
      </g>
    </g>,
  );

  // --- helten midt på banen ---
  const hpose = t < H.broedre - 0.3 ? "crossed" : t < H.falsk + 0.5 ? "dap" : "crossed";
  const hk = hpose === "dap" ? dapK : 0;
  const ring = t - H.haardt;
  if (ring > 0 && ring < 0.8) els.push(<ellipse key="ring" cx={hero} cy={GROUND + 170} rx={ring * 1400} ry={ring * 220} fill="none" stroke="#f6fbff" strokeWidth={14} opacity={1 - ring / 0.8} />);
  els.push(<Hero key="hero" x={hero} y={GROUND + 170} s={1.42} pose={hpose} t={t} k={hk} light={-1} rim="#f6fbff" glint={on * (0.5 + 0.5 * Math.sin(t * 6))} />);
  if (dapK > 0.6 && t < H.falsk) els.push(<Star key="dapst" x={hero - 180} y={GROUND - 60} r={40} />);
  return <g>{els}</g>;
};

/** Neonskilt på blok D's tag */
export const RoofNeon: React.FC<{ t: number; x: number; y: number }> = ({ t, x, y }) => {
  const H = hookTimes();
  const letters = "KNOKLER HÅRDT".split("");
  return (
    <g>
      <rect x={x - 640} y={y - 20} width={1280} height={24} fill="#1a1c22" />
      {[-560, -200, 200, 560].map((d) => <rect key={d} x={x + d - 6} y={y - 10} width={12} height={90} fill="#1a1c22" />)}
      {letters.map((ch, i) => {
        const on = t > H.knokler + i * 0.03 ? 1 : 0.12;
        const flick = t > H.omkring ? 1 : on;
        const lx = x - 560 + i * 94;
        return (
          <g key={i} opacity={flick}>
            <text x={lx} y={y - 40} textAnchor="middle" fontFamily="Anton" fontSize={170} fill={on > 0.5 ? "#fff0f6" : "#3a2a30"} stroke="#ff3d8b" strokeWidth={on > 0.5 ? 4 : 0} filter={on > 0.5 ? "url(#fNeon)" : undefined}>{ch}</text>
          </g>
        );
      })}
      {t > H.knokler && <ellipse cx={x} cy={y - 110} rx={900} ry={220} fill="url(#rMagenta)" opacity={0.6} />}
      <text x={x} y={y + 120} textAnchor="middle" fontFamily="Anton" fontSize={70} letterSpacing={30} fill={t > H.omkring ? "#ffd28a" : "#2a2420"} filter={t > H.omkring ? "url(#fNeon)" : undefined}>GILLI</text>
    </g>
  );
};

export const lerpX = lerp;
