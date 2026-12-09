import React from "react";
import { C, Paper, rough, smooth, circle, rect } from "./paper";

type G = { x: number; y: number; s?: number; rot?: number; flip?: boolean; opacity?: number };
const tf = ({ x, y, s = 1, rot = 0, flip }: G) => `translate(${x} ${y}) rotate(${rot}) scale(${flip ? -s : s} ${s})`;

/* ======================= D1MA ======================= */
/** D1MA forfra i papir: sort hætte, strikket maske, kasket under hætten, rød camo-dunjakke.
 *  Lokalt: hætte-top ≈ -505, hofte = 60, fødder = 480 (full). glint = øjenspalte-glimt 0..1 */
export const D1maFront: React.FC<G & { full?: boolean; glint?: number; breathe?: number; arm?: number }> = (p) => {
  const { full = false, glint = 0, breathe = 0 } = p;
  const b = breathe * 4;
  return (
    <g transform={tf(p)} opacity={p.opacity ?? 1}>
      {full ? (
        <g>
          {/* bukser + sko */}
          <Paper d={rough([[-150, 40], [150, 40], [140, 300], [118, 450], [30, 452], [8, 160], [-8, 160], [-30, 452], [-118, 450], [-140, 300]], 41, 1.4)} fill={C.black2} />
          <path d="M-8 160 L-6 440 M8 160 L6 440" stroke="#000" strokeOpacity={0.35} strokeWidth={3} />
          <Paper d={rough([[-130, 440], [-22, 440], [-14, 482], [-150, 486], [-152, 466]], 42, 1)} fill={C.cream} edge={0.2} />
          <Paper d={rough([[22, 440], [130, 440], [152, 466], [150, 486], [14, 482]], 43, 1)} fill={C.cream} edge={0.2} />
          <path d="M-150 478 L-14 476 M150 478 L14 476" stroke={C.cream2} strokeWidth={6} />
        </g>
      ) : null}
      {/* jakke (camo) */}
      <g transform={`translate(0 ${-b * 0.4}) scale(${1 + breathe * 0.01} 1)`}>
        <Paper d={rough([[-150, -205], [-262, -160], [-305, -70], [-318, 70], [318, 70], [305, -70], [262, -160], [150, -205], [60, -178], [0, -168], [-60, -178]], 7, 2.2, 22)} fill="url(#camo)" edge={0.18} />
        {/* dun-quiltning */}
        {[-118, -48, 22].map((y, i) => (
          <path key={i} d={`M${-300 + i * 4} ${y + 10} Q 0 ${y + 34} ${300 - i * 4} ${y + 10}`} stroke="#000" strokeOpacity={0.28} strokeWidth={4} fill="none" />
        ))}
        <path d="M-200 -150 Q -230 -40 -220 68 M200 -150 Q 230 -40 220 68" stroke="#000" strokeOpacity={0.3} strokeWidth={4} fill="none" />
        {/* lynlås */}
        <path d="M0 -150 L0 70" stroke={C.cream2} strokeWidth={5} />
        <path d="M0 -150 L0 70" stroke="#000" strokeOpacity={0.4} strokeWidth={1.5} strokeDasharray="3 5" />
        {/* høj krave */}
        <Paper d={rough([[-118, -222], [-128, -150], [-40, -128], [0, -126], [40, -128], [128, -150], [118, -222], [0, -196]], 9, 1.6)} fill="url(#camo)" edge={0.2} />
        <path d="M-120 -150 Q 0 -112 120 -150" stroke="#000" strokeOpacity={0.35} strokeWidth={5} fill="none" />
      </g>
      {/* hætte */}
      <Paper d={smooth([[-122, -300], [-116, -420], [-66, -492], [0, -508], [66, -492], [116, -420], [122, -300], [140, -205], [62, -180], [0, -174], [-62, -180], [-140, -205]])} fill={C.black} edge={0.14} />
      {/* folder i hætten */}
      <path d="M-100 -300 Q -112 -380 -80 -450" stroke="#2c2c33" strokeWidth={4} fill="none" />
      <path d="M100 -300 Q 112 -380 80 -450" stroke="#2c2c33" strokeWidth={4} fill="none" />
      {/* maske (strik) */}
      <path d={smooth([[-74, -382], [-56, -442], [0, -460], [56, -442], [74, -382], [68, -300], [36, -240], [0, -228], [-36, -240], [-68, -300]])} fill="url(#knit)" />
      <path d={smooth([[-74, -382], [-56, -442], [0, -460], [56, -442], [74, -382], [68, -300], [36, -240], [0, -228], [-36, -240], [-68, -300]])} fill="none" stroke="#000" strokeOpacity={0.5} strokeWidth={3} />
      {/* kasket-skygge under hætten */}
      <Paper d={smooth([[-82, -404], [-44, -442], [0, -452], [44, -442], [82, -404], [62, -394], [0, -406], [-62, -394]])} fill="#09090b" edge={0.25} />
      <path d="M-62 -398 Q 0 -414 62 -398" stroke="#c9c9cf" strokeOpacity={0.35} strokeWidth={2} fill="none" />
      {/* øjenspalte (svag) + glimt */}
      <path d="M-46 -366 Q 0 -374 46 -366" stroke="#000" strokeWidth={9} strokeLinecap="round" fill="none" />
      {glint > 0 ? (
        <g opacity={glint} style={{ mixBlendMode: "screen" }}>
          <ellipse cx={-22} cy={-368} rx={7} ry={3} fill="#fff1c8" />
          <ellipse cx={22} cy={-368} rx={7} ry={3} fill="#fff1c8" />
          <ellipse cx={-22} cy={-368} rx={34} ry={12} fill="url(#glowLamp)" />
          <ellipse cx={22} cy={-368} rx={34} ry={12} fill="url(#glowLamp)" />
        </g>
      ) : null}
    </g>
  );
};

/** D1MA bagfra (kigger ind i scenen). Lokalt: hætte-top -500, fødder 480 (full). */
export const D1maBack: React.FC<G & { full?: boolean; look?: number }> = (p) => {
  const { full = true, look = 0 } = p;
  return (
    <g transform={tf(p)} opacity={p.opacity ?? 1}>
      {full ? (
        <g>
          <Paper d={rough([[-150, 40], [150, 40], [140, 300], [118, 450], [30, 452], [8, 160], [-8, 160], [-30, 452], [-118, 450], [-140, 300]], 51, 1.4)} fill={C.black2} />
          <Paper d={rough([[-128, 440], [-24, 440], [-18, 480], [-140, 484]], 52, 1)} fill={C.cream} edge={0.2} />
          <Paper d={rough([[24, 440], [128, 440], [140, 484], [18, 480]], 53, 1)} fill={C.cream} edge={0.2} />
        </g>
      ) : null}
      <Paper d={rough([[-150, -205], [-262, -160], [-305, -70], [-318, 70], [318, 70], [305, -70], [262, -160], [150, -205], [0, -190]], 57, 2.2, 22)} fill="url(#camo)" edge={0.16} />
      {[-110, -40, 28].map((y, i) => (
        <path key={i} d={`M-300 ${y} Q 0 ${y + 26} 300 ${y}`} stroke="#000" strokeOpacity={0.28} strokeWidth={4} fill="none" />
      ))}
      <g transform={`rotate(${look * 8} 0 -300)`}>
        <Paper d={smooth([[-125, -290], [-120, -420], [-70, -494], [0, -506], [70, -494], [120, -420], [125, -290], [150, -200], [0, -182], [-150, -200]])} fill={C.black} edge={0.14} />
        <path d="M0 -500 Q 8 -380 0 -200" stroke="#2c2c33" strokeWidth={5} fill="none" />
      </g>
    </g>
  );
};

/* ======================= MOREN ======================= */
const HAIR = "#1d1513";
const CARDI = "#9c6f78"; // støvet rosa cardigan
const CARDI2 = "#7c5560";

/** Moren ligger krøllet sammen i sengen (set fra siden, hoved mod venstre). sob 0..1 ryster skuldrene. */
export const MotherLying: React.FC<G & { sob?: number; t?: number }> = (p) => {
  const sh = (p.sob ?? 0) * Math.sin((p.t ?? 0) * 18) * 3;
  return (
    <g transform={tf(p)} opacity={p.opacity ?? 1}>
      {/* hår spredt på puden */}
      <Paper d={smooth([[-250, -40], [-215, -92], [-150, -100], [-112, -62], [-122, -10], [-190, 6], [-240, -6]])} fill={HAIR} edge={0.08} />
      {/* ansigt i profil (vendt opad-venstre), lukkede øjne */}
      <g transform={`translate(0 ${sh})`}>
        <Paper d={smooth([[-196, -54], [-168, -82], [-136, -78], [-120, -50], [-124, -22], [-150, -4], [-182, -10], [-202, -30]])} fill={C.skin} edge={0.12} />
        <path d="M-176 -50 Q -166 -44 -156 -50" stroke="#3a2620" strokeWidth={3} fill="none" />
        <path d="M-178 -62 Q -166 -68 -154 -62" stroke={HAIR} strokeWidth={3} fill="none" />
        <path d="M-204 -32 L-210 -26 L-200 -22" stroke={C.skin2} strokeWidth={3} fill="none" />
        <path d="M-196 -12 Q -188 -8 -182 -12" stroke="#7a3b35" strokeWidth={3} fill="none" />
        {/* hånd ved ansigtet */}
        <Paper d={smooth([[-150, -6], [-120, -14], [-96, 2], [-106, 18], [-140, 16]])} fill={C.skin} edge={0.1} />
      </g>
      {/* dyne over kroppen (knæ trukket op) */}
      <Paper d={rough([[-130, -40], [-60, -70], [40, -88], [150, -112], [250, -90], [300, -30], [305, 40], [-140, 44]], 61, 2, 20)} fill={C.cream} edge={0.2} />
      <path d="M-60 -60 Q 40 -40 150 -100 M-20 10 Q 100 -20 250 -70" stroke="#000" strokeOpacity={0.12} strokeWidth={5} fill="none" />
      {/* skulder med cardigan der titter frem */}
      <g transform={`translate(0 ${sh})`}>
        <Paper d={smooth([[-124, -30], [-90, -66], [-50, -64], [-40, -30], [-70, -6]])} fill={CARDI} edge={0.1} />
      </g>
    </g>
  );
};

/** Moren sidder forfra med foldede hænder (bøn). look: 0 ned, 1 op mod lyset. */
export const MotherPray: React.FC<G & { look?: number; dim?: number }> = (p) => {
  const lk = p.look ?? 0;
  return (
    <g transform={tf(p)} opacity={p.opacity ?? 1}>
      {/* hår (knold) bag hovedet */}
      <Paper d={smooth([[-82, -300], [-78, -380], [-30, -420], [30, -420], [78, -380], [82, -300], [60, -262], [-60, -262]])} fill={HAIR} />
      <circle cx={0} cy={-430} r={34} fill={HAIR} />
      {/* krop: cardigan */}
      <Paper d={rough([[-60, -232], [-150, -200], [-190, -80], [-200, 120], [200, 120], [190, -80], [150, -200], [60, -232]], 71, 1.8)} fill={CARDI} edge={0.12} />
      <path d="M-60 -230 L-14 -40 L-14 120 M60 -230 L14 -40 L14 120" stroke={CARDI2} strokeWidth={6} fill="none" />
      <Paper d={rough([[-60, -232], [-14, -40], [14, -40], [60, -232], [0, -214]], 72, 1)} fill={C.cream2} />
      {/* hals + ansigt */}
      <Paper d={rough([[-26, -262], [26, -262], [30, -224], [-30, -224]], 73, 1)} fill={C.skin2} />
      <g transform={`translate(0 ${-lk * 10})`}>
        <Paper d={smooth([[-62, -320], [-56, -372], [-30, -398], [30, -398], [56, -372], [62, -320], [44, -276], [0, -258], [-44, -276]])} fill={C.skin} edge={0.12} />
        {/* lukkede/åbne øjne */}
        {lk < 0.5 ? (
          <g stroke="#3a2620" strokeWidth={3} fill="none">
            <path d="M-38 -330 Q -26 -322 -14 -330" />
            <path d="M14 -330 Q 26 -322 38 -330" />
          </g>
        ) : (
          <g>
            <ellipse cx={-26} cy={-334} rx={9} ry={6} fill="#f6efe3" />
            <ellipse cx={26} cy={-334} rx={9} ry={6} fill="#f6efe3" />
            <circle cx={-26} cy={-337} r={4.5} fill="#2a1a14" />
            <circle cx={26} cy={-337} r={4.5} fill="#2a1a14" />
          </g>
        )}
        <path d="M-42 -350 Q -26 -358 -12 -350 M12 -350 Q 26 -358 42 -350" stroke={HAIR} strokeWidth={4} fill="none" />
        <path d="M0 -330 L-6 -304 L4 -300" stroke={C.skin2} strokeWidth={3} fill="none" />
        <path d="M-14 -284 Q 0 -280 14 -284" stroke="#7a3b35" strokeWidth={4} fill="none" />
        {/* hår-pandehår */}
        <Paper d={smooth([[-64, -340], [-58, -390], [-20, -408], [30, -404], [60, -380], [64, -344], [40, -378], [-10, -386], [-44, -372]])} fill={HAIR} />
      </g>
      {/* foldede hænder */}
      <Paper d={smooth([[-40, -60], [-20, -150], [0, -170], [20, -150], [40, -60], [0, -40]])} fill={C.skin} edge={0.14} />
      <path d="M0 -168 L0 -50" stroke={C.skin2} strokeWidth={3} />
      <Paper d={smooth([[-120, -150], [-60, -70], [-30, -60], [-40, -40], [-90, -60], [-150, -120]])} fill={CARDI} />
      <Paper d={smooth([[120, -150], [60, -70], [30, -60], [40, -40], [90, -60], [150, -120]])} fill={CARDI} />
    </g>
  );
};

/** Moren bagfra ved vinduet (silhuet med knold). fade 0..1 = hun bliver gennemsigtig. */
export const MotherBack: React.FC<G & { fade?: number }> = (p) => (
  <g transform={tf(p)} opacity={(p.opacity ?? 1) * (1 - (p.fade ?? 0) * 0.85)}>
    <Paper d={rough([[-62, -250], [-150, -210], [-182, -80], [-190, 200], [-150, 470], [150, 470], [190, 200], [182, -80], [150, -210], [62, -250]], 81, 2)} fill={CARDI2} edge={0.12} />
    <Paper d={rough([[-30, -290], [30, -290], [32, -240], [-32, -240]], 82, 1)} fill={C.skin2} />
    <Paper d={smooth([[-70, -320], [-66, -400], [-24, -436], [24, -436], [66, -400], [70, -320], [50, -280], [-50, -280]])} fill={HAIR} edge={0.08} />
    <circle cx={0} cy={-418} r={42} fill={HAIR} />
    <path d="M-40 -420 Q 0 -440 40 -420" stroke="#3a2a26" strokeWidth={3} fill="none" />
  </g>
);

/** Moren forfra, stående med armene ud (skærmer børnene). */
export const MotherShield: React.FC<G & { arms?: number }> = (p) => {
  const a = p.arms ?? 1;
  return (
    <g transform={tf(p)} opacity={p.opacity ?? 1}>
      <Paper d={smooth([[-82, -300], [-78, -380], [-30, -420], [30, -420], [78, -380], [82, -300], [60, -262], [-60, -262]])} fill={HAIR} />
      <circle cx={0} cy={-430} r={34} fill={HAIR} />
      {/* arme */}
      <Paper d={rough([[-140, -200], [-140 - 160 * a, -160 + 40 * a], [-150 - 170 * a, -120 + 40 * a], [-130, -130]], 91, 1.4)} fill={CARDI} />
      <Paper d={rough([[140, -200], [140 + 160 * a, -160 + 40 * a], [150 + 170 * a, -120 + 40 * a], [130, -130]], 92, 1.4)} fill={CARDI} />
      <circle cx={-150 - 172 * a} cy={-138 + 40 * a} r={20} fill={C.skin} />
      <circle cx={150 + 172 * a} cy={-138 + 40 * a} r={20} fill={C.skin} />
      <Paper d={rough([[-60, -232], [-150, -200], [-180, -60], [-200, 470], [200, 470], [180, -60], [150, -200], [60, -232]], 93, 1.8)} fill={CARDI} edge={0.12} />
      <Paper d={rough([[-60, -232], [-14, -40], [14, -40], [60, -232], [0, -214]], 94, 1)} fill={C.cream2} />
      <Paper d={rough([[-26, -262], [26, -262], [30, -224], [-30, -224]], 95, 1)} fill={C.skin2} />
      <Paper d={smooth([[-62, -320], [-56, -372], [-30, -398], [30, -398], [56, -372], [62, -320], [44, -276], [0, -258], [-44, -276]])} fill={C.skin} edge={0.12} />
      <ellipse cx={-26} cy={-334} rx={9} ry={6} fill="#f6efe3" />
      <ellipse cx={26} cy={-334} rx={9} ry={6} fill="#f6efe3" />
      <circle cx={-26} cy={-334} r={4.5} fill="#2a1a14" />
      <circle cx={26} cy={-334} r={4.5} fill="#2a1a14" />
      <path d="M-42 -352 Q -26 -346 -12 -350 M12 -350 Q 26 -346 42 -352" stroke={HAIR} strokeWidth={5} fill="none" />
      <path d="M0 -330 L-6 -304 L4 -300" stroke={C.skin2} strokeWidth={3} fill="none" />
      <path d="M-16 -282 L16 -282" stroke="#7a3b35" strokeWidth={4} />
      <Paper d={smooth([[-64, -340], [-58, -390], [-20, -408], [30, -404], [60, -380], [64, -344], [40, -378], [-10, -386], [-44, -372]])} fill={HAIR} />
    </g>
  );
};

/* ======================= BØRN ======================= */
/** Barn bagfra, siddende på gulvet. hood = mørk hættetrøje (lille D1MA). */
export const KidBack: React.FC<G & { hood?: boolean; hair?: string }> = (p) => (
  <g transform={tf(p)} opacity={p.opacity ?? 1}>
    <Paper d={rough([[-70, -110], [-96, -60], [-110, 30], [110, 30], [96, -60], [70, -110], [0, -124]], 101 + (p.hood ? 1 : 0), 1.4)} fill={p.hood ? C.black2 : "#5f7fa8"} edge={0.12} />
    {p.hood ? <Paper d={smooth([[-56, -112], [-40, -140], [40, -140], [56, -112], [0, -100]])} fill={C.black} /> : null}
    <circle cx={0} cy={-170} r={52} fill={p.hair ?? HAIR} />
    <path d="M-30 -200 Q 0 -215 30 -200" stroke="#3a2a26" strokeWidth={3} fill="none" />
  </g>
);

/** Barn forfra (stående), lille. scared = store øjne. */
export const KidFront: React.FC<G & { hood?: boolean; shirt?: string }> = (p) => (
  <g transform={tf(p)} opacity={p.opacity ?? 1}>
    <Paper d={rough([[-40, 20], [40, 20], [36, 150], [6, 150], [0, 60], [-6, 150], [-36, 150]], 111, 1)} fill={C.black2} />
    <Paper d={rough([[-56, -110], [-80, -70], [-86, 30], [86, 30], [80, -70], [56, -110], [0, -120]], 112, 1.2)} fill={p.hood ? C.black2 : (p.shirt ?? "#5f7fa8")} edge={0.12} />
    <circle cx={0} cy={-164} r={48} fill={C.skin} />
    <Paper d={smooth([[-50, -170], [-46, -206], [0, -222], [46, -206], [50, -170], [30, -196], [-20, -198]])} fill={HAIR} />
    <circle cx={-16} cy={-162} r={5} fill="#2a1a14" />
    <circle cx={16} cy={-162} r={5} fill="#2a1a14" />
    <path d="M-8 -138 Q 0 -142 8 -138" stroke="#7a3b35" strokeWidth={3} fill="none" />
  </g>
);

/* ======================= MANDEN ======================= */
/** Manden i profil (vendt mod højre), med flaske. blank 0..1 = ansigtet udviskes til blankt papir. */
export const ManProfile: React.FC<G & { blank?: number; bottle?: number }> = (p) => {
  const bl = p.blank ?? 0;
  return (
    <g transform={tf(p)} opacity={p.opacity ?? 1}>
      <Paper d={rough([[-60, -230], [-170, -190], [-200, -40], [-210, 470], [150, 470], [140, -40], [110, -190], [40, -232]], 121, 2)} fill="#3b3f48" edge={0.1} />
      <Paper d={rough([[-26, -262], [30, -262], [34, -224], [-30, -224]], 122, 1)} fill={C.skin2} />
      {/* hoved i profil */}
      <Paper d={smooth([[-60, -330], [-50, -392], [0, -414], [50, -398], [70, -360], [86, -332], [72, -318], [76, -296], [60, -270], [20, -252], [-40, -262]])} fill={C.skin} edge={0.12} />
      <Paper d={smooth([[-64, -330], [-58, -392], [-10, -420], [46, -406], [62, -380], [20, -384], [-20, -368], [-34, -330]])} fill={HAIR} />
      {/* skæg-stubbe */}
      <path d={smooth([[-30, -290], [20, -256], [60, -270], [74, -296], [50, -290], [10, -280]])} fill="#2a1d1a" opacity={0.5} />
      <circle cx={44} cy={-352} r={5} fill="#2a1a14" />
      <path d="M30 -368 L58 -366" stroke={HAIR} strokeWidth={4} />
      {/* udviskning: blankt papir dækker ansigtet */}
      {bl > 0 ? <path d={smooth([[-60, -330], [-50, -392], [0, -414], [50, -398], [70, -360], [86, -332], [72, -318], [76, -296], [60, -270], [20, -252], [-40, -262]])} fill={C.cream} opacity={bl} /> : null}
      {/* arm + flaske */}
      <Paper d={rough([[60, -170], [150, -110], [200, -170], [214, -150], [160, -60], [70, -100]], 123, 1.4)} fill="#323640" />
      {(p.bottle ?? 1) > 0 ? (
        <g transform="translate(206 -200) rotate(-35)">
          <Paper d={rough([[-18, 0], [18, 0], [18, -80], [8, -100], [8, -130], [-8, -130], [-8, -100], [-18, -80]], 124, 0.8, 10)} fill="#2f5a3c" edge={0.35} />
          <rect x={-18} y={-60} width={36} height={30} fill={C.cream2} />
        </g>
      ) : null}
      <circle cx={204} cy={-162} r={20} fill={C.skin} />
    </g>
  );
};

/** Profil-silhuetter til skyggeteater (bag gardin). */
export const SilWoman: React.FC<G> = (p) => (
  <g transform={tf(p)} opacity={p.opacity ?? 1}>
    <path d={smooth([[-40, -300], [-36, -360], [0, -388], [40, -370], [52, -336], [66, -314], [54, -300], [58, -280], [40, -262], [40, -230], [120, -190], [140, 0], [-130, 0], [-110, -190], [-30, -232], [-40, -260], [-60, -280], [-78, -320], [-80, -360], [-60, -380]])} fill="#000" />
    <circle cx={-70} cy={-350} r={30} fill="#000" />
  </g>
);
export const SilMan: React.FC<G & { arm?: number }> = (p) => (
  <g transform={tf(p)} opacity={p.opacity ?? 1}>
    <path d={smooth([[-50, -310], [-46, -380], [0, -404], [46, -390], [62, -352], [78, -330], [64, -316], [66, -294], [46, -270], [44, -240], [140, -200], [160, 0], [-140, 0], [-130, -200], [-40, -240], [-50, -270]])} fill="#000" />
    <path d={`M120 -180 L${200 + (p.arm ?? 0) * 40} ${-230 - (p.arm ?? 0) * 60}`} stroke="#000" strokeWidth={40} strokeLinecap="round" />
  </g>
);

/* ======================= TING ======================= */
export const Moon: React.FC<{ x: number; y: number; r: number; sun?: number }> = ({ x, y, r, sun = 0 }) => (
  <g>
    <ellipse cx={x} cy={y} rx={r * 3.2} ry={r * 3.2} fill={sun > 0.5 ? "url(#glowSun)" : "url(#glowMoon)"} style={{ mixBlendMode: "screen" }} />
    <Paper d={rough(circle(x, y, r, r, 36), 131, 1.2, 12)} fill={sun > 0 ? `rgb(${Math.round(240 + 15 * sun)},${Math.round(232 - 40 * sun)},${Math.round(212 - 120 * sun)})` : "#efe9da"} edge={0.3} />
    {sun < 0.5 ? (
      <g opacity={1 - sun * 2}>
        <circle cx={x - r * 0.3} cy={y - r * 0.2} r={r * 0.16} fill="#d9d1bd" />
        <circle cx={x + r * 0.25} cy={y + r * 0.3} r={r * 0.11} fill="#d9d1bd" />
      </g>
    ) : null}
  </g>
);

export const Lamp: React.FC<{ x: number; y: number; s?: number; on?: number }> = ({ x, y, s = 1, on = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={30} rx={260} ry={220} fill="url(#glowLamp)" opacity={on * 0.9} style={{ mixBlendMode: "screen" }} />
    <path d="M0 -400 L0 -60" stroke="#111" strokeWidth={4} />
    <Paper d={rough([[-70, 0], [-40, -70], [40, -70], [70, 0]], 141, 1)} fill={on > 0.5 ? C.lamp : C.cream2} edge={0.3} />
  </g>
);

export { rect };
