// Sedlen: papir, guilloche-ramme, pålydende 16 i hjørnerne, serienummer, folie-felt, mikrotekst.
import { staticFile } from "remotion";
import { rosette, waveBand } from "../lib";

// vignette-vinduet (scenerne tegnes heri)
export const WIN = { x: 70, y: 700, w: 940, h: 1080 };
export const winPath = () => {
  const { x, y, w, h } = WIN;
  const r = w / 2;
  return `M${x} ${y + r * 0.55} Q${x} ${y} ${x + r} ${y} Q${x + w} ${y} ${x + w} ${y + r * 0.55} L${x + w} ${y + h} L${x} ${y + h} Z`;
};

const ros1 = Array.from({ length: 14 }, (_, i) => rosette(0, 0, 70 + i * 1.6, 14, 18, i * 0.45, 400));
const ros2 = Array.from({ length: 10 }, (_, i) => rosette(0, 0, 40 + i * 2.2, 9, 11, i * 0.6, 300));
const bands = Array.from({ length: 6 }, (_, i) => waveBand(40, 1040, 0, 9, 46, i * 0.9));

export const Paper: React.FC<{ tint: string }> = ({ tint }) => (
  <>
    <rect x={0} y={0} width={1080} height={1920} fill={tint} />
    <image href={staticFile("paperNoise.png")} x={0} y={0} width={1080} height={1920} opacity={0.13} style={{ mixBlendMode: "multiply" }} />
    <radialGradient id="pv" cx="0.5" cy="0.45" r="0.75">
      <stop offset="0.6" stopColor="#000" stopOpacity="0" />
      <stop offset="1" stopColor="#3a2a10" stopOpacity="0.28" />
    </radialGradient>
  </>
);

export const NoteFrame: React.FC<{ ink: string; t: number; serial: number; denom?: string }> = ({ ink, t, serial, denom = "16" }) => {
  const ser = "LR " + String(serial).padStart(7, "0");
  return (
    <g>
      {/* yderramme */}
      <rect x={28} y={28} width={1024} height={1864} rx={18} fill="none" stroke={ink} strokeWidth={3} />
      <rect x={40} y={40} width={1000} height={1840} rx={12} fill="none" stroke={ink} strokeWidth={1.2} />
      {/* guilloche-bånd top og bund */}
      <g transform="translate(0 92)" stroke={ink} strokeWidth={0.9} fill="none" opacity={0.75}>
        {bands.map((d, i) => <path key={i} d={d} />)}
      </g>
      <g transform="translate(0 1830)" stroke={ink} strokeWidth={0.9} fill="none" opacity={0.75}>
        {bands.map((d, i) => <path key={i} d={d} />)}
      </g>
      {/* hjørne-rosetter med pålydende */}
      {[[130, 190], [950, 190]].map(([cx, cy], k) => (
        <g key={k} transform={`translate(${cx} ${cy}) rotate(${t * 4 * (k ? -1 : 1)})`} stroke={ink} strokeWidth={0.8} fill="none" opacity={0.8}>
          {ros1.map((d, i) => <path key={i} d={d} />)}
        </g>
      ))}
      {[[130, 190], [950, 190]].map(([cx, cy], k) => (
        <text key={"d" + k} x={cx} y={cy + 30} textAnchor="middle" fontFamily="CinzelDeco" fontSize={92} fill={ink} stroke="#fff" strokeWidth={1.5} paintOrder="stroke">{denom}</text>
      ))}
      {/* bund-rosetter */}
      {[[130, 1790], [950, 1790]].map(([cx, cy], k) => (
        <g key={"b" + k} transform={`translate(${cx} ${cy}) rotate(${-t * 6})`} stroke={ink} strokeWidth={0.8} fill="none" opacity={0.7}>
          {ros2.map((d, i) => <path key={i} d={d} />)}
        </g>
      ))}
      {/* serienummer (rødt, som på rigtige sedler) */}
      <text x={540} y={1822} textAnchor="middle" fontFamily="Mono" fontSize={30} letterSpacing={6} fill="#b3262e">{ser}</text>
      {/* mikrotekst */}
      <text x={540} y={1866} textAnchor="middle" fontFamily="Cinzel" fontSize={15} letterSpacing={3} fill={ink} opacity={0.8}>
        SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN
      </text>
      <text x={540} y={70} textAnchor="middle" fontFamily="Cinzel" fontSize={17} letterSpacing={5} fill={ink} opacity={0.85}>
        GADENS NATIONALBANK · SEKSTEN KRONER · KEWAN PÅ BEATET
      </text>
    </g>
  );
};

// Vinduets kant (guilloche) – tegnes ovenpå scenen
export const WindowEdge: React.FC<{ ink: string }> = ({ ink }) => (
  <g fill="none" stroke={ink}>
    <path d={winPath()} strokeWidth={5} />
    <path d={winPath()} strokeWidth={14} opacity={0.15} />
    <g transform={`translate(${WIN.x + WIN.w / 2} ${WIN.y + 4})`} opacity={0.9} strokeWidth={0.8}>
      {ros2.slice(0, 6).map((d, i) => <path key={i} d={d} transform="scale(0.9)" />)}
    </g>
  </g>
);

// Holografisk folie-strimmel (glimter med kameraet)
export const Foil: React.FC<{ t: number; x: number; y: number; w: number; h: number; ph?: number; label?: string }> = ({ t, x, y, w, h, ph = 0, label }) => {
  const o = ((t * 0.25 + ph) % 1) * 2 - 0.5;
  const id = "foil" + Math.round(x) + Math.round(y);
  return (
    <g>
      <defs>
        <linearGradient id={id} x1={o - 0.6} y1={0} x2={o + 0.6} y2={1}>
          <stop offset="0" stopColor="#d8c48a" />
          <stop offset="0.2" stopColor="#f7a8d8" />
          <stop offset="0.35" stopColor="#a8e8ff" />
          <stop offset="0.5" stopColor="#fff6c8" />
          <stop offset="0.65" stopColor="#b8f0b0" />
          <stop offset="0.8" stopColor="#c8a8ff" />
          <stop offset="1" stopColor="#d8c48a" />
        </linearGradient>
      </defs>
      <rect x={x} y={y} width={w} height={h} rx={10} fill={`url(#${id})`} stroke="#8a7a50" strokeWidth={1.5} />
      {label && (
        <text x={x + w / 2} y={y + h / 2 + 18} textAnchor="middle" fontFamily="CinzelDeco" fontSize={52} fill="#fff" opacity={0.75} stroke="#6a5a30" strokeWidth={1}>
          {label}
        </text>
      )}
    </g>
  );
};

// Fuldskærms-versionen: kun små seddel-detaljer i kanterne (serienummer, mikrotekst, guilloche-bånd forneden, folie-strimmel)
export const NoteMarks: React.FC<{ ink: string; serial: number; t: number }> = ({ ink, serial, t }) => (
  <g>
    <g transform="translate(0 1868)" stroke={ink} strokeWidth={0.9} fill="none" opacity={0.55}>
      {bands.map((d, i) => <path key={i} d={d} />)}
    </g>
    <text x={70} y={1830} fontFamily="Mono" fontSize={30} letterSpacing={5} fill="#b3262e">{"LR " + String(serial).padStart(7, "0")}</text>
    <text x={1010} y={1830} textAnchor="end" fontFamily="CinzelDeco" fontSize={44} fill={ink} stroke="#fff" strokeWidth={1.2} paintOrder="stroke">16</text>
    <text x={540} y={1906} textAnchor="middle" fontFamily="Cinzel" fontSize={14} letterSpacing={3} fill={ink} opacity={0.7}>
      SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN · LARRY · SEKSTEN · LARRY
    </text>
    <Foil t={t} x={1046} y={700} w={18} h={700} />
  </g>
);
