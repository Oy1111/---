import React from "react";
import { C, Gp, Pt, Lead, rect, poly, circ, heart, line, Pearls, Field, GlassSheen } from "../glass/kit";
import { Profile } from "../glass/figures";
import { clamp, easeOut, step, shade, hr, lerp } from "../lib";
import { wt, ls } from "../data/timing";

/** revne-linjer (genereres deterministisk fra hjertet og udad) */
const CRACKS: number[][][] = Array.from({ length: 9 }).map((_, k) => {
  const a0 = (k / 9) * Math.PI * 2 + 0.3;
  const pts: number[][] = [[0, 0]];
  let a = a0,
    r = 0;
  for (let i = 0; i < 8; i++) {
    r += 70 + hr(k * 7 + i) * 40;
    a += (hr(k * 3.1 + i * 1.7) - 0.5) * 0.7;
    pts.push([Math.cos(a) * r, Math.sin(a) * r]);
  }
  return pts;
});

/**
 * Det store hjerte-felt (omkvædet, linje 4-7):
 * to brødre i profil med et gråt glashjerte imellem, og en ring af tårnblokke rundt om ("her omkring").
 */
export const PHeart: React.FC<{ t: number }> = ({ t }) => {
  const R = 700;
  const k1 = wt(4, "kærlighed");
  const k2 = wt(5, "kærlighed");
  const k3 = wt(6, "kærlighed");
  const k4 = wt(7, "kærlighed");
  // hjertets lys: flimrer men tænder aldrig rigtigt
  const flick = (tk: number, amt: number) => {
    const d = t - tk;
    if (d < 0 || d > 1.6) return 0;
    const f = (Math.sin(d * 37) > 0.2 ? 1 : 0.25) * Math.exp(-d * 1.6);
    return f * amt;
  };
  const glow = Math.max(flick(k1, 0.7), flick(k3, 1.0));
  const crack = easeOut((t - k4 + 0.05) / 0.8);
  const rain = step(t, ls(5) - 0.2, 0.6);
  const ringRot = (t - ls(4)) * 3; // grader – ringen drejer langsomt som en urskive
  const winOff = (i: number) => (t > k2 + i * 0.08 ? 1 : 0); // vinduer slukker efter "kærlighed" (2)
  const heartCol = glow > 0.05 ? shade("#d01a3a", -0.3 + glow * 0.4) : crack > 0.2 ? "#3c3f47" : "#7d838c";
  return (
    <g>
      {/* ydre bånd + perler */}
      <Gp d={circ(0, 0, R + 60)} c={C.RUBY} lw={12} />
      <Pearls cx={0} cy={0} r={R + 30} n={110} size={11} />
      {/* ring: kvarteret rundt om hjertet */}
      <Field id="hr-ring" clip={`${circ(0, 0, R)} ${circ(0, 0, 520)}`} x={-R} y={-R} w={R * 2} h={R * 2} c={C.BLUE} c2={C.DBLUE} cell={140} seed={9} />
      <g transform={`rotate(${ringRot})`}>
        {Array.from({ length: 14 }).map((_, i) => {
          const a = (i / 14) * 360;
          const h = 120 + hr(i * 2.2) * 50;
          return (
            <g key={i} transform={`rotate(${a})`}>
              <Gp d={rect(-48, -530 - h, 96, h)} c={shade(C.CLEAR, -0.15 - hr(i) * 0.25)} lw={8} />
              {[0, 1, 2].map((r) =>
                [0, 1].map((c) => {
                  const on = hr(i * 5 + r * 3 + c) > 0.35 && winOff(i) < 0.5;
                  return <Gp key={`${r}${c}`} d={rect(-34 + c * 40, -520 - h + 16 + r * 40, 26, 26)} c={on ? C.GOLD : "#1d2230"} lw={5} />;
                }),
              )}
            </g>
          );
        })}
      </g>
      <Lead d={circ(0, 0, 520)} lw={14} />
      {/* midter-skive */}
      <Field id="hr-mid" clip={circ(0, 0, 516)} x={-520} y={-520} w={1040} h={1040} c={C.DBLUE} c2={C.SKY} cell={150} seed={4} />
      {/* brødrene i profil (vendt mod hinanden) */}
      <Profile x={-300} y={40} s={1.15} dir={1} hood={C.BLUE} />
      <Profile x={300} y={40} s={1.15} dir={-1} hood={C.PURPLE} skin={shade(C.FLESH, -0.08)} />
      {/* hjertet */}
      <g>
        {glow > 0.05 && <path d={heart(0, -10, 230)} fill="#ff4a64" fillOpacity={0.3 * glow} style={{ mixBlendMode: "screen" }} />}
        <Gp d={heart(0, -10, 150)} c={heartCol} lw={13} />
        <Lead d={line([[-90, -60], [0, 20], [100, -70]])} lw={8} />
        <Lead d={line([[0, 20], [0, 130]])} lw={8} />
        {glow < 0.05 && crack < 0.2 && <Pt d={`M-70,-80 Q-90,-40 -60,0`} w={10} c="#ffffff" o={0.25} />}
      </g>
      {/* revnen på "kærlighed" (4) */}
      {crack > 0 &&
        CRACKS.map((p, i) => {
          const n = Math.max(2, Math.round(p.length * crack));
          return <Lead key={i} d={line(p.slice(0, n))} lw={7} />;
        })}
      {/* regn over glasset (her omkring, der ikk' noget kærlighed) */}
      {rain > 0 &&
        Array.from({ length: 70 }).map((_, i) => {
          const x = -R + hr(i * 1.3) * R * 2;
          const sp = 900 + hr(i * 7) * 500;
          const y = ((hr(i * 3.7) * 2000 + t * sp) % 1700) - 850;
          return <line key={i} x1={x} y1={y} x2={x - 10} y2={y + 60} stroke="#cfe0ff" strokeOpacity={0.16 * rain} strokeWidth={3} />;
        })}
      <GlassSheen id="hr-s" clip={circ(0, 0, R + 60)} x={-R - 70} y={-R - 70} w={R * 2 + 140} h={R * 2 + 140} glowColor={glow > 0.05 ? "#ff8090" : "#cfdcff"} glow={0.25 + glow * 0.3} />
      {/* lidt koldt lys over det hele (ingen kærlighed her) */}
      <path d={circ(0, 0, R + 60)} fill="#0a1330" fillOpacity={lerp(0.04, 0.14, rain) * (1 - glow * 0.5)} />
    </g>
  );
};
