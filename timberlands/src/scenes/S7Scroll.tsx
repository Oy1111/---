import React from "react";
import { at } from "../data/timing";
import { backOut, clamp, easeIn, easeOut, lin, pulseAt } from "../lib";
import { Boot } from "../world/Boot";
import { camKeys, CK, Par } from "../world/fx";
import { Phone } from "../world/phone";
import { Bird, Feathers, Person } from "../world/props";
import { Bokeh, Feed } from "./S6Phone";
import { WindowSet } from "./Window";

/** tutorial-video på skærmen: "SÅDAN BLI'R DU EN FUGL" i 4 trin */
const Tutorial: React.FC<{ t: number; t0: number; steps: number[] }> = ({ t, t0, steps }) => {
  const step = steps.filter((s) => t >= s).length; // 1..4
  const sd = t - (steps[step - 1] ?? t0);
  const k = backOut(clamp(sd / 0.18));
  const titles = ["FLAP MED ARMENE", "KØB STØVLERNE", "SID PÅ EN KARM", "FLYV"];
  const prog = clamp((t - t0) / 2.0);
  return (
    <g>
      <rect width={400} height={860} fill="#16120e" />
      <rect y={60} width={400} height={92} fill="#f2c14e" />
      <text x={200} y={100} textAnchor="middle" fontFamily="Anton" fontSize={30} fill="#1a1008">
        SÅDAN BLI&apos;R DU
      </text>
      <text x={200} y={140} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#1a1008">
        EN FUGL
      </text>
      {/* video-billede */}
      <rect x={0} y={170} width={400} height={480} fill="#2a3450" />
      <rect x={0} y={520} width={400} height={130} fill="#3a2c24" />
      <rect x={0} y={512} width={400} height={14} fill="#eef2fa" />
      {step >= 1 && (
        <g>
          {step === 1 && <Person x={200} y={600} s={0.38} hat="beanie" armUp={0.5 + 0.5 * Math.sin(t * 22)} />}
          {step === 2 && (
            <g transform={`translate(${200 - 150 * k},${330}) scale(${0.48 * k})`}>
              <Boot id="tutBoot" tone={1} />
            </g>
          )}
          {step === 3 && (
            <g>
              <Person x={120} y={600} s={0.3} hat="beanie" />
              <Bird x={290} y={470} s={1.1 * k} color="#4c5266" boots />
            </g>
          )}
          {step === 4 && <Person x={200} y={600 - Math.abs(Math.sin(sd * 9)) * 120 * k} s={0.34} hat="beanie" armUp={0.5 + 0.5 * Math.sin(t * 26)} />}
        </g>
      )}
      <g transform={`translate(24,${600}) scale(${k})`}>
        <rect x={0} y={-36} width={titles[step - 1].length * 19 + 120} height={50} rx={8} fill="#000" opacity={0.75} />
        <text x={14} y={-2} fontFamily="Anton" fontSize={28} fill="#f2c14e">
          TRIN {step}:
        </text>
        <text x={110} y={-2} fontFamily="Anton" fontSize={28} fill="#f2ead8">
          {titles[step - 1]}
        </text>
      </g>
      {/* afspiller */}
      <rect x={20} y={680} width={360} height={8} rx={4} fill="#3a342c" />
      <rect x={20} y={680} width={360 * prog} height={8} rx={4} fill="#f2c14e" />
      <circle cx={20 + 360 * prog} cy={684} r={12} fill="#f2ead8" />
      <text x={20} y={730} fontFamily="SpaceMonoB" fontSize={18} fill="#b8ab90">
        0:{String(Math.floor(prog * 47)).padStart(2, "0")} / 0:47 · 2,1 mio. visninger
      </text>
      <text x={20} y={770} fontFamily="SpaceMonoB" fontSize={16} fill="#8a7f6a">
        @usl.fuglene · tutorial
      </text>
    </g>
  );
};

/** S7: "Scroller igennem telefonen, prøver på at lære' være ligesom fuglene" + pause */
export const S7Scroll: React.FC<{ t: number }> = ({ t }) => {
  const tSc = at(8, "Scroller");
  const tTel = at(8, "telefonen");
  const tPr = at(8, "prøver");
  const tL = at(8, "lære");
  const tV = at(8, "være");
  const tLig = at(8, "ligesom");
  const tFu = at(8, "fuglene");
  if (t < tFu - 0.02) {
    const keys: CK[] = [
      [30.4, 540, 1100, 1.15],
      [tTel, 540, 1080, 1.22, -3],
      [tPr, 540, 1060, 1.3],
      [tLig, 540, 1040, 1.5],
      [tFu, 540, 1030, 1.9],
    ];
    const c = camKeys(t, keys, 0.6);
    const scroll = easeOut(clamp((t - tSc + 0.05) / 0.95)) * 5400;
    const sw = (t0: number) => Math.max(0, Math.sin(clamp((t - t0) / 0.3) * Math.PI));
    const thumb = sw(tSc - 0.08) + sw(at(8, "igennem") - 0.08) + sw(tTel - 0.1);
    const td = t - tTel;
    const tilt = td > 0 ? Math.sin(td * 10) * Math.exp(-td * 4) * 4 : 0;
    return (
      <g>
        <Par c={c} p={0.35} filter="url(#b8)">
          <Bokeh seed={9} />
        </Par>
        <Par c={c} p={1}>
          <g transform={`translate(320,690) rotate(${tilt},220,450)`}>
            <Phone id="main7" thumb={thumb} glare={td > 0 && td < 0.6 ? td / 0.5 - 0.1 : -1}>
              {t < tPr - 0.05 ? (
                <g>
                  <Feed t={t} scroll={scroll} id="f7" focus={-1} />
                  {/* bevægelsesslør ved hurtig scroll */}
                  <rect width={400} height={860} fill="#0e0f14" opacity={clamp(1 - Math.abs(t - tSc - 0.3) * 2.2) * 0.35} />
                </g>
              ) : (
                <Tutorial t={t} t0={tPr - 0.05} steps={[tPr - 0.05, tL - 0.04, tV - 0.04, tLig - 0.04]} />
              )}
            </Phone>
          </g>
        </Par>
        {pulseAt(t, tPr - 0.05, 9) > 0.01 && <rect width={1080} height={1920} fill="#fff" opacity={pulseAt(t, tPr - 0.05, 9) * 0.25} style={{ mixBlendMode: "screen" }} />}
      </g>
    );
  }
  // FUGLENE: de rigtige fugle på karmen udenfor vinduet – letter i pausen
  const keys: CK[] = [
    [tFu, 560, 1520, 1.8],
    [tFu + 0.5, 560, 1500, 1.66],
    [34.1, 560, 1300, 1.32],
    [35.5, 560, 1000, 1.08],
    [36.35, 520, 1060, 1.12],
  ];
  const c = camKeys(t, keys, 0.7);
  const fly = easeIn(lin(t, 33.95, 35.9)) * 2.2;
  const fd = t - tFu;
  return (
    <g>
      <WindowSet
        t={t}
        cam={c}
        blind={0}
        fog={0.1}
        birds={{ sit: clamp(0.6 + fd * 3), fly }}
        dawn={0}
        inside={
          <g>
            <g transform={`translate(-60,${1166 - Math.max(0, Math.sin(lin(t, 35.6, 36.1) * Math.PI)) * 60}) scale(0.58)`}>
              <Boot id="winBoot7" tone={1} />
            </g>
            <ellipse cx={120} cy={1560} rx={200} ry={16} fill="#000" opacity={0.5} filter="url(#b5)" />
          </g>
        }
      />
      <Par c={c} p={1.05}>
        <Feathers t={t} t0={34.5} x={560} y={1300} n={9} seed={33} color="#9aa3b8" spread={700} />
      </Par>
      {pulseAt(t, tFu, 8) > 0.01 && <rect width={1080} height={1920} fill="#fff" opacity={pulseAt(t, tFu, 8) * 0.5} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
