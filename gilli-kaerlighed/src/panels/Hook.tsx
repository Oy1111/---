import React from "react";
import { C, Gp, Pt, Lead, Matte, rect, poly, circ, ell, leaf, heart, line } from "../glass/kit";
import { Medallion } from "../glass/Medallion";
import { Person, Face } from "../glass/figures";
import { clamp, easeOut, pulse, smooth, step, shade, hr, lerp } from "../lib";
import { wt, ls } from "../data/timing";

/** vinduesgitter på en blokfacade */
const Facade: React.FC<{ x: number; y: number; w: number; h: number; c?: string; win?: string; cols?: number; rows?: number; lit?: (i: number) => number; seed?: number }> = ({ x, y, w, h, c = C.DGREY, win = C.AMBER, cols = 4, rows = 8, lit, seed = 1 }) => {
  const cw = w / cols,
    rh = h / rows;
  return (
    <g>
      <Gp d={rect(x, y, w, h)} c={c} />
      {Array.from({ length: cols * rows }).map((_, i) => {
        const cx = i % cols,
          ry = Math.floor(i / cols);
        const on = lit ? lit(i) : hr(seed * 9.1 + i * 3.7) > 0.45 ? 1 : 0;
        return <Gp key={i} d={rect(x + cx * cw + cw * 0.2, y + ry * rh + rh * 0.22, cw * 0.6, rh * 0.56)} c={on > 0.5 ? win : C.SLATE} lw={6} j={0.2} />;
      })}
    </g>
  );
};

/** P1 · "Jeg ser drama rundt om hjørnet, brormand, vi må speed' op" */
export const PDrama: React.FC<{ t: number }> = ({ t }) => {
  const tDrama = wt(0, "drama");
  const tCorner = wt(0, "hjørnet");
  const tSpeed = wt(0, "speed");
  // sirene-lys bag hjørnet (blinker rødt/blåt efter "drama")
  const on = step(t, tDrama - 0.05, 0.12);
  const ph = Math.floor((t - tDrama) * 6) % 2;
  const sirenC = ph === 0 ? "#ff2a3a" : "#2a6bff";
  const peek = easeOut((t - tCorner + 0.1) / 0.5); // figuren læner sig frem rundt om hjørnet
  const speed = clamp((t - tSpeed) / 0.4);
  return (
    <Medallion
      id="p1"
      r={400}
      shape="circle"
      band={C.RUBY}
      field={C.NIGHT}
      field2={C.DBLUE}
      lit={0.9 + on * 0.25}
      glow={on ? sirenC : "#cfe0ff"}
      gx={0.85}
      gy={0.45}
      over={
        on > 0 ? (
          <g style={{ mixBlendMode: "screen" }}>
            <path d={ell(330, 40, 330, 420)} fill={sirenC} fillOpacity={0.32 * on} />
            <path d={ell(260, 260, 200, 120)} fill={sirenC} fillOpacity={0.25 * on} />
          </g>
        ) : null
      }
    >
      {/* fjern blok til højre (bag hjørnet) */}
      <Facade x={90} y={-330} w={300} h={420} c={C.SLATE} win={C.AMBER} cols={3} rows={6} seed={4} />
      {/* måne/gadelampe */}
      <Gp d={circ(250, -300, 46)} c={C.CREAM} />
      {/* gade/fortov i perspektiv */}
      <Gp d={poly([[-420, 200], [420, 120], [420, 460], [-420, 460]])} c={C.GREY} />
      <Lead d={line([[-420, 300], [420, 200]])} />
      <Lead d={line([[60, 140], [10, 460]])} />
      <Lead d={line([[250, 125], [260, 460]])} />
      {/* sirene-blink i vådt fortov */}
      {on > 0 && <path d={ell(300, 250, 140, 26)} fill={sirenC} fillOpacity={0.5 * on} />}
      {/* hjørnet: smal blok-facade i forgrunden (venstre) */}
      <g>
        <Gp d={poly([[-440, -460], [-190, -430], [-190, 460], [-440, 460]])} c={shade(C.DGREY, -0.15)} />
        {Array.from({ length: 8 }).map((_, i) => {
          const cx = i % 2,
            ry = Math.floor(i / 2);
          const x0 = -405 + cx * 105,
            y0 = -380 + ry * 200;
          const lit = hr(i * 4.3) > 0.4;
          return <Gp key={i} d={rect(x0, y0, 70, 120)} c={lit ? C.AMBER : C.SLATE} lw={7} j={0.2} />;
        })}
        {/* hjørne-kant (lys fra sirenen rammer kanten) */}
        <Gp d={poly([[-210, -432], [-182, -430], [-182, 460], [-210, 460]])} c={on > 0 ? shade(sirenC, 0.3) : C.GREY} lw={8} />
      </g>
      {/* hættefigur der træder frem fra hjørnet – stor, i sirenelyset */}
      <g transform={`translate(${lerp(-90, 0, peek)},0)`}>
        {on > 0 && <path d={ell(-20, 60, 190, 330)} fill={sirenC} fillOpacity={0.28 * on} style={{ mixBlendMode: "screen" }} />}
        <Person x={-20} y={470} s={1.12} hood={on > 0 ? shade(C.DGREY, 0.15) : C.DGREY} pants={C.SLATE} hoodUp arms="pocket" eyes="side" lean={lerp(-4, 5, peek)} />
        {/* rim-lys fra sirenen på hættens kant */}
        {on > 0 && <path d={`M60,${470 - 1.12 * 600} Q${150},${470 - 1.12 * 480} 120,${470 - 1.12 * 270}`} fill="none" stroke={shade(sirenC, 0.4)} strokeWidth={14} strokeLinecap="round" strokeOpacity={0.85 * on} />}
      </g>
      {/* fart-striber på "speed' op" */}
      {speed > 0 &&
        Array.from({ length: 7 }).map((_, i) => (
          <Gp key={i} d={rect(-420 + hr(i) * 300, -300 + i * 100, 300 + speed * 500, 16)} c={C.CREAM} lw={5} o={speed * (1 - speed * 0.4)} />
        ))}
    </Medallion>
  );
};

/** P2 · "Mistet brødre til den jungle, brormand, vi har set nok" */
export const PBroedre: React.FC<{ t: number }> = ({ t }) => {
  const t0 = ls(1);
  const tB = wt(1, "brødre");
  const tJ = wt(1, "jungle");
  const tSet = wt(1, "set");
  const tNok = wt(1, "nok");
  // to brødre "falder ud" som glasstykker
  const fall = (k: number) => clamp((t - tB - 0.05 - k * 0.18) / 0.9);
  const vines = easeOut((t - tJ + 0.15) / 1.1);
  const shut = clamp((t - tNok) / 0.25);
  const bro = (x: number, hood: string, k: number) => {
    const f = fall(k);
    if (f >= 1) return null;
    return (
      <g transform={`translate(0,${f * f * 900}) rotate(${f * (k ? -14 : 12)},${x},200)`} opacity={1 - f * 0.4}>
        <Person x={x} y={330} s={0.72} hood={hood} pants={C.SLATE} hoodUp={false} cap={k ? C.RUBY : undefined} arms="down" eyes="open" mouth="line" />
      </g>
    );
  };
  return (
    <Medallion id="p2" r={400} shape="quatre" band={C.GREEN} field={C.DBLUE} field2={C.BLUE} lit={1} glow="#d8e8ff" gx={0.5} gy={0.3}>
      {/* betonjungle i baggrunden: tårnblokke */}
      <Gp d={rect(-380, -260, 170, 520)} c={C.SLATE} />
      <Gp d={rect(210, -300, 170, 560)} c={C.SLATE} />
      {[...Array(10)].map((_, i) => (
        <Gp key={i} d={rect(i < 5 ? -350 + (i % 2) * 70 : 240 + (i % 2) * 70, -220 + Math.floor((i % 5) / 1) * 90, 44, 54)} c={hr(i + 2) > 0.5 ? C.AMBER : C.DGREY} lw={6} />
      ))}
      {/* jord */}
      <Gp d={poly([[-460, 330], [460, 330], [460, 480], [-460, 480]])} c={C.OLIVE} />
      {/* de tre brødre: midten bliver stående */}
      {bro(-170, C.BLUE, 0)}
      {bro(170, C.PURPLE, 1)}
      <Person x={0} y={350} s={0.8} hood={C.RUBY} pants={C.SLATE} hoodUp arms="down" eyes={shut > 0.5 ? "closed" : "open"} mouth="line" />
      {/* tomme huller efter dem (mørkt glas / skår) */}
      {[-170, 170].map((x, k) =>
        fall(k) > 0.15 ? (
          <g key={x} opacity={clamp((fall(k) - 0.15) * 3)}>
            <Gp d={poly([[x - 60, -120], [x + 40, -140], [x + 75, 60], [x + 50, 320], [x - 70, 320], [x - 85, 40]])} c="#0a0d18" lw={9} />
            <Pt d={line([[x - 60, -120], [x + 10, 40], [x + 75, 60]])} w={3} c="#5d6b8a" o={0.7} />
            <Pt d={line([[x + 10, 40], [x - 20, 320]])} w={3} c="#5d6b8a" o={0.7} />
          </g>
        ) : null,
      )}
      {/* junglen vokser ind fra kanterne */}
      {vines > 0 &&
        Array.from({ length: 16 }).map((_, i) => {
          const side = i % 2 ? 1 : -1;
          const y = -360 + (i >> 1) * 95;
          const len = 90 + hr(i * 3.3) * 90;
          const a = (side > 0 ? Math.PI : 0) + (hr(i) - 0.5) * 1.2;
          const x = side * 430;
          return <Gp key={i} d={leaf(x, y, a, len * vines, 0.3)} c={i % 3 ? C.GREEN : C.LGREEN} lw={7} />;
        })}
      {/* "set nok": et øje i toppen lukker */}
      <g transform="translate(0,-330)" opacity={step(t, tSet - 0.1, 0.2)}>
        <Gp d={`M-90,0 Q0,${-60 * (1 - shut)} 90,0 Q0,${60 * (1 - shut)} -90,0 Z`} c={C.CLEAR} lw={8} />
        {shut < 0.9 && <Gp d={circ(0, 0, 26 * (1 - shut))} c={C.BLUE} lw={6} />}
      </g>
      {t < t0 - 0.2 ? null : null}
    </Medallion>
  );
};

/** P3 · "Folk er stumme heromkring, de lad' deres magasin snakke" */
export const PStum: React.FC<{ t: number }> = ({ t }) => {
  const tSt = wt(2, "stumme");
  const tMag = wt(2, "magasin");
  const tSn = wt(2, "snakke");
  const cover = (k: number) => easeOut((t - tSt - k * 0.12) / 0.35);
  const open = easeOut((t - tMag + 0.05) / 0.45);
  const flap = t > tSn ? Math.abs(Math.sin((t - tSn) * 14)) : 0;
  return (
    <Medallion id="p3" r={400} shape="circle" band={C.AMBER} field={C.DGREY} field2={C.SLATE} lit={0.95} glow="#ffe9c0" gx={0.5} gy={0.55}>
      {/* tre ansigter i række – hænder for munden */}
      {[-250, 0, 250].map((x, k) => {
        const c = cover(k);
        return (
          <g key={x}>
            <Gp d={`M${x - 120},-40 Q${x - 130},-190 ${x},-210 Q${x + 130},-190 ${x + 120},-40 L${x + 110},60 L${x - 110},60 Z`} c={[C.BLUE, C.VIOLET, C.GREEN][k]} />
            <Face x={x} y={-80} r={72} eyes={k === 1 ? "wide" : "side"} mouth={c > 0.6 ? "none" : "line"} />
            {c > 0.02 && (
              <g transform={`translate(0,${(1 - c) * 160})`} opacity={c}>
                <Gp d={ell(x - 26, -28, 46, 30)} c={C.FLESH} lw={7} />
                <Gp d={ell(x + 28, -22, 46, 30)} c={shade(C.FLESH, -0.06)} lw={7} />
                <Pt d={`M${x - 64},-36 L${x + 8},-34 M${x - 60},-20 L${x + 4},-18`} w={3} o={0.5} />
              </g>
            )}
            <Gp d={poly([[x - 120, 60], [x + 120, 60], [x + 140, 150], [x - 140, 150]])} c={shade([C.BLUE, C.VIOLET, C.GREEN][k], -0.25)} />
          </g>
        );
      })}
      {/* magasinet der "snakker": et blad der slås op, sider der klapper som en mund */}
      <g transform={`translate(0,${280 - open * 30})`}>
        <Gp d={poly([[-10, -10], [-230 * (0.4 + open * 0.6), -40 - flap * 60], [-230 * (0.4 + open * 0.6), 120], [-10, 140]])} c={C.CREAM} />
        <Gp d={poly([[10, -10], [230 * (0.4 + open * 0.6), -40 - flap * 60], [230 * (0.4 + open * 0.6), 120], [10, 140]])} c={shade(C.CREAM, -0.08)} />
        {open > 0.5 && (
          <>
            <Pt d={line([[-190, 0], [-40, 20]])} w={5} o={0.6} />
            <Pt d={line([[-190, 30], [-40, 50]])} w={5} o={0.6} />
            <Pt d={line([[40, 20], [190, 0]])} w={5} o={0.6} />
            <Gp d={rect(50, 40, 120, 70)} c={C.RUBY} lw={6} />
            <text x={-115} y={-8 - flap * 30} textAnchor="middle" fontFamily="Anton" fontSize={44} fill={C.RUBY} opacity={open}>
              SNAK
            </text>
          </>
        )}
      </g>
      {/* snakke-streger ud af bladet */}
      {flap > 0 &&
        [0, 1, 2].map((i) => <Gp key={i} d={rect(-180 + i * 140, 130 - flap * 80 - i * 10, 60, 14)} c={C.GOLD} lw={5} o={flap} />)}
    </Medallion>
  );
};

/** P4 · "Har du ikk' et løvehjerte, brormand, du bli'r spist op" – heraldisk løve */
export const PLoeve: React.FC<{ t: number }> = ({ t }) => {
  const tL = wt(3, "løvehjerte");
  const tSp = wt(3, "spist");
  const hb = step(t, tL - 0.05, 0.2);
  const beat = hb * (0.85 + 0.15 * Math.abs(Math.sin((t - tL) * 7)));
  const jaw = clamp((t - tSp + 0.3) / 0.35);
  const mane = C.AMBER;
  return (
    <Medallion id="p4" r={400} shape="lobed" band={C.BLUE} field={C.RUBY} field2={C.DRUBY} lit={1.05} glow="#ffd27a" gy={0.4}>
      {/* løve (rampant), vendt mod venstre */}
      <g transform="translate(20,40) scale(1.05)">
        {/* hale (S-kurve) med kvast */}
        <Gp d={`M100,90 C210,70 160,-70 245,-150 C258,-162 282,-152 276,-134 C205,-72 238,78 112,124 Z`} c={mane} />
        {[0, 1, 2, 3].map((i) => (
          <Gp key={i} d={leaf(262, -150, -1.9 + i * 0.45, 70, 0.34)} c={i % 2 ? C.ORANGE : mane} lw={6} />
        ))}
        {/* bagben: det løftede */}
        <Gp d={`M88,112 Q70,214 -30,250 L-62,262 L-74,240 L-40,226 Q30,196 46,104 Z`} c={shade(C.GOLD, -0.08)} />
        {[0, 1, 2].map((i) => <Gp key={i} d={leaf(-62, 246, Math.PI - 0.3 + i * 0.3, 34, 0.25)} c={C.CREAM} lw={4} />)}
        {/* bagben: det plantede */}
        <Gp d={`M30,120 L100,150 L84,300 L118,330 L114,352 L8,352 L18,322 L40,300 Z`} c={C.GOLD} />
        {/* krop */}
        <Gp d={`M-90,-150 C-20,-200 80,-130 118,-10 C146,74 130,150 72,172 C24,186 -22,128 -42,46 C-58,-16 -110,-80 -90,-150 Z`} c={C.GOLD} />
        <Lead d={`M-30,-140 Q40,-60 20,170`} lw={7} />
        <Pt d={`M60,-60 Q90,20 80,120 M-10,-80 Q10,0 -10,90`} w={4} o={0.45} />
        {/* forben: øverste og nederste med kløer */}
        <Gp d={`M-80,-150 L-196,-214 Q-232,-236 -254,-214 L-246,-192 L-198,-180 L-70,-96 Z`} c={C.GOLD} />
        {[0, 1, 2].map((i) => <Gp key={i} d={leaf(-250, -214 + i * 12, Math.PI + 0.25 - i * 0.25, 36, 0.25)} c={C.CREAM} lw={4} />)}
        <Gp d={`M-56,-36 L-190,-58 Q-226,-60 -236,-38 L-226,-20 L-180,-26 L-46,14 Z`} c={shade(C.GOLD, -0.05)} />
        {[0, 1, 2].map((i) => <Gp key={i} d={leaf(-232, -40 + i * 12, Math.PI + 0.2 - i * 0.22, 34, 0.25)} c={C.CREAM} lw={4} />)}
        {/* manke (flammer bag hovedet) */}
        {Array.from({ length: 12 }).map((_, i) => {
          const a = -2.5 + i * 0.36;
          return <Gp key={i} d={leaf(-80, -222, a, 120 + (i % 3) * 22, 0.34)} c={i % 2 ? mane : C.ORANGE} lw={7} />;
        })}
        {/* hoved i profil + kæbe der åbner */}
        <Gp d={`M-28,-196 C-34,-262 -104,-292 -152,-266 C-188,-248 -214,-226 -204,-204 L-190,-196 L-150,-${196 - jaw * 4} C-120,-176 -80,-150 -40,-150 Z`} c={C.GOLD} />
        <Gp d={`M-196,-198 Q-214,${-176 + jaw * 40} -186,${-160 + jaw * 64} Q-150,${-160 + jaw * 40} -122,${-170 + jaw * 20} L-150,-192 Z`} c={shade(C.GOLD, -0.12)} lw={7} />
        {jaw > 0.05 && <Gp d={`M-196,-200 L-150,-192 L-${122 + jaw * 4},-${172 - jaw * 18} Q-160,${-168 + jaw * 34} -188,${-166 + jaw * 56} Z`} c={C.DRUBY} lw={5} />}
        {/* tunge og tænder */}
        {jaw > 0.2 && <Gp d={`M-186,${-168 + jaw * 50} Q-170,${-150 + jaw * 40} -150,${-170 + jaw * 30} Z`} c={C.ROSE} lw={5} />}
        <path d={`M-196,-201 l6,10 l6,-10 l6,10 l6,-10`} fill="none" stroke={C.CREAM} strokeWidth={4} />
        <path d={ell(-140, -232, 11, 8)} fill="#f6efe0" stroke={C.INK} strokeWidth={3} />
        <circle cx={-143} cy={-232} r={5} fill={C.INK} />
        <Pt d={`M-168,-250 Q-140,-262 -112,-246`} w={6} />
        <Pt d={`M-200,-214 Q-186,-212 -178,-220`} w={4} o={0.7} />
        <Gp d={ell(-70, -258, 18, 24)} c={shade(C.GOLD, -0.1)} lw={6} />
        {/* løvehjertet */}
        <g transform={`translate(-6,-40) scale(${1 + beat * 0.12})`}>
          <Gp d={heart(0, 0, 56)} c={hb > 0.1 ? "#e01e3c" : C.DRUBY} lw={9} />
          {hb > 0.1 && <path d={heart(0, 0, 84)} fill="#ff6b7a" fillOpacity={0.28 * beat} style={{ mixBlendMode: "screen" }} />}
        </g>
      </g>
      {/* stjerner i feltet */}
      {[[-300, -260], [300, -280], [-320, 260], [320, 230]].map(([x, y], i) => (
        <Gp key={i} d={circ(x, y, 22)} c={C.GOLD} lw={6} />
      ))}
    </Medallion>
  );
};
