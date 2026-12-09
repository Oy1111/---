import React from "react";
import { staticFile } from "remotion";

/**
 * HENDE i profil (vender mod højre), airbrush: stort bølget hår, vipper, glossy læber, creol.
 * (x,y) = øret, s = skala (hoved ≈ 330 px ved s=1). talk 0..1 = munden åbner lidt. blink 0..1.
 */
export const HerProfile: React.FC<{ x: number; y: number; s?: number; t: number; talk?: number; blink?: number; id: string; rim?: string; hairSway?: number }> = ({
  x, y, s = 1, t, talk = 0, blink = 0, id, rim = "#ffb3d1", hairSway = 1,
}) => {
  const sw = Math.sin(t * 1.3) * 8 * hairSway;
  const sw2 = Math.sin(t * 1.7 + 1) * 10 * hairSway;
  const mo = talk * 8;
  const face = `M 30,-200 C 95,-200 128,-150 126,-92 C 125,-74 122,-60 120,-48 C 128,-30 152,-2 160,14 C 162,22 152,28 134,30
    C 138,38 142,46 138,${52 + mo * 0.2} C 134,${56 + mo * 0.3} 128,${58 + mo * 0.5} 126,${62 + mo} C 134,${66 + mo} 138,${72 + mo} 132,${82 + mo}
    C 126,${92 + mo} 116,${96 + mo} 112,${100 + mo} C 118,${112 + mo} 122,${128 + mo} 112,${140 + mo * 0.5} C 90,${156 + mo * 0.3} 52,158 30,150
    C 34,190 44,240 56,300 L -90,320 C -60,250 -50,200 -48,150 C -80,80 -70,-120 30,-200 Z`;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <defs>
        <linearGradient id={id + "skin"} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#3a1a3c" />
          <stop offset="0.45" stopColor="#7a3a5a" />
          <stop offset="0.8" stopColor="#c26a7e" />
          <stop offset="1" stopColor="#ffb0b8" />
        </linearGradient>
        <linearGradient id={id + "hair"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2a1640" />
          <stop offset="0.5" stopColor="#150b22" />
          <stop offset="1" stopColor="#0a0612" />
        </linearGradient>
        <linearGradient id={id + "lip"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ff7aa8" />
          <stop offset="0.6" stopColor="#d02a6a" />
          <stop offset="1" stopColor="#7a1040" />
        </linearGradient>
        <linearGradient id={id + "fade"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0.55" stopColor="#fff" />
          <stop offset="0.92" stopColor="#fff" stopOpacity="0" />
        </linearGradient>
        <mask id={id + "m"} maskUnits="userSpaceOnUse" x={-600} y={-400} width={1200} height={900}>
          <rect x={-600} y={-400} width={1200} height={900} fill={`url(#${id}fade)`} />
        </mask>
      </defs>
      <g mask={`url(#${id}m)`}>
        {/* hår bagved: stor bølget volumen ned ad ryggen */}
        <path
          d={`M 70,-208 C 40,-262 -90,-272 -170,-200 C -250,-130 -262,-30 ${-250 + sw * 0.5},60 C ${-240 + sw},150 ${-290 + sw},220 ${-268 + sw},300
            C ${-250 + sw2},370 ${-200 + sw2},420 ${-130 + sw2},440 C ${-150 + sw2},400 ${-120 + sw2},380 ${-90 + sw2},420 C -70,340 -40,300 -50,220
            C -60,150 -30,60 -10,-20 C 10,-110 50,-170 110,-178 C 100,-196 88,-204 70,-208 Z`}
          fill={`url(#${id}hair)`}
        />
        {/* hårlokker (lysere striber) */}
        {[0, 1, 2, 3].map((k) => (
          <path key={k} d={`M ${-60 - k * 40},${-200 + k * 20} C ${-170 - k * 25},${-110 + k * 10} ${-200 - k * 15 + sw * 0.5},${40 + k * 20} ${-190 - k * 15 + sw},${150 + k * 30} C ${-180 - k * 10 + sw2},${250 + k * 20} ${-150 + sw2},${330 + k * 15} ${-120 - k * 20 + sw2},${400 + k * 5}`}
            stroke={k % 2 ? "#ff8fc8" : "#b06ad0"} strokeWidth={5 - k * 0.6} fill="none" opacity={0.45 - k * 0.06} filter="url(#b2)" />
        ))}
        {/* ansigt + hals */}
        <path d={face} fill={`url(#${id}skin)`} />
        {/* kantlys langs profilen */}
        <path d={face} fill="none" stroke={rim} strokeWidth={7} opacity={0.75} filter="url(#b4)" />
        <path d={face} fill="none" stroke="#fff" strokeWidth={1.6} opacity={0.35} />
        {/* blød skygge under kæben / kindben-glød */}
        <ellipse cx={60} cy={160} rx={60} ry={22} fill="#1a0a20" opacity={0.6} filter="url(#b8)" />
        <ellipse cx={84} cy={-10} rx={34} ry={22} fill="#ff8fb0" opacity={0.35} filter="url(#b8)" />
        {/* øje: mandelform i profil + lange vipper */}
        <g transform="translate(96,-50) scale(1.3)">
          <path d={`M -16,0 Q 0,${-9 * (1 - blink)} 16,-2 Q 2,${6 * (1 - blink)} -16,0 Z`} fill="#fff1f4" opacity={0.85 * (1 - blink)} />
          <circle cx={6} cy={-1} r={4.5 * (1 - blink)} fill="#2a1020" />
          <path d={`M -18,0 Q 0,${-11 + 11 * blink} 18,-3`} stroke="#120610" strokeWidth={3.5} fill="none" strokeLinecap="round" />
          {[0, 1, 2, 3, 4].map((k) => (
            <path key={k} d={`M ${-6 + k * 5},${-6 + k * 0.6 + blink * 6} q ${6 + k},${-10 - k * 1.5} ${12 + k * 2},${-12 - k}`} stroke="#120610" strokeWidth={2.2} fill="none" strokeLinecap="round" />
          ))}
          {/* bryn */}
          <path d="M -22,-30 Q 4,-42 26,-30" stroke="#1a0a18" strokeWidth={6} fill="none" strokeLinecap="round" />
        </g>
        {/* læber */}
        <path d={`M 134,30 C 140,38 142,46 138,${52 + mo * 0.2} C 132,${56 + mo * 0.3} 126,${56 + mo * 0.5} 122,${58 + mo * 0.5} L 120,40 Z`} fill={`url(#${id}lip)`} />
        <path d={`M 122,${62 + mo} C 130,${64 + mo} 138,${70 + mo} 132,${82 + mo} C 126,${88 + mo} 120,${86 + mo} 116,${84 + mo} Z`} fill={`url(#${id}lip)`} />
        <ellipse cx={130} cy={72 + mo} rx={5} ry={2.5} fill="#fff" opacity={0.85} />
        {/* hårgrænse ved panden + lok bag øret */}
        <path d={`M 70,-208 C 104,-200 120,-176 118,-150 C 96,-172 64,-176 34,-160 C 8,-120 -6,-60 ${-14 + sw * 0.4},20 C ${-24 + sw * 0.4},80 ${-30 + sw * 0.4},120 ${-36 + sw * 0.4},170 C -56,90 -50,-40 -20,-130 C 0,-180 40,-206 70,-208 Z`} fill={`url(#${id}hair)`} />
        {/* næse-glans og kind */}
        <ellipse cx={146} cy={2} rx={7} ry={4} fill="#ffd6dc" opacity={0.7} />
        <path d="M 110,-40 C 118,-20 128,-6 140,8" stroke="#ffc0c8" strokeWidth={3} fill="none" opacity={0.35} />
        {/* hårglans */}
        <path d={`M -120,-120 C -150,-40 ${-170 + sw},60 ${-160 + sw},160`} stroke="#ff9fd0" strokeWidth={6} fill="none" opacity={0.45} filter="url(#b4)" />
        <path d={`M 20,-200 C -40,-190 -90,-150 -110,-90`} stroke="#ffc0e0" strokeWidth={5} fill="none" opacity={0.55} filter="url(#b2)" />
        {/* creol */}
        <ellipse cx={4} cy={46} rx={30} ry={36} fill="none" stroke="#ffd27a" strokeWidth={5} />
        <ellipse cx={4} cy={46} rx={30} ry={36} fill="none" stroke="#fff6d6" strokeWidth={1.5} opacity={0.8} />
      </g>
    </g>
  );
};

/** Lamin som airbrush-portræt (gradient-mappet ud fra hans foto), toner ud forneden. (x,y) = hovedets centrum, h = hovedhøjde. */
export const LaminPortrait: React.FC<{ x: number; y: number; h: number; o?: number; rim?: string; id: string }> = ({ x, y, h, o = 1, rim = "#7cc4ff", id }) => {
  const sc = h / 420; // hovedet ≈ 420 px i kilden
  const w = 1085 * sc;
  const hh = 1148 * sc;
  const left = x - 535 * sc;
  const top = y - 215 * sc;
  return (
    <g opacity={o}>
      <defs>
        <filter id={id + "rim"} x="-10%" y="-10%" width="120%" height="120%" colorInterpolationFilters="sRGB">
          <feOffset in="SourceAlpha" dx={-10} dy={6} result="off" />
          <feComposite in="SourceAlpha" in2="off" operator="out" result="edge" />
          <feGaussianBlur in="edge" stdDeviation="3" result="eb" />
          <feFlood floodColor={rim} result="c" />
          <feComposite in="c" in2="eb" operator="in" result="rimc" />
          <feGaussianBlur in="rimc" stdDeviation="14" result="glow" />
          <feMerge>
            <feMergeNode in="SourceGraphic" />
            <feMergeNode in="glow" />
            <feMergeNode in="rimc" />
          </feMerge>
        </filter>
      </defs>
      <circle cx={x} cy={y + h * 0.3} r={h * 1.25} fill="url(#rGlowB)" opacity={0.55} />
      <image href={staticFile("ab/lamin_ab.png")} x={left} y={top} width={w} height={hh} filter={`url(#${id}rim)`} preserveAspectRatio="none" />
    </g>
  );
};

/** Airbrush-hjerte (fyldt, gradient, glød). (x,y) = centrum, s = bredde. */
export const Heart: React.FC<{ x: number; y: number; s: number; o?: number; c0?: string; c1?: string; id: string; rot?: number; outline?: boolean }> = ({
  x, y, s, o = 1, c0 = "#ffd0e6", c1 = "#d8407f", id, rot = 0, outline,
}) => {
  const d = "M 0,0.32 C -0.5,-0.05 -0.55,-0.42 -0.27,-0.48 C -0.1,-0.51 0,-0.38 0,-0.3 C 0,-0.38 0.1,-0.51 0.27,-0.48 C 0.55,-0.42 0.5,-0.05 0,0.32 Z";
  return (
    <g opacity={o}>
      {!outline && <circle cx={x} cy={y} r={s * 0.75} fill="url(#rGlowP)" opacity={0.7} />}
    <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`}>
      <defs>
        <radialGradient id={id + "hg"} cx="0.35" cy="0.3" r="0.8">
          <stop offset="0" stopColor={c0} />
          <stop offset="1" stopColor={c1} />
        </radialGradient>
      </defs>
      {outline ? (
        <path d={d} fill="none" stroke={`url(#${id}hg)`} strokeWidth={0.035} />
      ) : (
        <>
          <path d={d} fill={c1} opacity={0.35} transform="scale(1.12)" />
          <path d={d} fill={`url(#${id}hg)`} />
          <ellipse cx={-0.2} cy={-0.32} rx={0.09} ry={0.05} fill="#fff" opacity={0.85} transform="rotate(-30 -0.2 -0.32)" />
        </>
      )}
    </g>
    </g>
  );
};
