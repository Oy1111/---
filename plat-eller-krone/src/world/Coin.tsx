import React from "react";

/**
 * Sølvmønten (= månen). ang: rotation om den lodrette akse i radianer (0 = krone-siden mod os).
 * lead 0..1 = bliver til bly (plomo). glow = måneskær.
 */
export const Coin: React.FC<{ id: string; x: number; y: number; r: number; ang: number; lead?: number; glow?: number; tilt?: number }> = ({ id, x, y, r, ang, lead = 0, glow = 1, tilt = 0 }) => {
  const c = Math.cos(ang);
  const sx = Math.max(0.04, Math.abs(c));
  const front = c >= 0; // krone-siden
  const th = r * 0.09; // tykkelse (kant)
  const edgeX = Math.sin(ang) * th; // kanten ses ved siden af
  const metal = lead > 0.5 ? "lead" : "silver";
  return (
    <g transform={`translate(${x},${y}) rotate(${tilt})`}>
      <defs>
        <radialGradient id={`${id}-face`} cx="0.38" cy="0.32" r="0.8">
          <stop offset="0" stopColor={metal === "lead" ? "#8a8e96" : "#ffffff"} />
          <stop offset="0.35" stopColor={metal === "lead" ? "#55595f" : "#dfe5ee"} />
          <stop offset="0.75" stopColor={metal === "lead" ? "#33363c" : "#9ea8b8"} />
          <stop offset="1" stopColor={metal === "lead" ? "#1c1e22" : "#6c7486"} />
        </radialGradient>
        <linearGradient id={`${id}-rim`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#f6f8ff" />
          <stop offset="0.5" stopColor="#8a93a6" />
          <stop offset="1" stopColor="#3a404e" />
        </linearGradient>
        <clipPath id={`${id}-clip`}>
          <ellipse cx={0} cy={0} rx={r * sx} ry={r} />
        </clipPath>
      </defs>
      {/* måneskær */}
      {glow > 0 && <circle r={r * 3.4} fill="url(#rMoon)" opacity={0.55 * glow * (1 - lead * 0.8)} />}
      {glow > 0 && <circle r={r * 1.6} fill="url(#rMoon)" opacity={0.7 * glow * (1 - lead * 0.8)} />}
      {/* kant (tykkelse) */}
      <ellipse cx={edgeX} cy={0} rx={r * sx} ry={r} fill={lead > 0.5 ? "#2a2c30" : "#5a6274"} />
      <rect x={Math.min(0, edgeX)} y={-r} width={Math.abs(edgeX)} height={r * 2} fill={lead > 0.5 ? "#2a2c30" : "#5a6274"} />
      {/* rifling på kanten */}
      <g opacity={0.5}>
        {Array.from({ length: 22 }).map((_, i) => {
          const yy = -r + (i + 0.5) * ((2 * r) / 22);
          const w = Math.sqrt(Math.max(0, 1 - (yy / r) ** 2)) * r * sx;
          return <line key={i} x1={(edgeX > 0 ? w : -w)} y1={yy} x2={(edgeX > 0 ? w : -w) + edgeX} y2={yy} stroke="#1a1d24" strokeWidth={r * 0.02} />;
        })}
      </g>
      {/* forside */}
      <ellipse cx={0} cy={0} rx={r * sx} ry={r} fill={`url(#${id}-face)`} />
      <g clipPath={`url(#${id}-clip)`}>
        <g transform={`scale(${sx * (front ? 1 : -1)},1)`}>
          <g transform={front ? undefined : "scale(-1,1)"}>
            <circle r={r * 0.9} fill="none" stroke={metal === "lead" ? "#6a6e76" : "#ffffff"} strokeWidth={r * 0.025} opacity={0.7} />
            <circle r={r * 0.84} fill="none" stroke="#000" strokeWidth={r * 0.012} opacity={0.25} />
            {/* perlerand */}
            {Array.from({ length: 48 }).map((_, i) => {
              const a = (i / 48) * Math.PI * 2;
              return <circle key={i} cx={Math.cos(a) * r * 0.94} cy={Math.sin(a) * r * 0.94} r={r * 0.018} fill={metal === "lead" ? "#777" : "#fff"} opacity={0.5} />;
            })}
            {front ? (
              // KRONE: præget krone
              <g transform={`scale(${r / 100})`}>
                <g transform="translate(2,3)" opacity={0.35}>
                  <path d="M-46,22 L-52,-28 L-26,-4 L0,-42 L26,-4 L52,-28 L46,22Z" fill="#000" />
                </g>
                <path d="M-46,22 L-52,-28 L-26,-4 L0,-42 L26,-4 L52,-28 L46,22Z" fill={metal === "lead" ? "#6a6e74" : "#f2f5fa"} />
                <path d="M-46,22 L-52,-28 L-26,-4 L0,-42 L26,-4 L52,-28 L46,22Z" fill="none" stroke={metal === "lead" ? "#2a2c30" : "#7a8498"} strokeWidth={2.5} />
                <rect x={-48} y={22} width={96} height={14} rx={3} fill={metal === "lead" ? "#5a5e64" : "#d6dce8"} stroke={metal === "lead" ? "#2a2c30" : "#7a8498"} strokeWidth={2} />
                {[-52, 0, 52].map((cx) => (
                  <circle key={cx} cx={cx} cy={cx === 0 ? -48 : -32} r={7} fill={metal === "lead" ? "#777" : "#fff"} stroke={metal === "lead" ? "#2a2c30" : "#7a8498"} strokeWidth={2} />
                ))}
                {[-24, 0, 24].map((cx) => (
                  <circle key={cx} cx={cx} cy={29} r={4} fill="#7a8498" />
                ))}
                <text y={70} textAnchor="middle" fontFamily="Anton" fontSize={22} letterSpacing={6} fill={metal === "lead" ? "#3a3c40" : "#7a8498"}>KRONE</text>
              </g>
            ) : (
              // PLAT: tallet
              <g transform={`scale(${r / 100})`}>
                <text y={30} textAnchor="middle" fontFamily="Anton" fontSize={92} fill="#000" opacity={0.3} transform="translate(3,3)">20</text>
                <text y={30} textAnchor="middle" fontFamily="Anton" fontSize={92} fill={metal === "lead" ? "#6a6e74" : "#f2f5fa"} stroke={metal === "lead" ? "#2a2c30" : "#7a8498"} strokeWidth={2}>20</text>
                <text y={70} textAnchor="middle" fontFamily="Anton" fontSize={22} letterSpacing={6} fill={metal === "lead" ? "#3a3c40" : "#7a8498"}>PLAT</text>
              </g>
            )}
          </g>
        </g>
        {/* lys-sweep */}
        <rect x={-r * 2} y={-r} width={r * 0.5} height={r * 2} fill="#fff" opacity={0.35 * (1 - lead)} transform={`translate(${((ang * 0.9) % 2) * r * 2},0) skewX(-20)`} />
        {/* skygge mod højre/nederst (volumen) */}
        <ellipse cx={r * 0.45 * sx} cy={r * 0.45} rx={r * sx * 1.1} ry={r * 1.1} fill="#000" opacity={0.18} />
        {lead > 0 && <ellipse rx={r} ry={r} fill="#2a2d33" opacity={lead * 0.45} />}
      </g>
      <ellipse cx={0} cy={0} rx={r * sx} ry={r} fill="none" stroke={`url(#${id}-rim)`} strokeWidth={r * 0.035} />
      {/* specular */}
      <ellipse cx={-r * 0.35 * sx} cy={-r * 0.45} rx={r * 0.16 * sx} ry={r * 0.08} fill="#fff" opacity={0.75 * (1 - lead * 0.7)} transform={`rotate(-30 ${-r * 0.35 * sx} ${-r * 0.45})`} />
    </g>
  );
};
