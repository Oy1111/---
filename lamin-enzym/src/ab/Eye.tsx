import React from "react";

/**
 * Stort øje i airbrush (forfra). (x,y) = centrum, w = bredde. open 0..1. look = iris-forskydning.
 * skin: [mørk, mellem, lys]. reflect = byens lys i iris.
 */
export const BigEye: React.FC<{ x: number; y: number; w: number; open?: number; id: string; t: number; skin?: [string, string, string]; iris?: [string, string]; lashes?: "short" | "long"; look?: number; reflect?: boolean; shadow?: string; noSkin?: boolean }> = ({
  x, y, w, open = 1, id, t, skin = ["#1a0d22", "#5a2a4e", "#b8657a"], iris = ["#6a3a2a", "#1a0a08"], lashes = "short", look = 0, reflect = true, shadow, noSkin,
}) => {
  const s = w / 600;
  const o = Math.max(0.02, open);
  const up = -120 * o;
  const dn = 70 * o;
  const lid = `M -300,0 C -200,${up} 200,${up} 300,0 C 200,${dn} -200,${dn} -300,0 Z`;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <defs>
        <radialGradient id={id + "sk"} cx="0.5" cy="0.45" r="0.7">
          <stop offset="0" stopColor={skin[2]} />
          <stop offset="0.5" stopColor={skin[1]} />
          <stop offset="1" stopColor={skin[0]} />
        </radialGradient>
        <radialGradient id={id + "ir"} cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#050305" />
          <stop offset="0.36" stopColor="#0a0508" />
          <stop offset="0.42" stopColor={iris[0]} />
          <stop offset="0.85" stopColor={iris[1]} />
          <stop offset="1" stopColor="#050305" />
        </radialGradient>
        <radialGradient id={id + "wh"} cx="0.5" cy="0.4" r="0.6">
          <stop offset="0" stopColor="#fff4f6" />
          <stop offset="0.7" stopColor="#e8c8d8" />
          <stop offset="1" stopColor="#8a5a7a" />
        </radialGradient>
        <clipPath id={id + "cl"}>
          <path d={lid} />
        </clipPath>
      </defs>
      {/* hud omkring øjet */}
      {!noSkin && (
        <>
          <rect x={-900} y={-900} width={1800} height={1800} fill={skin[0]} />
          <ellipse cx={0} cy={20} rx={760} ry={560} fill={`url(#${id}sk)`} />
          {/* kindben- og brynbue-highlights (airbrush) */}
          <ellipse cx={-160} cy={260} rx={300} ry={70} fill="#ffb3c8" opacity={0.18} filter="url(#b24)" />
          <ellipse cx={60} cy={-300} rx={360} ry={50} fill="#ffc6d8" opacity={0.16} filter="url(#b24)" />
        </>
      )}
      {shadow && <ellipse cx={0} cy={-70} rx={420} ry={150} fill={shadow} opacity={0.55} filter="url(#b24)" />}
      {/* bryn */}
      <path d="M -380,-230 C -200,-330 120,-330 380,-250 C 140,-280 -180,-270 -380,-200 Z" fill="#0c060c" opacity={0.92} />
      {/* øjenlågs-fold */}
      <path d={`M -310,-20 C -200,${-150 - 20 * o} 200,${-150 - 20 * o} 310,-20`} stroke="#120814" strokeWidth={14} fill="none" opacity={0.55} filter="url(#b4)" />
      {/* øjeæble */}
      <path d={lid} fill={`url(#${id}wh)`} />
      <g clipPath={`url(#${id}cl)`}>
        <g transform={`translate(${look * 60},0)`}>
          <circle cx={0} cy={-8} r={118} fill={`url(#${id}ir)`} />
          {/* iris-striber */}
          {Array.from({ length: 28 }).map((_, i) => {
            const a = (i / 28) * Math.PI * 2;
            return <line key={i} x1={Math.cos(a) * 48} y1={-8 + Math.sin(a) * 48} x2={Math.cos(a) * 112} y2={-8 + Math.sin(a) * 112} stroke="#c88a5a" strokeWidth={3} opacity={0.18} />;
          })}
          {reflect && (
            <g>
              {/* byens lys + månen spejlet i iris */}
              <circle cx={-46} cy={-50} r={26} fill="#fff" opacity={0.9} />
              <circle cx={-46} cy={-50} r={46} fill="url(#rGlowW)" opacity={0.5} />
              {Array.from({ length: 12 }).map((_, i) => (
                <rect key={i} x={-70 + i * 12} y={40 - ((i * 37) % 5) * 7} width={6} height={4 + ((i * 13) % 4) * 4} fill={i % 3 ? "#ffcf8a" : "#ff9ccc"} opacity={0.55 + 0.3 * Math.sin(t * 3 + i)} />
              ))}
            </g>
          )}
        </g>
        {/* skygge fra overlåget */}
        <path d={`M -300,0 C -200,${up} 200,${up} 300,0 L 300,${up - 40} L -300,${up - 40} Z`} fill="#000" opacity={0.0} />
        <ellipse cx={0} cy={up * 0.9} rx={300} ry={60} fill="#1a0a18" opacity={0.55} filter="url(#b14)" />
      </g>
      {/* vandlinje-glans */}
      <path d={`M -200,${dn * 0.75} C -80,${dn * 1.05} 80,${dn * 1.05} 200,${dn * 0.75}`} stroke="#ffd6e6" strokeWidth={4} fill="none" opacity={0.5} />
      {/* vipper */}
      {Array.from({ length: lashes === "long" ? 22 : 14 }).map((_, i, arr) => {
        const u = i / (arr.length - 1);
        const px = -300 + u * 600;
        const py = up * Math.sin(u * Math.PI) * 0.98 + (1 - Math.sin(u * Math.PI)) * 0;
        const len = (lashes === "long" ? 90 : 38) * (0.6 + 0.6 * Math.sin(u * Math.PI));
        const ang = -90 + (u - 0.5) * 80 + (u > 0.5 ? 18 : -6);
        const r = (ang * Math.PI) / 180;
        return <path key={i} d={`M ${px},${py} q ${Math.cos(r) * len * 0.4},${Math.sin(r) * len * 0.6} ${Math.cos(r) * len + (u > 0.5 ? 14 : -6)},${Math.sin(r) * len}`} stroke="#0a050a" strokeWidth={lashes === "long" ? 6 : 7} fill="none" strokeLinecap="round" />;
      })}
      {/* lågkant */}
      <path d={`M -300,0 C -200,${up} 200,${up} 300,0`} stroke="#0a050a" strokeWidth={10} fill="none" />
    </g>
  );
};
