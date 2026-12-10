import React from "react";
import { backOut, clamp, easeIn, easeOut, pulseAt, smooth } from "../lib";
import { Boot } from "../world/Boot";
import { camKeys, CK, Dust, DustBurst, LightCone, Par, Smoke } from "../world/fx";
import { Lamp } from "../world/props";
import { HEART } from "../world/phone";
import { Bokeh } from "./S6Phone";

const T0 = 50.55;
const T_LAND = 50.9; // støvlen lander i æsken
const T_LID = 51.22; // låget smækker
const T_BURN = 51.3; // titlen brændes ind
const T_SUB = 51.62;
const T_CTA = 52.6;
const T_DROP = 53.48; // hook 2 dropper

/** varm-glødende brændt tekst (som nøgleordene) */
const BurnText: React.FC<{ x: number; y: number; size: number; text: string; t: number; t0: number; spacing?: number; font?: string }> = ({ x, y, size, text, t, t0, spacing = 2, font = "Anton" }) => {
  const d = t - t0;
  if (d < 0) return <text x={x} y={y} textAnchor="middle" fontFamily={font} fontSize={size} letterSpacing={spacing} fill="#3c1a08" opacity={0.06}>{text}</text>;
  const heat = Math.exp(-d * 2.2);
  const flash = Math.exp(-d * 12);
  const hot = `rgb(${Math.round(70 + 185 * heat)},${Math.round(30 + 150 * heat + 60 * flash)},${Math.round(10 + 40 * heat + 120 * flash)})`;
  const reveal = clamp(d / 0.35);
  return (
    <g>
      <defs>
        <clipPath id={`burn${t0}`}>
          <rect x={x - 600} y={y - size} width={1200 * reveal} height={size * 1.4} />
        </clipPath>
      </defs>
      <g clipPath={`url(#burn${t0})`}>
        <text x={x} y={y + 3} textAnchor="middle" fontFamily={font} fontSize={size} letterSpacing={spacing} fill="#000" opacity={0.45}>
          {text}
        </text>
        {heat > 0.02 && (
          <text x={x} y={y} textAnchor="middle" fontFamily={font} fontSize={size} letterSpacing={spacing} fill="#ff6a1f" opacity={heat} filter="url(#b8)">
            {text}
          </text>
        )}
        <text x={x} y={y} textAnchor="middle" fontFamily={font} fontSize={size} letterSpacing={spacing} fill={hot}>
          {text}
        </text>
        <text x={x} y={y - 2} textAnchor="middle" fontFamily={font} fontSize={size} letterSpacing={spacing} fill="none" stroke="#ffd696" strokeOpacity={0.25 * (1 - heat)} strokeWidth={1.5}>
          {text}
        </text>
      </g>
      {/* glød-front der løber hen over */}
      {reveal < 1 && <ellipse cx={x - 600 + 1200 * reveal} cy={y - size * 0.35} rx={40} ry={size * 0.6} fill="#ffb040" opacity={0.8} filter="url(#b12)" />}
    </g>
  );
};

/** læderlap med stikning */
const Patch: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => (
  <g>
    <rect x={x + 6} y={y + 12} width={w} height={h} rx={22} fill="#000" opacity={0.45} filter="url(#b8)" />
    <rect x={x} y={y} width={w} height={h} rx={22} fill="#b0702c" />
    <rect x={x} y={y} width={w} height={h} rx={22} fill="url(#tSuede)" opacity={0.55} style={{ mixBlendMode: "overlay" }} />
    <rect x={x} y={y} width={w} height={h * 0.45} rx={22} fill="#f0b866" opacity={0.18} />
    <rect x={x} y={y + h * 0.6} width={w} height={h * 0.4} rx={22} fill="#5a2c0c" opacity={0.3} />
    <rect x={x + 12} y={y + 12} width={w - 24} height={h - 24} rx={14} fill="none" stroke="#f2c14e" strokeWidth={4} strokeDasharray="12 9" />
  </g>
);

/** CTA-række: badge + ord + forklaring */
const CtaRow: React.FC<{ y: number; k: number; bump: number; icon: React.ReactNode; word: string; sub: string }> = ({ y, k, bump, icon, word, sub }) => {
  if (k <= 0) return null;
  const s = backOut(clamp(k), 1.8) * (1 + bump * 0.08);
  return (
    <g transform={`translate(540,${y}) scale(${s}) translate(-540,0)`} opacity={clamp(k * 3)}>
      <circle cx={210} cy={0} r={78} fill="#000" opacity={0.4} filter="url(#b8)" />
      <circle cx={210} cy={-4} r={74} fill="#2a1608" />
      <circle cx={210} cy={-4} r={74} fill="none" stroke="#c99536" strokeWidth={6} />
      <circle cx={210} cy={-4} r={62} fill="none" stroke="#f2c14e" strokeWidth={3} strokeDasharray="8 6" />
      <g transform="translate(210,-4)">{icon}</g>
      <text x={320} y={6} fontFamily="Anton" fontSize={104} letterSpacing={3} fill="#f6ecd8">
        {word}
      </text>
      <text x={324} y={64} fontFamily="Playfair" fontStyle="italic" fontSize={46} fill="#f2c14e">
        {sub}
      </text>
    </g>
  );
};

/** Outro: støvlen hopper i skoæsken, låget smækker, titlen brændes ind → LIKE / FØLG / SKRIV */
export const Outro: React.FC<{ t: number }> = ({ t }) => {
  const keys: CK[] = [
    [T0, 540, 1120, 0.98],
    [T_LAND, 540, 1150, 1.0],
    [T_LID + 0.05, 540, 1250, 1.12],
    [T_CTA - 0.05, 540, 1350, 1.32],
    [T_CTA + 0.55, 540, 1930, 1.0],
    [55.1, 540, 1950, 1.02],
  ];
  const c = camKeys(t, keys, 0.5);
  const ld = t - T_LID;
  const dd = t - T_DROP;
  const shake = (ld > 0 && ld < 0.4 ? Math.exp(-ld * 10) * 18 : 0) + (dd > 0 && dd < 0.4 ? Math.exp(-dd * 9) * 16 : 0);
  c.sx = Math.sin(t * 88) * shake;
  c.sy = Math.cos(t * 72) * shake;
  if (dd > 0) c.s *= 1 + pulseAt(t, T_DROP, 6) * 0.05;
  // støvlen falder i
  const fall = easeIn(clamp((t - T0) / (T_LAND - T0)));
  const bootY = -700 + fall * 700 + (ld > 0 ? 60 * easeOut(clamp(ld / 0.1)) : 0);
  const squash = t > T_LAND && t < T_LAND + 0.3 ? Math.sin(((t - T_LAND) / 0.3) * Math.PI) * 0.06 : 0;
  // låget
  const lid = easeIn(clamp((t - (T_LID - 0.28)) / 0.28));
  const lidY = -1600 + lid * 1600;
  const cta = clamp((t - T_CTA) / 0.5);
  const bump = pulseAt(t, T_DROP, 5);
  const BOX_L = 150;
  const BOX_R = 930;
  return (
    <g>
      <Par c={c} p={0.35} filter="url(#b8)">
        <Bokeh seed={14} warm={1 + bump * 0.6} />
      </Par>
      <Par c={c} p={0.9}>
        <Lamp x={540} y={500} s={0.85} on={1} cord={900} swing={ld > 0 ? Math.sin(ld * 4) * 6 * Math.exp(-ld) : 0} />
        <LightCone x={540} y={550} w0={220} y1={1700} w1={1300} k={0.8 + bump * 0.4} />
      </Par>
      <Par c={c} p={1}>
        {/* bænkplade */}
        <path d="M-600 1440 L1680 1440 L1900 2600 L-820 2600 Z" fill="url(#tBench)" />
        <path d="M-600 1440 L1680 1440 L1900 2600 L-820 2600 Z" fill="#1a0c05" opacity={0.45} />
        <ellipse cx={540} cy={1560} rx={760} ry={220} fill="url(#gLampPool)" opacity={0.9} style={{ mixBlendMode: "screen" }} />
        <ellipse cx={540} cy={1556} rx={460} ry={34} fill="#000" opacity={0.6} filter="url(#b12)" />
        {/* æskens indre bagvæg */}
        <path d={`M${BOX_L + 30} 1110 L${BOX_R - 30} 1110 L${BOX_R} 1190 L${BOX_L} 1190 Z`} fill="#4a2a12" />
        <path d={`M${BOX_L + 30} 1110 L${BOX_R - 30} 1110 L${BOX_R - 30} 1150 L${BOX_L + 30} 1150 Z`} fill="#000" opacity={0.35} />
        {/* silkepapir */}
        <path d={`M${BOX_L + 10} 1190 C300 1120 420 1170 520 1130 C640 1170 760 1110 ${BOX_R - 10} 1190 Z`} fill="#efe6d2" opacity={0.85} />
        {/* støvlen */}
        {t < T_LID + 0.05 && (
          <g transform={`translate(300,${1080 + bootY}) scale(${0.78 * (1 + squash)},${0.78 * (1 - squash)})`}>
            <Boot id="outroBoot" tone={1} eyes={1} smile={1} wings={0.2} wingAmt={1} rim="#ffcf7a" />
          </g>
        )}
        {/* æskens forside */}
        <rect x={BOX_L} y={1190} width={BOX_R - BOX_L} height={360} fill="url(#tCard)" />
        <rect x={BOX_L} y={1190} width={BOX_R - BOX_L} height={360} fill="#b4622a" opacity={0.42} />
        <rect x={BOX_L} y={1190} width={BOX_R - BOX_L} height={14} fill="#000" opacity={0.3} />
        <rect x={BOX_L} y={1190} width={10} height={360} fill="#fff" opacity={0.12} />
        <rect x={BOX_R - 10} y={1190} width={10} height={360} fill="#000" opacity={0.25} />
        <Patch x={205} y={1250} w={670} h={250} />
        <BurnText x={540} y={1395} size={118} text="TIMBERLANDS" t={t} t0={T_BURN} />
        <BurnText x={540} y={1468} size={40} text="CHROME! × SKOMAGER" t={t} t0={T_SUB} spacing={6} font="SpaceMonoB" />
        {t > T_BURN && <Smoke t={t} x={540} y={1360} n={10} seed={8} t0={T_BURN} spread={260} rise={300} size={70} k={clamp(2.2 - (t - T_BURN) * 1.1)} />}
        {/* låget */}
        <g transform={`translate(0,${lidY})`}>
          <path d={`M${BOX_L + 10} 1060 L${BOX_R - 10} 1060 L${BOX_R + 22} 1110 L${BOX_L - 22} 1110 Z`} fill="#c87a3a" />
          <path d={`M${BOX_L + 10} 1060 L${BOX_R - 10} 1060 L${BOX_R + 22} 1110 L${BOX_L - 22} 1110 Z`} fill="url(#tCard)" opacity={0.6} />
          <rect x={BOX_L - 22} y={1110} width={BOX_R - BOX_L + 44} height={110} fill="url(#tCard)" />
          <rect x={BOX_L - 22} y={1110} width={BOX_R - BOX_L + 44} height={110} fill="#a45624" opacity={0.45} />
          <rect x={BOX_L - 22} y={1206} width={BOX_R - BOX_L + 44} height={14} fill="#000" opacity={0.3} />
          <text x={540} y={1180} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={30} letterSpacing={8} fill="#3a1a08" opacity={0.75}>
            STR. 44 · WHEAT · USL
          </text>
        </g>
        {ld > 0 && <DustBurst t={t} t0={T_LID} x={540} y={1550} w={900} seed={12} />}
        <Dust t={t} x={150} y={700} w={800} h={900} n={26} seed={44} />
      </Par>
      {/* CTA */}
      {cta > 0 && (
        <g>
          <rect width={1080} height={1920} fill="#0a0604" opacity={0} />
          <defs>
            <linearGradient id="ctaShade" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#0a0604" stopOpacity={0} />
              <stop offset="0.38" stopColor="#0a0604" stopOpacity={0.55} />
              <stop offset="1" stopColor="#0a0604" stopOpacity={0.9} />
            </linearGradient>
          </defs>
          <rect width={1080} height={1920} fill="url(#ctaShade)" opacity={cta} />
          <CtaRow
            y={930}
            k={(t - T_CTA - 0.1) / 0.3}
            bump={bump}
            word="LIKE"
            sub="hvis den ramte"
            icon={<path d={HEART} transform="scale(2.4)" fill="#ff4a5a" />}
          />
          <CtaRow
            y={1150}
            k={(t - T_CTA - 0.35) / 0.3}
            bump={pulseAt(t, T_DROP + 0.08, 5)}
            word="FØLG"
            sub="for mere"
            icon={
              <g fill="#f2ead8">
                <circle cx={-8} cy={-18} r={16} />
                <path d="M-36 26 C-36 0 20 0 20 26 Z" />
                <rect x={22} y={-6} width={26} height={7} rx={3} fill="#f2c14e" />
                <rect x={31.5} y={-15.5} width={7} height={26} rx={3} fill="#f2c14e" />
              </g>
            }
          />
          <CtaRow
            y={1370}
            k={(t - T_CTA - 0.6) / 0.3}
            bump={pulseAt(t, T_DROP + 0.16, 5)}
            word="SKRIV"
            sub="hvad du synes"
            icon={<path d="M-32 -26 L32 -26 C40 -26 44 -22 44 -14 L44 12 C44 20 40 24 32 24 L-4 24 L-22 40 L-20 24 L-32 24 C-40 24 -44 20 -44 12 L-44 -14 C-44 -22 -40 -26 -32 -26 Z" fill="#f2ead8" />}
          />
          {t > T_DROP && (
            <g opacity={smooth(clamp((t - T_DROP - 0.05) / 0.4))} transform={`translate(540,${1575 - 20 * (1 - easeOut(clamp((t - T_DROP) / 0.4)))})`}>
              <text x={0} y={0} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={58} fill="#f6ecd8">
                og ønsk det næste nummer
              </text>
              <path d="M-300 28 L300 28" stroke="#f2c14e" strokeWidth={4} strokeDasharray="12 9" />
            </g>
          )}
        </g>
      )}
      {pulseAt(t, T_LID, 7) > 0.01 && <rect width={1080} height={1920} fill="#ffe2a8" opacity={pulseAt(t, T_LID, 7) * 0.25} style={{ mixBlendMode: "screen" }} />}
      {pulseAt(t, T_BURN, 4) > 0.01 && <rect width={1080} height={1920} fill="#ff9a3c" opacity={pulseAt(t, T_BURN, 4) * 0.18} style={{ mixBlendMode: "screen" }} />}
      {bump > 0.01 && <rect width={1080} height={1920} fill="#fff2d0" opacity={bump * 0.3} style={{ mixBlendMode: "screen" }} />}
      {/* fade ud til sidst */}
      <rect width={1080} height={1920} fill="#000" opacity={clamp((t - 54.55) / 0.45)} />
    </g>
  );
};
