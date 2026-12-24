import React from "react";
import { C, Gp, Pt, Lead, rect, poly, circ, ell, heart, line, star, Banner, rrect } from "../glass/kit";
import { Medallion, Roundel } from "../glass/Medallion";
import { Person } from "../glass/figures";
import { clamp, easeOut, step, shade, hr, lerp, mix, beatPulse } from "../lib";
import { wt, ls, BEATS } from "../data/timing";

/** P9 · "Unge bror, lad mig tale til dig" – storebror med armen om lillebror, et skriftbånd ruller ud */
export const PUnge: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(8);
  const tTale = wt(8, "tale");
  const unroll = easeOut((t - tTale + 0.1) / 0.6);
  const warm = step(t, t0, 0.5);
  return (
    <Medallion id="p9" r={400} shape="circle" band={C.GREEN} field={C.BLUE} field2={C.DBLUE} lit={0.95 + warm * 0.15} glow="#ffe2a8" gx={0.4} gy={0.35}>
      {/* gade-kant/bænk i baggrunden */}
      <Gp d={rect(-460, 120, 920, 40)} c={C.BROWN} />
      <Gp d={poly([[-460, 330], [460, 330], [460, 480], [-460, 480]])} c={C.GREY} />
      <Gp d={circ(260, -260, 60)} c={C.CREAM} />
      {/* storebror (venstre) med armen over lillebrors skulder */}
      <Person x={-110} y={340} s={0.85} hood={C.RUBY} pants={C.SLATE} hoodUp={false} cap={C.DGREY} chain arms="shoulder" eyes="open" mouth="open" />
      <Person x={150} y={340} s={0.85} small hood={C.AMBER} pants={C.BLUE} hoodUp={false} hair="#3a2414" arms="down" eyes="open" mouth="line" />
      {/* skriftbånd fra storebrors mund */}
      {unroll > 0.02 && <Banner x={60} y={-330} w={460} h={84} text="· · ·" c={C.CREAM} size={60} curl={26} reveal={unroll} />}
    </Medallion>
  );
};

/** P10 · "Designer virker kun på Instagram" – telefon-formet felt, outfittet bliver blankt, hjerter popper */
export const PInsta: React.FC<{ t: number }> = ({ t }) => {
  const tD = wt(9, "designer");
  const tI = wt(9, "instagram");
  const shine = step(t, tD, 0.3);
  const likes = clamp((t - tI) / 1.2);
  const hood = mix(C.GREY, C.VIOLET, shine);
  const pants = mix(C.DGREY, C.GOLD, shine);
  const n = Math.floor(lerp(0, 12400, easeOut(likes)));
  return (
    <Medallion id="p10" r={420} shape="phone" band={C.SLATE} field={shine > 0.5 ? C.ROSE : C.GREY} field2={shine > 0.5 ? C.PURPLE : C.DGREY} lit={1 + shine * 0.15} glow="#ffd6f0" gy={0.45}>
      {/* "status-bar" øverst */}
      <Gp d={rect(-240, -400, 480, 46)} c={C.SLATE} lw={7} />
      <Gp d={circ(-200, -377, 12)} c={C.CREAM} lw={4} />
      {/* blitz-glimt bag ham */}
      {shine > 0 && <Gp d={star(0, -60, 300, 120, 12)} c={C.CREAM} o={0.35 * shine} />}
      <Person x={0} y={330} s={0.95} hood={hood} pants={pants} hoodUp={false} cap={shine > 0.5 ? C.GOLD : C.DGREY} chain={shine > 0.5} arms="up" eyes="open" mouth="smile" />
      {/* hjerter (likes) der popper op */}
      {likes > 0 &&
        Array.from({ length: 9 }).map((_, i) => {
          const d = clamp(likes * 1.6 - i * 0.1);
          if (d <= 0) return null;
          const x = -200 + hr(i * 3.3) * 400;
          const y = 200 - d * 420 - hr(i) * 80;
          const s = 26 + hr(i * 9) * 20;
          return <Gp key={i} d={heart(x, y, s)} c={i % 3 ? C.RUBY : C.ROSE} lw={6} o={1 - Math.max(0, d - 0.8) * 4} />;
        })}
      {/* like-tæller */}
      <g opacity={step(t, tI, 0.2)}>
        <Gp d={rrect(-130, 360, 260, 60, 30)} c={C.CREAM} lw={6} />
        <Gp d={heart(-90, 390, 16)} c={C.RUBY} lw={4} />
        <text x={15} y={406} textAnchor="middle" fontFamily="Anton" fontSize={40} fill={C.INK}>
          {n.toLocaleString("da-DK")}
        </text>
      </g>
    </Medallion>
  );
};

/** P11 · "Handler om at lægge en plan og ramme" – blokkens plan set oppefra, rute → skive, pil rammer */
export const PRamme: React.FC<{ t: number }> = ({ t }) => {
  const tPlan = wt(10, "plan");
  const tR = wt(10, "ramme");
  const route = clamp((t - wt(10, "lægge")) / (tR - wt(10, "lægge")));
  const hit = clamp((t - tR + 0.25) / 0.25);
  const wob = t > tR ? Math.sin((t - tR) * 40) * Math.exp(-(t - tR) * 5) * 8 : 0;
  const R: number[][] = [
    [-320, 300],
    [-320, 120],
    [-120, 120],
    [-120, -80],
    [80, -80],
    [80, -200],
    [180, -200],
  ];
  // punkter langs ruten
  const seg: number[][] = [];
  for (let i = 0; i < R.length - 1; i++) for (let k = 0; k < 6; k++) seg.push([lerp(R[i][0], R[i + 1][0], k / 6), lerp(R[i][1], R[i + 1][1], k / 6)]);
  const nShow = Math.floor(seg.length * route);
  return (
    <Medallion id="p11" r={400} shape="square" band={C.AMBER} field={C.DBLUE} field2={C.BLUE} lit={1} glow="#dfeaff" gy={0.5}>
      {/* blokke set oppefra (kort) */}
      {[
        [-400, -400, 220, 220],
        [-120, -400, 160, 260],
        [100, -400, 300, 120],
        [-400, -120, 220, 180],
        [-60, -30, 140, 100],
        [180, -100, 220, 240],
        [-400, 170, 60, 240],
        [-220, 200, 220, 210],
        [60, 120, 100, 290],
        [200, 200, 200, 210],
      ].map(([x, y, w, h], i) => (
        <Gp key={i} d={rect(x, y, w, h)} c={hr(i * 1.9) > 0.5 ? C.SLATE : C.DGREY} lw={8} />
      ))}
      {/* plan-streger (hvidt glas) */}
      <g opacity={step(t, tPlan - 0.2, 0.3)}>
        {[[-400, 100, 800, 14], [-150, -400, 14, 800], [40, -400, 14, 800]].map(([x, y, w, h], i) => (
          <Gp key={i} d={rect(x, y, w, h)} c={C.ICE} lw={5} />
        ))}
      </g>
      {/* ruten tegnes */}
      {seg.slice(0, nShow).map(([x, y], i) => (i % 2 === 0 ? <Gp key={i} d={circ(x, y, 13)} c={C.GOLD} lw={5} /> : null))}
      {/* målskive */}
      <g transform={`translate(${200 + wob},-200)`}>
        <Gp d={circ(0, 0, 120)} c={C.RUBY} />
        <Gp d={circ(0, 0, 84)} c={C.CREAM} />
        <Gp d={circ(0, 0, 48)} c={C.RUBY} />
        <Gp d={circ(0, 0, 16)} c={C.GOLD} lw={6} />
      </g>
      {/* pilen */}
      {hit > 0 && (
        <g transform={`translate(${lerp(-500, 200, hit)},${lerp(260, -200, hit)}) rotate(-33)`}>
          <Gp d={rect(-260, -8, 260, 16)} c={C.BROWN} lw={6} />
          <Gp d={poly([[0, -22], [44, 0], [0, 22]])} c={C.GREY} lw={6} />
          <Gp d={poly([[-260, -8], [-300, -36], [-230, -8]])} c={C.RUBY} lw={5} />
          <Gp d={poly([[-260, 8], [-300, 36], [-230, 8]])} c={C.RUBY} lw={5} />
        </g>
      )}
      {/* rammer: et lysglimt */}
      {t > tR && <path d={circ(200, -200, 180)} fill="#fff1c0" fillOpacity={0.5 * Math.exp(-(t - tR) * 4)} style={{ mixBlendMode: "screen" }} />}
    </Medallion>
  );
};

/** P12 · "Stable sedler indtil dagen er omme" – sedler i stakke, solen går ned bag blokkene */
export const PSedler: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(11);
  const tOm = wt(11, "omme");
  // hvor mange sedler (vokser på beats)
  const nb = BEATS.filter((b) => b >= t0 - 0.05 && b <= t).length;
  const sunK = clamp((t - t0) / (tOm + 0.4 - t0));
  const sx = lerp(-260, 220, sunK);
  const sy = lerp(-300, 60, sunK * sunK);
  const dusk = step(t, tOm - 0.2, 0.6);
  const sky = mix(C.AMBER, C.NIGHT, dusk);
  const sky2 = mix(C.ORANGE, C.DBLUE, dusk);
  return (
    <Medallion id="p12" r={400} shape="circle" band={C.BLUE} field={sky} field2={sky2} lit={1.05} glow={dusk > 0.5 ? "#9ab8ff" : "#ffd89a"} gx={(sx + 450) / 900} gy={(sy + 450) / 900}>
      {/* solen */}
      <Gp d={circ(sx, sy, 80)} c={mix(C.GOLD, C.ORANGE, sunK)} />
      {/* tårnblokke */}
      {[
        [-420, -80, 160, 560],
        [-250, 20, 120, 460],
        [170, -40, 140, 520],
        [320, 40, 140, 440],
      ].map(([x, y, w, h], i) => (
        <g key={i}>
          <Gp d={rect(x, y, w, h)} c={C.SLATE} />
          {Array.from({ length: 8 }).map((_, k) => (
            <Gp key={k} d={rect(x + 20 + (k % 2) * (w / 2 - 10), y + 30 + Math.floor(k / 2) * 80, w / 2 - 40, 44)} c={dusk > 0.3 && hr(i * 7 + k) > 0.3 ? C.AMBER : "#283040"} lw={5} />
          ))}
        </g>
      ))}
      {/* sedler stablet */}
      {Array.from({ length: Math.min(nb, 22) }).map((_, i) => {
        const col = i % 2;
        const row = Math.floor(i / 2);
        const x = col ? 10 : -120;
        const y = 330 - row * 30;
        return (
          <g key={i}>
            <Gp d={rect(x, y, 110, 26)} c={i % 3 ? C.GREEN : C.LGREEN} lw={5} />
            <Pt d={circ(x + 55, y + 13, 7)} w={2.5} o={0.6} />
          </g>
        );
      })}
    </Medallion>
  );
};

/** Na-na-båndet: 6 rundeller der tænder én for én */
export const NaBand: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(12);
  const tn = [t0, t0 + 0.12, t0 + 0.24, wt(12, "nin"), wt(12, "na"), wt(12, "na", 1)];
  const xs = [-800, -480, -160, 160, 480, 800];
  return (
    <g>
      {xs.map((x, i) => {
        const lit = step(t, tn[i] - 0.03, 0.08) * (t > tn[i] ? 1 + 0.5 * Math.exp(-(t - tn[i]) * 5) : 1);
        return <Roundel key={i} x={x} y={0} r={140} c={[C.BLUE, C.RUBY, C.GREEN, C.VIOLET, C.BLUE, C.RUBY][i]} lit={0.15 + lit * 0.95} motif={i === 5 ? "heart" : "flower"} />;
      })}
    </g>
  );
};
