import React from "react";

/**
 * Åben hånd, håndfladen opad, set skråt oppefra – fingrene peger op i billedet, håndleddet nederst.
 * (x,y) = midt i håndfladen. s = skala (håndflade ≈ 340 px bred ved s=1). cup 0..1 = fingrene krummer lidt.
 */
export const OpenHand: React.FC<{ x: number; y: number; s?: number; id: string; cup?: number; rim?: string; sleeve?: string }> = ({
  x, y, s = 1, id, cup = 0, rim = "#ffb3d1", sleeve = "#141018",
}) => {
  const fingers = [
    { x: -118, l: 215, w: 66, a: -13 },
    { x: -40, l: 250, w: 72, a: -4 },
    { x: 40, l: 232, w: 70, a: 5 },
    { x: 112, l: 175, w: 60, a: 15 },
  ];
  const finger = (l: number, w: number) => {
    const h = w / 2;
    const L = l * (1 - cup * 0.25);
    return `M ${-h},90 C ${-h},${-L * 0.5} ${-h * 0.92},${-L + h} ${-h * 0.6},${-L + h * 0.4} C ${-h * 0.3},${-L - h * 0.2} ${h * 0.3},${-L - h * 0.2} ${h * 0.6},${-L + h * 0.4} C ${h * 0.92},${-L + h} ${h},${-L * 0.5} ${h},90 Z`;
  };
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <defs>
        <radialGradient id={id + "pg"} cx="0.5" cy="0.45" r="0.65">
          <stop offset="0" stopColor="#f2a3b4" />
          <stop offset="0.6" stopColor="#c86e88" />
          <stop offset="1" stopColor="#6a2a4a" />
        </radialGradient>
        <linearGradient id={id + "fg"} x1="0" y1="1" x2="0" y2="0">
          <stop offset="0" stopColor="#d27a92" stopOpacity="0" />
          <stop offset="0.2" stopColor="#d27a92" />
          <stop offset="0.75" stopColor="#e898aa" />
          <stop offset="1" stopColor="#ffc4cf" />
        </linearGradient>
        <linearGradient id={id + "sl"} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#000" />
          <stop offset="0.5" stopColor={sleeve} />
          <stop offset="0.85" stopColor="#3a2a48" />
          <stop offset="1" stopColor="#000" />
        </linearGradient>
      </defs>
      {/* ærme + håndled */}
      <path d="M -150,230 C -140,320 -150,420 -170,700 L 170,700 C 150,420 140,320 150,230 Z" fill="#8a3e5e" />
      <path d="M -230,420 C -200,400 200,400 230,420 L 260,900 L -260,900 Z" fill={`url(#${id}sl)`} />
      <path d="M -230,420 C -200,400 200,400 230,420" stroke={rim} strokeWidth={4} fill="none" opacity={0.5} />
      {/* håndflade */}
      <path d="M -170,-120 C -165,-160 -140,-172 -110,-172 C -40,-182 40,-182 110,-172 C 140,-170 168,-160 165,-120 C 185,-10 175,150 140,250 C 60,290 -60,290 -140,250 C -175,150 -188,-10 -170,-120 Z" fill={`url(#${id}pg)`} />
      {/* fingre (bagest først) – baserne toner ind i håndfladen */}
      {fingers.map((f, i) => (
        <g key={i} transform={`translate(${f.x},${-150 + Math.abs(f.x) * 0.15}) rotate(${f.a})`}>
          <path d={finger(f.l, f.w)} fill={`url(#${id}fg)`} />
          {/* led-folder */}
          {[0.42, 0.72].map((k, j) => (
            <path key={j} d={`M ${-f.w * 0.32},${-f.l * k * (1 - cup * 0.25)} q ${f.w * 0.32},${8} ${f.w * 0.64},0`} stroke="#7a2e4a" strokeWidth={4} fill="none" opacity={0.45} strokeLinecap="round" />
          ))}
          <path d={`M ${f.w * 0.42},10 C ${f.w * 0.48},${-f.l * 0.5} ${f.w * 0.4},${-f.l * 0.8} ${f.w * 0.2},${-f.l * 0.92}`} stroke={rim} strokeWidth={4} fill="none" opacity={0.55} strokeLinecap="round" />
        </g>
      ))}
      {/* tommelfinger */}
      <g transform="translate(-150,90) rotate(-50)">
        <path d={finger(190, 80)} fill={`url(#${id}fg)`} />
        <path d="M -26,-110 q 26,8 52,0" stroke="#7a2e4a" strokeWidth={4} fill="none" opacity={0.45} strokeLinecap="round" />
      </g>
      <ellipse cx={-110} cy={120} rx={70} ry={110} fill="#e898aa" opacity={0.55} filter="url(#b8)" />
      {[-118, -40, 40, 112].map((fx, i) => (
        <ellipse key={i} cx={fx} cy={-128 + Math.abs(fx) * 0.15} rx={34} ry={22} fill="#f6b0c0" opacity={0.45} filter="url(#b8)" />
      ))}
      {/* håndfladelinjer */}
      <path d="M -160,-70 C -60,-40 60,-60 165,-110" stroke="#6a2440" strokeWidth={5} fill="none" opacity={0.4} strokeLinecap="round" />
      <path d="M -165,-20 C -80,10 20,0 90,-40" stroke="#6a2440" strokeWidth={4} fill="none" opacity={0.35} strokeLinecap="round" />
      <path d="M -60,-130 C -110,-20 -100,120 -40,240" stroke="#6a2440" strokeWidth={5} fill="none" opacity={0.4} strokeLinecap="round" />
      <ellipse cx={20} cy={20} rx={110} ry={90} fill="#5a1a3a" opacity={0.22} filter="url(#b14)" />
      <path d="M 165,-120 C 185,-10 175,150 140,250" stroke={rim} strokeWidth={5} fill="none" opacity={0.6} />
    </g>
  );
};

/** Bilnøgle: sort fjernbetjening med tre knapper (ingen mærker), ring og nøgleblad. (x,y) = ringens centrum. */
export const CarKey: React.FC<{ x: number; y: number; s?: number; rot?: number; led?: number; id: string }> = ({ x, y, s = 1, rot = 0, led = 0, id }) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`}>
    <defs>
      <linearGradient id={id + "fob"} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#0a080e" />
        <stop offset="0.3" stopColor="#3a3448" />
        <stop offset="0.55" stopColor="#15121c" />
        <stop offset="1" stopColor="#050408" />
      </linearGradient>
      <linearGradient id={id + "met"} x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#fff" />
        <stop offset="0.4" stopColor="#b9a8c8" />
        <stop offset="0.7" stopColor="#ff9fc8" />
        <stop offset="1" stopColor="#3a3150" />
      </linearGradient>
    </defs>
    <circle cx={0} cy={0} r={46} fill="none" stroke={`url(#${id}met)`} strokeWidth={10} />
    {/* fjernbetjening */}
    <g transform="translate(0,60)">
      <rect x={-56} y={0} width={112} height={180} rx={44} fill={`url(#${id}fob)`} />
      <rect x={-56} y={0} width={112} height={180} rx={44} fill="none" stroke="#ff9fc8" strokeWidth={3} opacity={0.5} />
      <rect x={-12} y={-12} width={24} height={20} rx={4} fill={`url(#${id}met)`} />
      {[44, 92, 140].map((yy, i) => (
        <g key={i}>
          <circle cx={0} cy={yy} r={17} fill="#24202e" stroke="#4a4458" strokeWidth={2} />
          {i === 0 && <path d={`M -7,${yy + 6} v -8 a 7,7 0 0 1 14,0 v 8 z M -9,${yy + 2} h 18 v 9 h -18 z`} fill="#c8bcd8" />}
          {i === 1 && <path d={`M -7,${yy + 2} h 18 v 9 h -18 z M -7,${yy + 2} v -6 a 7,7 0 0 1 14,0`} fill="none" stroke="#c8bcd8" strokeWidth={2.5} />}
          {i === 2 && <path d={`M -10,${yy + 5} l 10,-12 l 10,12`} fill="none" stroke="#c8bcd8" strokeWidth={3} />}
        </g>
      ))}
      <circle cx={34} cy={18} r={5} fill="#ff4f8a" opacity={0.3 + led * 0.7} />
      {led > 0 && <circle cx={34} cy={18} r={26} fill="url(#rGlowP)" opacity={led} />}
      <ellipse cx={-26} cy={60} rx={8} ry={50} fill="#fff" opacity={0.18} />
    </g>
  </g>
);
