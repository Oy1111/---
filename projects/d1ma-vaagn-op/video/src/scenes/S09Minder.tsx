import React from "react";
import { C, PaperDefs, Paper, Layer, Glow, rough, rect, circle, lin, ease, wob, rng, smooth } from "../lib/paper";
import { at, atL, SceneProps } from "../timeline";

/** Morens profil (stort hoved, vendt mod højre). */
const HEAD: [number, number][] = [
  [80, 1900], [120, 1640], [150, 1560], [120, 1460], [70, 1380], [40, 1240], [50, 1080], [110, 930], [220, 820], [380, 770], [540, 790], [660, 860], [740, 960], [770, 1060], [770, 1140], [830, 1230], [860, 1290], [820, 1320], [800, 1340], [830, 1380], [800, 1410], [810, 1460], [780, 1520], [700, 1560], [640, 1600], [640, 1700], [700, 1900],
];

export const S09Minder: React.FC<SceneProps> = ({ now, t0, t1 }) => {
  const t = now - t0;
  const k = lin(now, t0, t1);
  const P = at("Posttraumatisk,");
  const shock = lin(now, P - 0.05, P + 0.08) * (1 - lin(now, P + 0.3, P + 1.2));
  const shake = shock * Math.sin(t * 70) * 14;
  const cam = { x: wob(t, 0.07, 8) + shake, y: wob(t, 0.06, 6) + shake * 0.6, z: 1.0 + ease(k) * 0.12 };
  const L1 = lin(now, atL("ting,", 24) - 0.1, atL("ting,", 24) + 0.2);
  const L2 = lin(now, at("opdagede,") - 0.1, at("opdagede,") + 0.2);
  const L3 = lin(now, at("galt") - 0.1, at("galt") + 0.2);
  const crack = ease(lin(now, at("opvækst") - 0.05, at("opvækst") + 0.4));
  const crumple = ease(lin(now, P - 0.05, P + 0.35));
  const storm = lin(now, at("slås") - 0.2, at("slås") + 0.1);
  const bolt = storm * (Math.sin(t * 31) > 0.3 ? 1 : 0.2);
  const r = rng(2900);
  // krølle-folder: tilfældigt net af lige folder
  const creases = Array.from({ length: 14 }).map(() => {
    const x = r() * 1080, y = 600 + r() * 1300, a = r() * Math.PI, L = 300 + r() * 600;
    return [x - Math.cos(a) * L, y - Math.sin(a) * L, x + Math.cos(a) * L, y + Math.sin(a) * L];
  });
  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920}>
      <PaperDefs />
      <defs>
        <clipPath id="mind"><ellipse cx={420} cy={1110} rx={280} ry={250} /></clipPath>
        <linearGradient id="bg9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.night} /><stop offset="1" stopColor="#1e2a44" /></linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#bg9)" />
      <Layer depth={0.1} cam={cam} sh={0}>
        <Glow x={820} y={1100} r={520} o={0.25} />
      </Layer>
      {/* hovedet (silhuet) */}
      <Layer depth={0.3} cam={cam} sh={3}>
        <Paper d={smooth(HEAD, false) + " L80 1900 Z"} fill="#2a1c24" edge={0.15} />
        {/* knold */}
        <Paper d={rough(circle(150, 900, 120, 120, 24), 2910, 1.4)} fill="#1d1513" edge={0.12} />
        {/* øje og vipper i profil */}
        <path d="M690 1100 Q 715 1090 735 1102" stroke={C.cream2} strokeWidth={4} fill="none" />
        <path d="M700 1094 L694 1080 M712 1091 L710 1076 M724 1093 L726 1079" stroke={C.cream2} strokeWidth={3} />
      </Layer>
      {/* tankerne inde i hovedet: et lille papirdiorama */}
      <Layer depth={0.45} cam={cam} sh={2}>
        <ellipse cx={420} cy={1110} rx={290} ry={260} fill="#000" opacity={0.6} />
        <g clipPath="url(#mind)">
          <rect x={100} y={820} width={640} height={580} fill="#22324e" />
          {/* lille hus */}
          <g>
            <Paper d={rough([[250, 1260], [250, 1100], [340, 1020], [430, 1100], [430, 1260]], 2920, 1.2)} fill={C.blue3} edge={0.2} />
            <Paper d={rough(rect(275, 1130, 50, 50), 2921, 0.8)} fill={L1 > 0.5 ? C.lamp : C.night2} />
            <Paper d={rough(rect(355, 1130, 50, 50), 2922, 0.8)} fill={L2 > 0.5 ? C.lamp : C.night2} />
            <Paper d={rough(rect(318, 1190, 44, 70), 2923, 0.8)} fill={L3 > 0.5 ? C.red : C.night2} />
            {/* revne i huset */}
            <path d={rough([[340, 1020], [330, 1070], [352, 1110], [334, 1170], [348, 1260]], 2924, 3, 8, false)} stroke={C.red} strokeWidth={6} fill="none" strokeDasharray={`${crack * 300} 400`} />
          </g>
          {/* skygge-figurer i vinduerne */}
          {L2 > 0.5 ? <path d={smooth([[372, 1180], [374, 1150], [386, 1140], [398, 1150], [400, 1180]])} fill="#000" /> : null}
          {/* lille pige i forgrunden */}
          <g transform="translate(560 1250)">
            <circle cx={0} cy={-80} r={24} fill={C.skin} />
            <path d="M-24 -84 Q -36 -50 -26 -30 M24 -84 Q 36 -50 26 -30" stroke="#1d1513" strokeWidth={8} fill="none" />
            <path d={smooth([[-24, -104], [0, -112], [24, -104], [26, -84], [-26, -84]])} fill="#1d1513" />
            <Paper d={rough([[-30, -56], [30, -56], [40, 20], [-40, 20]], 2930, 0.8)} fill={C.lamp} />
          </g>
          {/* storm: regn + lyn */}
          {storm > 0 ? (
            <g opacity={storm}>
              {Array.from({ length: 30 }).map((_, i) => {
                const x = 120 + ((i * 47 + t * 400) % 600), y = 840 + ((i * 83 + t * 900) % 560);
                return <line key={i} x1={x} y1={y} x2={x - 10} y2={y + 34} stroke="#9fc0ea" strokeWidth={3} opacity={0.6} />;
              })}
              <path d="M470 840 L430 960 L480 960 L420 1100 L520 930 L470 930 L510 840Z" fill="#fff6c8" opacity={bolt} />
            </g>
          ) : null}
        </g>
        <ellipse cx={420} cy={1110} rx={280} ry={250} fill="none" stroke={C.cream2} strokeWidth={5} strokeDasharray="14 10" opacity={0.6} />
      </Layer>
      {/* krøllet papir på "Posttraumatisk" */}
      <Layer depth={0.9} cam={cam} sh={0}>
        {creases.map((c, i) => (
          <g key={i} opacity={crumple * 0.7}>
            <line x1={c[0]} y1={c[1]} x2={c[2]} y2={c[3]} stroke="#000" strokeOpacity={0.35} strokeWidth={4} />
            <line x1={c[0] + 3} y1={c[1] + 3} x2={c[2] + 3} y2={c[3] + 3} stroke="#fff" strokeOpacity={0.12} strokeWidth={3} />
          </g>
        ))}
      </Layer>
      <rect width={1080} height={1920} fill="#fff4e0" opacity={shock * 0.35} />
      <rect width={1080} height={1920} fill="#1a0a10" opacity={crumple * 0.12} />
    </svg>
  );
};
