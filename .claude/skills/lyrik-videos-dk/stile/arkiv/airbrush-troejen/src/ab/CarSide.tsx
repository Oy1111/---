import React from "react";
import { Smoke } from "./parts";

/** Sort SUV set fra siden (front mod højre, ingen mærker). (x,y) = midt mellem hjulene ved jorden, w = længde. smoke 0..1 = kabinen fuld af sky. */
export const SuvSide: React.FC<{ x: number; y: number; w: number; t: number; id: string; smoke?: number; wheel?: number }> = ({ x, y, w, t, id, smoke = 0, wheel = 0 }) => {
  const s = w / 920;
  const body = "M -452,-60 L -390,-60 A 100 100 0 0 1 -190,-60 L 190,-60 A 100 100 0 0 1 390,-60 L 452,-60 C 464,-90 464,-130 452,-160 L 336,-186 C 292,-240 250,-290 186,-306 L -382,-306 C -428,-300 -452,-262 -460,-200 Z";
  const win = "M -404,-292 L 174,-294 C 214,-282 252,-242 288,-196 L -410,-196 Z";
  return (
    <g transform={`translate(${x},${y}) scale(${s},${s * 1.14})`}>
      <defs>
        <linearGradient id={id + "b"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a3150" />
          <stop offset="0.25" stopColor="#14101c" />
          <stop offset="0.5" stopColor="#ff8fc8" stopOpacity="0.55" />
          <stop offset="0.56" stopColor="#1a1424" />
          <stop offset="1" stopColor="#07050a" />
        </linearGradient>
        <linearGradient id={id + "w"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2a2040" />
          <stop offset="1" stopColor="#0a0812" />
        </linearGradient>
        <clipPath id={id + "wc"}>
          <path d={win} />
        </clipPath>
      </defs>
      <ellipse cx={0} cy={2} rx={500} ry={20} fill="#000" opacity={0.6} filter="url(#b8)" />
      <path d={body} fill={`url(#${id}b)`} />
      <path d={win} fill={`url(#${id}w)`} />
      {/* kabinen fuld af sky */}
      {smoke > 0 && (
        <g clipPath={`url(#${id}wc)`}>
          <rect x={-420} y={-300} width={720} height={120} fill="#d8c8f0" opacity={0.75 * smoke} />
          {[-320, -120, 80, 240].map((sx, i) => (
            <Smoke key={i} n={i % 2 ? "smoke0" : "smokeP"} x={sx + Math.sin(t * 1.5 + i) * 30} y={-240} s={300} o={smoke} rot={t * 30 + i * 70} />
          ))}
        </g>
      )}
      {/* stolper */}
      <path d="M -72,-296 L -50,-296 L -46,-196 L -70,-196 Z" fill="#07050a" />
      <path d="M -318,-298 L -286,-298 L -296,-196 L -330,-196 Z" fill="#07050a" />
      <path d={win} fill="none" stroke="#c8bcd8" strokeWidth={5} opacity={0.6} />
      {/* refleks i ruden */}
      <path d="M -260,-292 L -200,-292 L -250,-196 L -310,-196 Z" fill="#fff" opacity={0.08} />
      {/* dørlinjer + håndtag */}
      <path d="M -60,-196 L -54,-70 M 186,-196 C 200,-150 200,-100 190,-70 M -300,-196 L -300,-120" stroke="#000" strokeWidth={4} fill="none" opacity={0.7} />
      <rect x={-20} y={-176} width={46} height={10} rx={5} fill="#c8bcd8" opacity={0.7} />
      <rect x={-270} y={-176} width={46} height={10} rx={5} fill="#c8bcd8" opacity={0.7} />
      <path d="M -452,-120 L 450,-120" stroke="#c8bcd8" strokeWidth={3} opacity={0.35} />
      {/* lygter */}
      <path d="M 430,-168 L 458,-158 L 458,-136 L 424,-142 Z" fill="#e8f4ff" />
      <ellipse cx={520} cy={-150} rx={120} ry={30} fill="url(#rGlowW)" opacity={0.7} />
      <path d="M -458,-210 L -440,-212 L -436,-160 L -456,-158 Z" fill="#ff2a4a" />
      <ellipse cx={-470} cy={-185} rx={60} ry={40} fill="url(#rGlowR)" opacity={0.8} />
      {/* hjul */}
      {[-290, 290].map((wx) => (
        <g key={wx} transform={`translate(${wx},-74) scale(1,${1 / 1.14})`}>
          <circle r={84} fill="#08060c" />
          <circle r={56} fill="#3a3448" />
          <g transform={`rotate(${wheel})`}>
            {Array.from({ length: 5 }).map((_, i) => (
              <rect key={i} x={-6} y={-54} width={12} height={54} fill="#c8bcd8" transform={`rotate(${i * 72})`} />
            ))}
          </g>
          <circle r={12} fill="#c8bcd8" />
          <circle r={56} fill="none" stroke="#ff8fc8" strokeWidth={3} opacity={0.5} />
        </g>
      ))}
      {/* kantlys */}
      <path d="M -382,-306 L 186,-306" stroke="#ffb3d1" strokeWidth={4} opacity={0.6} />
    </g>
  );
};
