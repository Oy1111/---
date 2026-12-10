import React from "react";
import { C, Gp, Pt, Lead, rect, poly, circ, ell, heart, line, star, leaf, Pearls, Banner } from "../glass/kit";
import { Medallion } from "../glass/Medallion";
import { Person, OpenHand, Face } from "../glass/figures";
import { clamp, easeOut, step, shade, hr, lerp, mix } from "../lib";
import { wt, ls } from "../data/timing";

/** skriftbånd-strimmel (bølget) fra (x0,y0) langs vinkel */
const Scroll: React.FC<{ x: number; y: number; a: number; len: number; c?: string; k: number }> = ({ x, y, a, len, c = C.CREAM, k }) => {
  const n = 10;
  const top: number[][] = [],
    bot: number[][] = [];
  for (let i = 0; i <= n; i++) {
    const u = (i / n) * len;
    const wv = Math.sin(i * 0.9 + k) * 26;
    const px = x + Math.cos(a) * u - Math.sin(a) * wv;
    const py = y + Math.sin(a) * u + Math.cos(a) * wv;
    top.push([px - Math.sin(a) * 22, py + Math.cos(a) * 22]);
    bot.push([px + Math.sin(a) * 22, py - Math.cos(a) * 22]);
  }
  const d = poly([...top, ...bot.reverse()]);
  return (
    <g>
      <Gp d={d} c={c} lw={7} />
      <Pt d={line(top.slice(1, -1).map(([px, py], i) => [px + Math.sin(a) * 22 + (i % 2) * 2, py - Math.cos(a) * 22]))} w={3} o={0.45} />
    </g>
  );
};

/** P13 · "Hvad er der at sige når man har sagt for meget?" – skriftbånd vælter ud og fylder feltet */
export const PSagt: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(13);
  const tS = wt(13, "sagt");
  const pour = clamp((t - t0) / (tS + 0.6 - t0));
  const tangle = step(t, tS, 0.4);
  const n = Math.floor(lerp(1, 11, pour));
  return (
    <Medallion id="p13" r={400} shape="quatre" band={C.VIOLET} field={C.BLUE} field2={C.DBLUE} lit={1} glow="#e8e0ff" gy={0.35}>
      <Gp d={poly([[-460, 300], [460, 300], [460, 480], [-460, 480]])} c={C.GREY} />
      <Person x={-140} y={380} s={0.85} hood={C.GREEN} pants={C.SLATE} hoodUp={false} cap={C.RUBY} arms={tangle > 0.5 ? "cover" : "reach"} eyes={tangle > 0.5 ? "closed" : "open"} mouth={tangle > 0.5 ? "covered" : "open"} />
      {Array.from({ length: n }).map((_, i) => {
        const a = -0.6 + i * 0.22 + tangle * Math.sin(i * 2.1) * 0.5;
        const len = 220 + i * 25 + tangle * 80;
        return <Scroll key={i} x={-110 + i * 18} y={-150 + i * 34 - tangle * 40} a={a} len={len} k={i * 1.3 + t * (1 - tangle) * 3} c={i % 3 === 2 ? C.GOLD : C.CREAM} />;
      })}
    </Medallion>
  );
};

/** P14 · "Hvad er der at give når man har givet for meget?" – hænder der giver, til de er tomme */
export const PGivet: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(14);
  const tG = wt(14, "givet");
  const empty = step(t, tG, 0.5);
  return (
    <Medallion id="p14" r={400} shape="circle" band={C.RUBY} field={C.GREEN} field2={shade(C.GREEN, -0.2)} lit={1 - empty * 0.2} glow="#e9ffe0" gy={0.3}>
      {/* giverens hænder øverst (vendt nedad) */}
      <g opacity={1}>
        <OpenHand x={-70} y={-250} s={1.1} rot={180} skin={mix(C.FLESH, C.GREY, empty)} />
        <OpenHand x={70} y={-250} s={1.1} rot={180} flip skin={mix(C.FLESH, C.GREY, empty)} />
      </g>
      {/* hjerter/ædelsten der falder */}
      {Array.from({ length: 14 }).map((_, i) => {
        const st = t0 + i * 0.09;
        const d = t - st;
        if (d < 0 || st > tG + 0.1) return null;
        const y = -170 + d * d * 900 + d * 200;
        if (y > 420) return null;
        const x = (hr(i * 4.4) - 0.5) * 200;
        return <Gp key={i} d={i % 2 ? heart(x, y, 26) : star(x, y, 30, 14, 4)} c={i % 3 ? C.RUBY : C.GOLD} lw={6} />;
      })}
      {/* modtagerens hænder nederst (åbne opad), og en skål der flyder over */}
      <Gp d={`M-220,220 Q0,400 220,220 Z`} c={C.AMBER} />
      {Array.from({ length: Math.floor(clamp((t - t0) / (tG - t0)) * 12) }).map((_, i) => (
        <Gp key={i} d={heart(-150 + (i % 6) * 60, 200 - Math.floor(i / 6) * 40, 24)} c={C.RUBY} lw={5} />
      ))}
      {/* tomme hænder: et lille revne-mønster */}
      {empty > 0.3 && <Lead d={line([[-60, -330], [-20, -270], [-40, -210]])} lw={6} o={empty} />}
    </Medallion>
  );
};

/** P15 · "Når alting ikk' er som det plejede" – barndomsminde (fodbold i gården) der falmer og revner */
export const PPlejede: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(15);
  const tP = wt(15, "plejede");
  const fade = step(t, tP, 0.9);
  const ball = (t - t0) * 2.4;
  const bx = Math.sin(ball) * 160;
  const by = 120 - Math.abs(Math.cos(ball)) * 220;
  return (
    <Medallion id="p15" r={400} shape="lobed" band={C.AMBER} field={C.SKY} field2={C.ICE} lit={1.05 - fade * 0.25} glow="#fff4c8" gy={0.25} grey={fade}>
      <Gp d={circ(250, -250, 70)} c={C.GOLD} />
      <Gp d={rect(-460, -60, 300, 520)} c={C.ROSE} />
      <Gp d={rect(180, -100, 300, 560)} c={C.ROSE} />
      {[...Array(8)].map((_, i) => (
        <Gp key={i} d={rect(i < 4 ? -420 + (i % 2) * 120 : 220 + (i % 2) * 120, -20 + Math.floor((i % 4) / 2) * 110, 70, 70)} c={C.CREAM} lw={6} />
      ))}
      <Gp d={poly([[-460, 250], [460, 250], [460, 480], [-460, 480]])} c={C.LGREEN} />
      <Person x={-160} y={400} s={0.6} small hood={C.RUBY} pants={C.BLUE} hoodUp={false} arms="up" eyes="open" mouth="smile" />
      <Person x={170} y={400} s={0.6} small hood={C.BLUE} pants={C.SLATE} hoodUp={false} cap={C.GREEN} arms="down" eyes="open" mouth="smile" />
      <g transform={`translate(${bx},${by})`}>
        <Gp d={circ(0, 0, 34)} c={C.CLEAR} lw={6} />
        <Gp d={poly([[0, -14], [13, -4], [8, 12], [-8, 12], [-13, -4]])} c={C.LEAD} lw={3} />
      </g>
      {/* revner når det falmer */}
      {fade > 0.2 &&
        [
          [[-300, -300], [-120, -80], [-200, 140], [-60, 380]],
          [[320, -200], [120, 20], [200, 260]],
        ].map((p, i) => <Lead key={i} d={line(p)} lw={7} o={fade} />)}
    </Medallion>
  );
};

/** P16 · "Oui, oui, det' ik' så ligetil" – den lige vej snor sig til en labyrint */
export const PLigetil: React.FC<{ t: number }> = ({ t }) => {
  const tL = wt(16, "ligetil");
  const m = easeOut((t - tL + 0.05) / 0.8);
  const walk = clamp((t - ls(16)) / 2.4);
  return (
    <Medallion id="p16" r={400} shape="circle" band={C.GREEN} field={C.VIOLET} field2={C.PURPLE} lit={1} glow="#f0e0ff" gy={0.5}>
      {/* lige vej (forsvinder) */}
      <g opacity={1 - m}>
        <Gp d={poly([[-40, 460], [40, 460], [16, -420], [-16, -420]])} c={C.CREAM} />
        <Gp d={star(0, -360, 50, 20, 8)} c={C.GOLD} />
      </g>
      {/* labyrint-ringe (Chartres-agtig) */}
      <g opacity={m} transform={`rotate(${(1 - m) * 90}) scale(${0.6 + m * 0.4})`}>
        {[340, 280, 220, 160, 100].map((r, i) => {
          const gap = (i * 1.3 + 0.4) % (Math.PI * 2);
          const a0 = gap + 0.25,
            a1 = gap + Math.PI * 2 - 0.25;
          const p = (a: number) => [Math.cos(a) * r, Math.sin(a) * r];
          const [x0, y0] = p(a0),
            [x1, y1] = p(a1);
          return <path key={i} d={`M${x0},${y0} A${r},${r} 0 1,1 ${x1},${y1}`} fill="none" stroke={C.CREAM} strokeWidth={36} strokeLinecap="round" />;
        })}
        {[340, 280, 220, 160, 100].map((r, i) => {
          const gap = (i * 1.3 + 0.4) % (Math.PI * 2);
          const a0 = gap + 0.25,
            a1 = gap + Math.PI * 2 - 0.25;
          const p = (a: number) => [Math.cos(a) * r, Math.sin(a) * r];
          const [x0, y0] = p(a0),
            [x1, y1] = p(a1);
          return (
            <g key={`l${i}`}>
              <path d={`M${x0},${y0} A${r + 18},${r + 18} 0 1,1 ${x1},${y1}`} fill="none" stroke={C.LEAD} strokeWidth={8} />
              <path d={`M${x0},${y0} A${r - 18},${r - 18} 0 1,1 ${x1},${y1}`} fill="none" stroke={C.LEAD} strokeWidth={8} />
            </g>
          );
        })}
        <Gp d={circ(0, 0, 50)} c={C.GOLD} />
      </g>
      {/* lille figur der går */}
      <Person x={lerp(0, m > 0.5 ? 90 : 0, m)} y={lerp(430, m > 0.5 ? 300 : 60, m > 0.5 ? m : walk)} s={0.32} hood={C.RUBY} pants={C.SLATE} hoodUp arms="down" eyes="side" />
    </Medallion>
  );
};

/** P17 · "Ruller med en 9-9 i hans DG" – fyr bagfra i 99-trøje ved en bil der ruller ind */
export const PNi: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(17);
  const tN = wt(17, "9-9");
  const roll = easeOut((t - t0 + 0.2) / 1.0);
  const cx = lerp(-700, -60, roll);
  const wheel = (t - t0) * 400 * (1 - roll * 0.8);
  const num = step(t, tN, 0.15);
  return (
    <Medallion id="p17" r={400} shape="quatre" band={C.RUBY} field={C.NIGHT} field2={C.DBLUE} lit={1} glow="#cfe0ff" gy={0.4}>
      <Gp d={poly([[-460, 250], [460, 250], [460, 480], [-460, 480]])} c={C.DGREY} />
      <Lead d={line([[-460, 340], [460, 340]])} />
      {/* gadelygte */}
      <Gp d={rect(330, -300, 20, 560)} c={C.SLATE} />
      <Gp d={ell(340, -310, 50, 26)} c={C.GOLD} />
      {/* bilen (side) */}
      <g transform={`translate(${cx},120)`}>
        <Gp d={`M-260,120 L-260,40 Q-250,0 -200,-10 L-120,-80 Q-80,-100 20,-100 L120,-100 Q170,-90 200,-20 L260,-10 Q290,0 290,60 L290,120 Z`} c="#1e2230" />
        <Gp d={`M-150,-12 L-100,-74 L0,-80 L0,-12 Z`} c={C.ICE} lw={7} />
        <Gp d={`M20,-12 L20,-80 L110,-80 Q140,-70 160,-12 Z`} c={C.ICE} lw={7} />
        <Gp d={rect(240, 30, 46, 24)} c={C.AMBER} lw={5} />
        <Gp d={rect(-70, 60, 120, 40)} c={C.CREAM} lw={5} />
        <text x={-10} y={92} textAnchor="middle" fontFamily="Anton" fontSize={34} fill={C.INK}>
          DG
        </text>
        {[-160, 180].map((wx) => (
          <g key={wx} transform={`translate(${wx},120) rotate(${wheel})`}>
            <Gp d={circ(0, 0, 62)} c="#121418" />
            <Gp d={circ(0, 0, 34)} c={C.GREY} lw={6} />
            {[0, 1, 2, 3, 4].map((k) => (
              <Lead key={k} d={line([[0, 0], [Math.cos((k / 5) * Math.PI * 2) * 32, Math.sin((k / 5) * Math.PI * 2) * 32]])} lw={6} />
            ))}
          </g>
        ))}
      </g>
      {/* fyren bagfra med 99 */}
      <Person x={230} y={420} s={0.9} back hood={mix(C.BLUE, C.GOLD, num * 0.0)} pants={C.SLATE} hoodUp={false} hair="#2a1e18" arms="down" num="99" />
      {num > 0 && <path d={circ(230, 120, 150)} fill={C.GOLD} fillOpacity={0.3 * num * Math.exp(-(t - tN) * 2)} style={{ mixBlendMode: "screen" }} />}
    </Medallion>
  );
};

/** P18 · "Er der noget, bare sig til, vi' som familie" – familiebordet; alt bliver varmt på "familie" */
export const PFamilie: React.FC<{ t: number }> = ({ t }) => {
  const tS = wt(18, "sig");
  const tF = wt(18, "familie");
  const reach = easeOut((t - tS) / 0.6);
  const warm = step(t, tF - 0.05, 0.5);
  const fl = 0.85 + 0.15 * Math.sin(t * 17) * Math.sin(t * 7.3);
  return (
    <Medallion
      id="p18"
      r={400}
      shape="circle"
      band={C.GOLD}
      field={mix(C.DBLUE, C.AMBER, warm)}
      field2={mix(C.NIGHT, C.ORANGE, warm)}
      lit={0.85 + warm * 0.45}
      glow={warm > 0.3 ? "#ffcf7a" : "#bcd0ff"}
      gy={0.55}
      over={warm > 0 ? <path d={circ(0, 80, 380)} fill="#ffb347" fillOpacity={0.22 * warm * fl} style={{ mixBlendMode: "screen" }} /> : null}
    >
      {/* familien bag bordet */}
      {[
        [-300, C.BLUE, false],
        [-150, C.RUBY, true],
        [0, C.GREEN, false],
        [150, C.VIOLET, true],
        [300, C.AMBER, false],
      ].map(([x, c, sm], i) => (
        <Person key={i} x={x as number} y={300} s={0.62} small={sm as boolean} hood={c as string} pants={C.SLATE} hoodUp={false} hair={i === 2 ? "#5a5a5a" : "#2a1e18"} arms="down" eyes={warm > 0.5 ? "closed" : "open"} mouth={warm > 0.5 ? "smile" : "line"} />
      ))}
      {/* bordet */}
      <Gp d={poly([[-420, 120], [420, 120], [460, 230], [-460, 230]])} c={C.BROWN} />
      <Gp d={rect(-460, 230, 920, 30)} c={shade(C.BROWN, -0.3)} />
      {/* fade og brød */}
      <Gp d={ell(-200, 150, 70, 20)} c={C.CLEAR} lw={6} />
      <Gp d={ell(200, 150, 70, 20)} c={C.CLEAR} lw={6} />
      <Gp d={ell(0, 160, 90, 26)} c={C.AMBER} lw={6} />
      {/* hænder der rækker ud over bordet (sig til) */}
      {reach > 0 && (
        <>
          <Gp d={ell(lerp(-260, -60, reach), 140, 28, 18)} c={C.FLESH} lw={5} />
          <Gp d={ell(lerp(260, 60, reach), 140, 28, 18)} c={shade(C.FLESH, -0.08)} lw={5} />
        </>
      )}
      {/* lys der tændes */}
      {[-110, 110].map((x, i) => (
        <g key={x}>
          <Gp d={rect(x - 10, 60, 20, 70)} c={C.CREAM} lw={5} />
          {warm > 0 && t > tF + i * 0.08 && <Gp d={leaf(x, 60, -Math.PI / 2, 40 * fl, 0.4)} c={C.GOLD} lw={4} />}
        </g>
      ))}
      {/* hjertet over bordet */}
      <g transform={`translate(0,-330) scale(${0.8 + warm * 0.25})`}>
        <Gp d={heart(0, 0, 60)} c={warm > 0.2 ? "#e8243f" : C.DGREY} lw={8} />
        {warm > 0.2 && <path d={heart(0, 0, 100)} fill="#ff9a6b" fillOpacity={0.35 * warm} style={{ mixBlendMode: "screen" }} />}
      </g>
    </Medallion>
  );
};

/** Rosevinduet (søvnløs + daggry i outroen) */
export const Rose: React.FC<{ t: number; dawn: number }> = ({ t, dawn }) => {
  const t0 = ls(19);
  const tK1 = wt(19, "kesi");
  const tK2 = wt(19, "kesi", 1);
  const R = 900;
  const night = 1 - dawn;
  const clock = (t - t0) * 360;
  const stars = (i: number) => (t > tK1 + (i % 6) * 0.05 ? 1 : 0.2) * (i >= 6 && t < tK2 ? 0.2 : 1);
  return (
    <g>
      <Gp d={circ(0, 0, R + 70)} c={C.RUBY} lw={14} />
      <Pearls cx={0} cy={0} r={R + 36} n={140} size={12} />
      {/* 12 kronblade: nat-lag (blå) og daggry-lag (gyldent) krydsfades, så farverne aldrig blandes til gråt */}
      {Array.from({ length: 12 }).map((_, i) => {
        const a = (i / 12) * Math.PI * 2;
        const cx = Math.cos(a) * 590,
          cy = Math.sin(a) * 590;
        return (
          <g key={i}>
            <Gp d={circ(cx, cy, 250)} c={i % 2 ? C.DBLUE : C.BLUE} lw={12} />
            <Gp d={circ(cx, cy, 150)} c={C.NIGHT} lw={10} />
            {dawn > 0.01 && (
              <g opacity={dawn}>
                <Gp d={circ(cx, cy, 250)} c={i % 2 ? C.RUBY : C.GOLD} lw={12} />
                <Gp d={circ(cx, cy, 150)} c={i % 2 ? C.ORANGE : C.ROSE} lw={10} />
              </g>
            )}
            <Gp d={star(cx, cy, 90, 38, 8, a)} c={C.CREAM} lw={8} o={0.35 + 0.65 * Math.max(dawn, stars(i))} />
            {stars(i) > 0.5 && night > 0.01 && <circle cx={cx} cy={cy} r={120} fill="#fff6d8" fillOpacity={0.22 * night} style={{ mixBlendMode: "screen" }} />}
            <Gp d={circ(Math.cos(a) * 860, Math.sin(a) * 860, 40)} c={C.GOLD} lw={7} />
          </g>
        );
      })}
      {/* midter: måne → sol */}
      <Gp d={circ(0, 0, 330)} c={C.NIGHT} lw={14} />
      {dawn > 0.01 && <Gp d={circ(0, 0, 330)} c="#f7b23a" lw={14} o={dawn} />}
      {/* figuren der ikke kan sove (ved vinduet) */}
      <g opacity={night}>
        <Gp d={circ(-60, -60, 150)} c={C.CREAM} />
        <Gp d={circ(10, -90, 140)} c={C.NIGHT} lw={0.1} />
        <Face x={90} y={130} r={70} eyes="wide" mouth="line" />
        <Gp d={poly([[-10, 200], [190, 200], [230, 330], [-50, 330]])} c={C.BLUE} />
        {/* rapperen nævnes ("som KESI") → tegnet figur med navnet på et skilt (lyrik-videos-dk §3, mulighed 3) */}
        <Banner x={90} y={292} w={380} h={86} text="KESI" c={C.CREAM} size={58} curl={14} reveal={step(t, tK1 - 0.05, 0.35)} />
        {/* ur */}
        <g transform="translate(-170,150)">
          <Gp d={circ(0, 0, 60)} c={C.CLEAR} lw={7} />
          <Lead d={line([[0, 0], [Math.cos(((clock - 90) * Math.PI) / 180) * 42, Math.sin(((clock - 90) * Math.PI) / 180) * 42]])} lw={6} />
          <Lead d={line([[0, 0], [Math.cos(((clock / 12 - 90) * Math.PI) / 180) * 28, Math.sin(((clock / 12 - 90) * Math.PI) / 180) * 28]])} lw={7} />
        </g>
      </g>
      {/* sol */}
      <g opacity={dawn}>
        {Array.from({ length: 16 }).map((_, i) => (
          <Gp key={i} d={poly([[0, 0], [Math.cos((i / 16) * Math.PI * 2 - 0.1) * 300, Math.sin((i / 16) * Math.PI * 2 - 0.1) * 300], [Math.cos((i / 16) * Math.PI * 2 + 0.1) * 300, Math.sin((i / 16) * Math.PI * 2 + 0.1) * 300]])} c={i % 2 ? C.GOLD : C.ORANGE} lw={8} />
        ))}
        <Gp d={circ(0, 0, 150)} c={C.GOLD} lw={12} />
        <Gp d={heart(0, 10, 80)} c="#e8243f" lw={10} />
      </g>
    </g>
  );
};
