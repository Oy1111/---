import React from "react";
import { C, PaperDefs, Paper, Layer, rough, rect, lin, ease, easeOut, easeIn, wob, rng, smooth, mix } from "../lib/paper";
import { MotherShield, KidFront, D1maFront } from "../lib/figures";
import { atL, SceneProps } from "../timeline";

const EYE = (open: number): string => {
  const h = 230 * open;
  return smooth([[140, 1140], [340, 1140 - h * 0.9], [540, 1140 - h], [740, 1140 - h * 0.9], [940, 1140], [740, 1140 + h * 0.75], [540, 1140 + h * 0.85], [340, 1140 + h * 0.75]]);
};

export const S10System: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const SW = atL("Ka'", 28) - 0.25;
  const phaseB = now >= SW;
  if (!phaseB) {
    const k = lin(now, t0, SW);
    const cam = { x: wob(t, 0.08, 6), y: wob(t, 0.06, 6), z: 1.0 + ease(k) * 0.15 };
    // reflekser skifter på "set de ting"
    const ref = now < atL("set", 26) ? 0 : now < atL("ting", 26) ? 1 : now < atL("Glemmer", 27) ? 2 : 3;
    const vig = lin(now, atL("vigtige", 27) - 0.1, atL("vigtige", 27) + 0.3);
    // øjenlåget prøver at lukke på "Glemmer", men springer op
    const gl = atL("Glemmer", 27);
    const close = Math.sin(Math.PI * lin(now, gl - 0.1, gl + 0.45)) * 0.85;
    const open = 1 - close;
    return (
      <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
        <PaperDefs />
        <defs><clipPath id="eye10"><path d={EYE(open)} /></clipPath></defs>
        <rect width={1080} height={1920} fill={C.night} />
        <Layer depth={0.2} cam={cam} sh={3}>
          {/* hud omkring øjet */}
          <Paper d={rough(rect(-100, 700, 1280, 900), 3000, 2, 40)} fill={C.skin2} edge={0.1} />
          <path d={EYE(1.25)} fill={C.skin} />
          {/* bryn */}
          <Paper d={smooth([[200, 820], [420, 760], [700, 770], [900, 840], [880, 870], [690, 810], [420, 800], [220, 850]])} fill="#1d1513" />
        </Layer>
        <Layer depth={0.4} cam={cam} sh={2}>
          <g clipPath="url(#eye10)">
            <rect x={100} y={800} width={900} height={700} fill="#f3ece0" />
            <circle cx={540} cy={1140} r={190} fill="#4a2d1e" />
            <circle cx={540} cy={1140} r={150} fill="#5e3a26" />
            {Array.from({ length: 24 }).map((_, i) => {
              const a = (i / 24) * Math.PI * 2;
              return <line key={i} x1={540 + Math.cos(a) * 80} y1={1140 + Math.sin(a) * 80} x2={540 + Math.cos(a) * 180} y2={1140 + Math.sin(a) * 180} stroke="#3a2216" strokeWidth={4} />;
            })}
            <circle cx={540} cy={1140} r={78} fill="#0b0806" />
            {/* refleks i pupillen: det hun har set */}
            <g transform="translate(540 1140)" opacity={0.85}>
              {ref === 1 ? [0, 1, 2, 3].map((i) => <rect key={i} x={-48 + i * 28} y={-60} width={8} height={120} fill="#c9d6ee" />) : null}
              {ref === 2 ? <path d="M-14 50 L14 50 L14 -10 L6 -26 L6 -50 L-6 -50 L-6 -26 L-14 -10Z" fill="#c9d6ee" /> : null}
              {ref === 3 ? (
                <g>
                  <circle cx={-22} cy={-14} r={14} fill={C.lamp} opacity={0.6 + vig * 0.4} />
                  <rect x={-34} y={2} width={24} height={36} fill={C.lamp} opacity={0.6 + vig * 0.4} />
                  <circle cx={22} cy={-8} r={12} fill={C.lamp} opacity={0.6 + vig * 0.4} />
                  <rect x={12} y={6} width={20} height={30} fill={C.lamp} opacity={0.6 + vig * 0.4} />
                  <circle cx={0} cy={0} r={90} fill="url(#glowLamp)" opacity={vig} style={{ mixBlendMode: "screen" }} />
                </g>
              ) : null}
            </g>
            <ellipse cx={600} cy={1070} rx={36} ry={22} fill="#fff" opacity={0.85} />
            <ellipse cx={470} cy={1200} rx={14} ry={9} fill="#fff" opacity={0.5} />
          </g>
          {/* øjenlåg-kant og vipper */}
          <path d={EYE(open)} fill="none" stroke="#2a1a14" strokeWidth={10} />
          {Array.from({ length: 11 }).map((_, i) => {
            const x = 220 + i * 64, yy = 1140 - 230 * open * (1 - Math.pow((x - 540) / 400, 2)) * 0.98;
            return <line key={i} x1={x} y1={yy} x2={x + (x - 540) * 0.08} y2={yy - 40} stroke="#1d1513" strokeWidth={6} strokeLinecap="round" />;
          })}
          {/* en tåre der hænger */}
          <path d="M860 1190 Q 880 1230 860 1250 Q 840 1230 860 1190Z" fill="#bfe0ff" opacity={0.85} />
        </Layer>
      </svg>
    );
  }
  // fase B: systemet
  const k = lin(now, SW, t1);
  const cam = { x: wob(t, 0.07, 8), y: wob(t, 0.06, 6) - k * 40, z: 1.0 + ease(k) * 0.1 };
  const sys = easeOut(lin(now, atL("system,", 28) - 0.15, atL("system,", 28) + 0.5));
  const sv = atL("svigtede", 28);
  const stamp = easeIn(lin(now, sv - 0.35, sv));
  const hit = lin(now, sv, sv + 0.05) * (1 - lin(now, sv + 0.1, sv + 0.5));
  const lifted = lin(now, sv + 0.35, sv + 0.8);
  const kids = lin(now, atL("børn", 28) - 0.1, atL("børn", 28) + 0.3);
  const r = rng(3100);
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <rect width={1080} height={1920} fill="#0a101c" />
      {/* bygningen: KOMMUNEN */}
      <Layer depth={0.15} cam={cam} sh={3}>
        <g transform={`translate(540 1500) scale(${0.92 + sys * 0.16}) translate(-540 -1500)`}>
          <Paper d={rough(rect(40, 620, 1000, 1100), 3110, 2, 40)} fill="#4b5363" edge={0.15} />
          <Paper d={rough(rect(20, 590, 1040, 50), 3111, 1.4)} fill="#3a404d" edge={0.2} />
          <text x={540} y={700} textAnchor="middle" fontFamily="Anton" fontSize={70} fill={C.cream2} letterSpacing={18}>KOMMUNEN</text>
          {Array.from({ length: 7 }).map((_, row) =>
            Array.from({ length: 8 }).map((_, col) => (
              <rect key={row + "-" + col} x={90 + col * 118} y={760 + row * 120} width={70} height={84} fill={r() > 0.85 ? "#c9d6ee" : "#272c37"} opacity={0.9} />
            )),
          )}
          {/* søgelys */}
          {[0, 1].map((i) => (
            <path key={i} d={`M${300 + i * 480} 620 L${180 + i * 480 + Math.sin(t * 1.2 + i * 2) * 200} 1900 L${420 + i * 480 + Math.sin(t * 1.2 + i * 2) * 200} 1900 Z`} fill="#e6efff" opacity={0.07 + sys * 0.05} style={{ mixBlendMode: "screen" }} />
          ))}
        </g>
      </Layer>
      {/* stemplet */}
      <Layer depth={0.5} cam={cam} sh={4}>
        <g transform={`translate(800 ${mix(500, 1180, stamp) - lifted * 500})`}>
          <rect x={-20} y={-900} width={40} height={820} fill="#2a2e36" />
          <Paper d={rough(rect(-90, -100, 180, 70), 3120, 1)} fill="#5a3b22" edge={0.2} />
          <Paper d={rough(rect(-150, -40, 300, 50), 3121, 1)} fill={C.red2} edge={0.2} />
        </g>
        {hit > 0 || lifted > 0 ? (
          <g transform="translate(800 1220) rotate(-8)" opacity={Math.max(hit, lifted > 0 ? 1 : 0)}>
            <rect x={-150} y={-46} width={300} height={92} fill="none" stroke={C.red} strokeWidth={9} />
            <text x={0} y={30} textAnchor="middle" fontFamily="Anton" fontSize={70} fill={C.red}>AFVIST</text>
          </g>
        ) : null}
      </Layer>
      {/* moren skærmer børnene */}
      <Layer depth={0.7} cam={cam} sh={4}>
        <Paper d={rough(rect(-100, 1700, 1280, 300), 3130, 3, 40)} fill="#141b29" edge={0.12} />
        <KidFront x={380} y={1560} s={1.15} hood />
        <KidFront x={580} y={1580} s={1.0} shirt={C.lamp} />
        <ellipse cx={480} cy={1480} rx={240} ry={200} fill="url(#glowLamp)" opacity={kids * 0.6} style={{ mixBlendMode: "screen" }} />
        <MotherShield x={480} y={1600 + hit * 6} s={1.0} arms={0.6 + kids * 0.4} />
        <ellipse cx={480} cy={1660} rx={250} ry={26} fill="#000" opacity={0.45} />
      </Layer>
      {/* den voksne D1MA i kanten, i skyggen */}
      <Layer depth={0.95} cam={cam} sh={4}>
        <D1maFront x={1010} y={1640} s={0.6} full glint={hit * 0.9 + 0.15} />
      </Layer>
      <rect width={1080} height={1920} fill="#fff" opacity={hit * 0.25} />
    </svg>
  );
};
