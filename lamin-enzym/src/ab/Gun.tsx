import React from "react";

/** Airbrush-pistol (krom, pink farvekop, slange). Spidsen (dysen) ligger i (0,0), peger mod +x. */
export const AirbrushGun: React.FC<{ x: number; y: number; rot: number; s?: number; spray?: number; t: number }> = ({ x, y, rot, s = 1, spray = 0, t }) => (
  <g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`}>
    <defs>
      <linearGradient id="gunChrome" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#3a3150" />
        <stop offset="0.18" stopColor="#f7eefa" />
        <stop offset="0.32" stopColor="#b9a8c8" />
        <stop offset="0.55" stopColor="#4b3c5e" />
        <stop offset="0.78" stopColor="#ff9fc8" />
        <stop offset="1" stopColor="#2a2038" />
      </linearGradient>
      <linearGradient id="gunPaint" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#ffd0e6" />
        <stop offset="0.5" stopColor="#ff5fa2" />
        <stop offset="1" stopColor="#8f1f5c" />
      </linearGradient>
      <radialGradient id="mist" cx="0" cy="0.5" r="1">
        <stop offset="0" stopColor="#fff" stopOpacity="0.9" />
        <stop offset="1" stopColor="#ffc6e0" stopOpacity="0" />
      </radialGradient>
    </defs>
    {/* sprøjtekegle */}
    {spray > 0 && (
      <g opacity={spray} style={{ mixBlendMode: "screen" }}>
        <path d="M 6,0 L 520,-150 Q 600,0 520,150 Z" fill="url(#mist)" filter="url(#b14)" opacity={0.55} />
        {Array.from({ length: 26 }).map((_, i) => {
          const a = ((i * 37) % 26) / 26 - 0.5;
          const d = ((t * 900 + i * 53) % 480) + 20;
          return <circle key={i} cx={d} cy={a * d * 0.55} r={1.5 + (i % 3)} fill="#fff" opacity={0.6 * (1 - d / 500)} />;
        })}
      </g>
    )}
    {/* slange */}
    <path d="M -440,-6 C -620,-20 -700,120 -900,160" stroke="#1d1530" strokeWidth={22} fill="none" strokeLinecap="round" />
    <path d="M -440,-6 C -620,-20 -700,120 -900,160" stroke="#5a4a74" strokeWidth={6} fill="none" opacity={0.6} transform="translate(0,-6)" />
    {/* krop */}
    <path d="M 0,0 L 70,-14 L 70,14 Z" transform="scale(-1,1)" fill="url(#gunChrome)" />
    <rect x={-380} y={-24} width={310} height={48} rx={22} fill="url(#gunChrome)" />
    <rect x={-445} y={-16} width={70} height={32} rx={10} fill="url(#gunChrome)" />
    <path d="M -70,-24 L 0,-3 L 0,3 L -70,24 Z" fill="url(#gunChrome)" />
    {/* aftrækker-knap */}
    <rect x={-250} y={-46} width={26} height={26} rx={8} fill="url(#gunChrome)" />
    {/* farvekop */}
    <g transform="translate(-170,-24)">
      <path d="M -36,-70 L 36,-70 L 26,0 L -26,0 Z" fill="url(#gunChrome)" />
      <ellipse cx={0} cy={-70} rx={36} ry={10} fill="url(#gunPaint)" />
      <ellipse cx={-10} cy={-72} rx={12} ry={3} fill="#fff" opacity={0.7} />
    </g>
    {/* glans */}
    <rect x={-370} y={-15} width={290} height={5} rx={2} fill="#fff" opacity={0.65} />
  </g>
);
