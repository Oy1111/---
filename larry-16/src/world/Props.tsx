// Genbrugelige gråtone-objekter (bliver til kobberstik i filteret).
export const PropDefs: React.FC = () => (
  <>
    <linearGradient id="sky" gradientUnits="userSpaceOnUse" x1="0" y1="300" x2="0" y2="1700"><stop offset="0" stopColor="#d2d2d2" /><stop offset="0.6" stopColor="#f6f6f6" /><stop offset="1" stopColor="#fff" /></linearGradient>
    <linearGradient id="skyDark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2a2a2a" /><stop offset="1" stopColor="#8a8a8a" /></linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#d0d0d0" /><stop offset="1" stopColor="#7a7a7a" /></linearGradient>
    <linearGradient id="metalV" x1="0" x2="1"><stop offset="0" stopColor="#3a3a3a" /><stop offset="0.3" stopColor="#f4f4f4" /><stop offset="0.55" stopColor="#8a8a8a" /><stop offset="1" stopColor="#1a1a1a" /></linearGradient>
    <linearGradient id="metalH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f4f4f4" /><stop offset="0.4" stopColor="#9a9a9a" /><stop offset="1" stopColor="#1e1e1e" /></linearGradient>
    <linearGradient id="carBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f0f0f0" /><stop offset="0.35" stopColor="#6a6a6a" /><stop offset="0.5" stopColor="#262626" /><stop offset="1" stopColor="#505050" /></linearGradient>
    <radialGradient id="ball" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stopColor="#fff" /><stop offset="0.5" stopColor="#999" /><stop offset="1" stopColor="#1a1a1a" /></radialGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#fff" /><stop offset="1" stopColor="#fff" stopOpacity="0" /></radialGradient>
    <radialGradient id="shadow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#000" stopOpacity="0.6" /><stop offset="1" stopColor="#000" stopOpacity="0" /></radialGradient>
    <linearGradient id="noteG" x1="0" x2="1"><stop offset="0" stopColor="#e8e8e8" /><stop offset="1" stopColor="#9a9a9a" /></linearGradient>
  </>
);

export const Shadow: React.FC<{ x: number; y: number; rx: number; ry: number; o?: number }> = ({ x, y, rx, ry, o = 1 }) => (
  <ellipse cx={x} cy={y} rx={rx} ry={ry} fill="url(#shadow)" opacity={o} />
);

// En lille seddel (til vifter og bunker), tegnet i gråtoner
export const MiniNote: React.FC<{ x: number; y: number; r?: number; s?: number; tone?: number; label?: string }> = ({ x, y, r = 0, s = 1, tone = 0.75, label = "16" }) => {
  const g = Math.round(tone * 255);
  const c = `rgb(${g},${g},${g})`;
  return (
    <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}>
      <rect x={-150} y={-75} width={300} height={150} rx={8} fill={c} stroke="#111" strokeWidth={3} />
      <rect x={-138} y={-63} width={276} height={126} rx={5} fill="none" stroke="#333" strokeWidth={1.5} />
      <ellipse cx={-40} cy={0} rx={48} ry={52} fill="none" stroke="#222" strokeWidth={2} />
      <ellipse cx={-40} cy={0} rx={38} ry={42} fill="url(#ball)" opacity={0.5} />
      <text x={85} y={24} textAnchor="middle" fontFamily="CinzelDeco" fontSize={64} fill="#111">{label}</text>
    </g>
  );
};

export const Coin: React.FC<{ x: number; y: number; r?: number; s?: number; face?: number }> = ({ x, y, r = 0, s = 1, face = 1 }) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${Math.max(0.05, Math.abs(face)) * s} ${s})`}>
    <circle r={40} fill="url(#ball)" stroke="#111" strokeWidth={3} />
    <circle r={31} fill="none" stroke="#222" strokeWidth={2} />
    <text y={13} textAnchor="middle" fontFamily="CinzelDeco" fontSize={34} fill="#111">16</text>
  </g>
);

// Telefon forfra (skærm lyser = hvid)
export const Phone: React.FC<{ x: number; y: number; r?: number; s?: number; lit?: number; ring?: number }> = ({ x, y, r = 0, s = 1, lit = 0, ring = 0 }) => (
  <g transform={`translate(${x + Math.sin(ring * 90) * ring * 6} ${y}) rotate(${r}) scale(${s})`}>
    <rect x={-45} y={-90} width={90} height={180} rx={16} fill="#1a1a1a" />
    <rect x={-38} y={-78} width={76} height={156} rx={8} fill={lit ? "#ffffff" : "#3a3a3a"} />
    {lit > 0 && <circle cx={0} cy={-20} r={18} fill="#555" />}
    {lit > 0 && <rect x={-24} y={30} width={48} height={14} rx={7} fill="#777" />}
    {ring > 0.05 && [1, 2, 3].map((k) => (
      <path key={k} d={`M${55 + k * 14} -30 Q${70 + k * 16} 0 ${55 + k * 14} 30`} stroke="#111" strokeWidth={5} fill="none" opacity={ring} />
    ))}
  </g>
);

// Hånd (simpel, forfra, fingre op)
export const Hand: React.FC<{ x: number; y: number; r?: number; s?: number; flip?: boolean }> = ({ x, y, r = 0, s = 1, flip }) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${flip ? -s : s} ${s})`}>
    <path d="M-40 120 L-44 20 Q-46 -10 -30 -12 L-28 -60 Q-26 -76 -14 -74 Q-4 -72 -4 -58 L-2 -80 Q0 -96 12 -94 Q24 -92 22 -76 L22 -62 Q26 -74 38 -70 Q48 -66 46 -50 L42 10 Q60 -10 72 0 Q78 10 66 26 L30 80 L28 120 Z" fill="url(#skin)" stroke="#1a1a1a" strokeWidth={4} />
    <path d="M-40 120 L28 120 L30 180 L-44 180 Z" fill="#1d1d1d" />
  </g>
);
