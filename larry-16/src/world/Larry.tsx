// Larry – original karakter tegnet i gråtoner, som gravure-filteret laver om til kobberstik.
// Ung mand med skin fade + line-up, trimmet fuldskæg, lille creol, guldkæde, vatteret jakke.
import { staticFile } from "remotion";
import { clamp } from "../lib";

export const LarryDefs: React.FC = () => (
  <>
    <radialGradient id="skin" cx="0.38" cy="0.35" r="0.75">
      <stop offset="0" stopColor="#ececec" />
      <stop offset="0.55" stopColor="#a9a9a9" />
      <stop offset="1" stopColor="#3c3c3c" />
    </radialGradient>
    <linearGradient id="skinNeck" x1="0" x2="1">
      <stop offset="0" stopColor="#555" /><stop offset="0.4" stopColor="#999" /><stop offset="1" stopColor="#2a2a2a" />
    </linearGradient>
    <radialGradient id="hair" cx="0.4" cy="0.3" r="0.8">
      <stop offset="0" stopColor="#5a5a5a" /><stop offset="1" stopColor="#0d0d0d" />
    </radialGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#222" /><stop offset="1" stopColor="#9a9a9a" />
    </linearGradient>
    <radialGradient id="beard" cx="0.4" cy="0.2" r="0.9">
      <stop offset="0" stopColor="#444" /><stop offset="1" stopColor="#0a0a0a" />
    </radialGradient>
    <linearGradient id="jacket" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#5c5c5c" /><stop offset="0.35" stopColor="#262626" /><stop offset="0.7" stopColor="#151515" /><stop offset="1" stopColor="#000" />
    </linearGradient>
    <linearGradient id="puff" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff" stopOpacity="0.55" /><stop offset="0.45" stopColor="#fff" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.6" />
    </linearGradient>
    <radialGradient id="shine" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#fff" /><stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
  </>
);

type P = { x: number; y: number; s?: number; t: number; talk?: number; blink?: number; smile?: number; eyesClosed?: number; look?: number; glasses?: number; tilt?: number };

// Forfra, fra brystet og op. (x,y) = hagens midte.
export const LarryFront: React.FC<P> = ({ x, y, s = 1, t, talk = 0, blink = 0, smile = 0, eyesClosed = 0, look = 0, glasses = 0, tilt = 0 }) => {
  const bl = Math.max(blink, eyesClosed, autoBlink(t));
  const open = clamp(talk) * 22;
  return (
    <g transform={`translate(${x} ${y}) scale(${s}) rotate(${tilt})`}>
      {/* krop / jakke */}
      <path d="M-340 560 C-330 300 -260 200 -120 180 L120 180 C260 200 330 300 340 560 Z" fill="url(#jacket)" />
      {[0, 1, 2, 3].map((i) => (
        <path key={i} d={`M${-330 + i * 2} ${250 + i * 70} Q0 ${280 + i * 70} ${330 - i * 2} ${250 + i * 70} L${334 - i * 2} ${306 + i * 70} Q0 ${338 + i * 70} ${-334 + i * 2} ${306 + i * 70} Z`} fill="url(#puff)" opacity={0.9} />
      ))}
      {/* krave */}
      <path d="M-135 205 Q-160 260 -95 300 L-20 250 Z" fill="#4a4a4a" />
      <path d="M135 205 Q160 260 95 300 L20 250 Z" fill="#1c1c1c" />
      {/* hals */}
      <path d="M-62 90 L-70 200 Q0 240 70 200 L62 90 Z" fill="url(#skinNeck)" />
      {/* kæde */}
      <path d="M-78 215 Q0 330 78 215" fill="none" stroke="#e8e8e8" strokeWidth={9} strokeDasharray="10 4" />
      <path d="M-78 215 Q0 330 78 215" fill="none" stroke="#222" strokeWidth={2} />
      <circle cx={0} cy={279} r={16} fill="#ddd" stroke="#222" strokeWidth={3} />
      {/* ører */}
      <ellipse cx={-112} cy={-56} rx={17} ry={32} fill="#8e8e8e" stroke="#222" strokeWidth={3} />
      <ellipse cx={112} cy={-56} rx={17} ry={32} fill="#6a6a6a" stroke="#222" strokeWidth={3} />
      <circle cx={-114} cy={-22} r={9} fill="none" stroke="#f2f2f2" strokeWidth={4} />
      {/* hoved */}
      <path d="M-112 -120 C-118 -10 -100 60 -60 100 Q0 135 60 100 C100 60 118 -10 112 -120 C100 -200 -100 -200 -112 -120 Z" fill="url(#skin)" />
      {/* skin fade + top */}
      <path d="M-114 -112 C-116 -60 -112 -60 -110 -40 L-98 -40 C-100 -90 -96 -120 -80 -140 L80 -140 C96 -120 100 -90 98 -40 L110 -40 C112 -60 116 -60 114 -112 C112 -190 -112 -190 -114 -112 Z" fill="url(#fade)" opacity={0.85} />
      <path d="M-108 -128 C-110 -215 110 -215 108 -128 C90 -150 40 -158 0 -156 C-40 -158 -90 -150 -108 -128 Z" fill="url(#hair)" />
      {/* line-up */}
      <path d="M-96 -132 L-84 -142 L84 -142 L96 -132" fill="none" stroke="#111" strokeWidth={5} />
      {/* skæg */}
      <path d="M-104 -30 C-100 40 -70 105 0 118 C70 105 100 40 104 -30 L92 -30 C86 20 60 40 30 34 Q0 26 -30 34 C-60 40 -86 20 -92 -30 Z" fill="url(#beard)" />
      {/* overskæg */}
      <path d="M-44 28 Q0 12 44 28 Q30 38 0 32 Q-30 38 -44 28 Z" fill="#141414" />
      {/* mund */}
      <g transform={`translate(0 ${46})`}>
        <path d={`M-30 0 Q0 ${-6 - smile * 4} 30 0 Q0 ${8 + open} -30 0 Z`} fill="#1a1a1a" />
        {open > 4 && <path d={`M-22 2 Q0 ${-2} 22 2 L20 6 Q0 4 -20 6 Z`} fill="#f4f4f4" />}
        <path d={`M-30 ${-smile * 6} Q0 ${10 + open + 6} 30 ${-smile * 6}`} fill="none" stroke="#5a5a5a" strokeWidth={5} />
      </g>
      {/* næse */}
      <path d="M-6 -62 Q-14 0 -26 14 Q0 26 26 14 Q14 0 6 -62" fill="#7a7a7a" opacity={0.75} />
      <path d="M-26 14 Q-30 6 -22 2 M26 14 Q30 6 22 2" stroke="#222" strokeWidth={4} fill="none" />
      <ellipse cx={-4} cy={-14} rx={8} ry={20} fill="#f0f0f0" opacity={0.6} />
      {/* øjne */}
      {[-1, 1].map((sd) => (
        <g key={sd} transform={`translate(${sd * 46} -64)`}>
          <ellipse rx={24} ry={12 * (1 - bl)} fill="#f2f2f2" />
          {bl < 0.85 && <circle cx={look * 8} cy={1} r={9 * (1 - bl * 0.5)} fill="#141414" />}
          {bl < 0.85 && <circle cx={look * 8 - 3} cy={-3} r={3} fill="#fff" />}
          <path d={`M-26 ${-2} Q0 ${-16 + bl * 14} 26 ${-2}`} stroke="#111" strokeWidth={5} fill="none" />
          <path d={`M-30 -30 Q${-sd * 4} -40 30 ${-30 + sd * 2}`} stroke="#0f0f0f" strokeWidth={10} strokeLinecap="round" fill="none" />
        </g>
      ))}
      {/* briller (Carties) */}
      {glasses > 0 && (
        <g opacity={glasses}>
          {[-1, 1].map((sd) => (
            <g key={sd} transform={`translate(${sd * 48} -62)`}>
              <rect x={-40} y={-24} width={80} height={48} rx={10} fill="#fafafa" stroke="#111" strokeWidth={6} />
              <path d="M-30 -14 L-6 -18" stroke="#ccc" strokeWidth={6} />
            </g>
          ))}
          <path d="M-8 -66 Q0 -72 8 -66" stroke="#111" strokeWidth={6} fill="none" />
          <path d="M-88 -70 L-116 -66 M88 -70 L116 -66" stroke="#111" strokeWidth={6} />
        </g>
      )}
    </g>
  );
};

// Profil (vender mod højre). (x,y) = hagen.
export const LarryProfile: React.FC<P> = ({ x, y, s = 1, t, talk = 0 }) => {
  const bl = autoBlink(t + 0.7);
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <path d="M-300 520 C-300 330 -200 240 -90 215 L90 230 C180 260 240 330 250 520 Z" fill="url(#jacket)" />
      {[0, 1, 2, 3].map((i) => (
        <path key={i} d={`M-300 ${300 + i * 62} Q-20 ${330 + i * 62} 245 ${300 + i * 62} L248 ${352 + i * 62} Q-20 ${382 + i * 62} -302 ${352 + i * 62} Z`} fill="url(#puff)" />
      ))}
      <path d="M-50 90 L-60 230 Q0 260 50 230 L40 90 Z" fill="url(#skinNeck)" />
      <path d="M-100 -120 C-110 -20 -90 50 -50 95 L20 120 C60 118 80 90 86 60 L96 40 Q110 30 96 22 L104 0 L126 -30 L100 -52 C104 -100 96 -150 60 -175 C10 -200 -90 -190 -100 -120 Z" fill="url(#skin)" />
      <path d="M-104 -112 C-110 -200 70 -215 92 -140 C60 -160 0 -160 -40 -150 L-70 -40 L-100 -40 Z" fill="url(#hair)" />
      <path d="M-70 -40 C-70 30 -40 100 20 124 C60 120 82 90 88 62 L60 52 C40 40 20 20 0 -20 L-30 -40 Z" fill="url(#beard)" />
      <ellipse cx={-50} cy={-58} rx={20} ry={36} fill="#6a6a6a" />
      <circle cx={-52} cy={-20} r={8} fill="none" stroke="#f2f2f2" strokeWidth={4} />
      <g transform="translate(62 -62)">
        <path d={`M-14 0 Q0 ${-9 * (1 - bl)} 14 0 Q0 ${6 * (1 - bl)} -14 0 Z`} fill="#eee" />
        {bl < 0.8 && <circle cx={6} cy={0} r={5} fill="#111" />}
        <path d="M-20 -28 Q10 -38 34 -26" stroke="#111" strokeWidth={9} strokeLinecap="round" fill="none" />
      </g>
      <path d={`M70 ${44} Q86 ${44 + talk * 10} 96 ${40}`} stroke="#111" strokeWidth={5} fill="none" />
    </g>
  );
};

export const autoBlink = (t: number) => {
  const p = (t * 0.37) % 1;
  return p < 0.04 ? Math.sin((p / 0.04) * Math.PI) : 0;
};

// Foto-Larry (rigtigt pressefoto, udklip i gråtoner) – graveres af filteret som et seddel-portræt.
// (x,y) = hovedets midte, s = skala (s=1 → hovedet ca. 230 px bredt). Billedet er 1376×2750, hoved ved (300,420).
export const LarryPhoto: React.FC<{ x: number; y: number; s?: number; t: number; flip?: boolean; tilt?: number; bob?: number }> = ({ x, y, s = 1, t, flip, tilt = 0, bob = 0 }) => {
  const k = 0.5 * s;
  const breathe = Math.sin(t * 2.2) * 3 + bob;
  return (
    <g transform={`translate(${x} ${y + breathe}) rotate(${tilt + Math.sin(t * 1.3) * 0.8}) scale(${flip ? -k : k} ${k})`}>
      <image href={staticFile("larry_cut.png")} x={-300} y={-420} width={1376} height={2750} />
    </g>
  );
};
