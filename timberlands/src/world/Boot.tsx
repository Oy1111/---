import React from "react";
import { staticFile } from "remotion";
import { clamp, lerp } from "../lib";

/**
 * Wheat-støvlen (generisk 6"-arbejdsstøvle, ingen logo) i profil, tå mod højre.
 * Lokale koordinater: x 0..620 (hæl → tå), y 0..650 (krave-top → sål-bund).
 */
export type BootOpts = {
  id: string;
  lod?: 0 | 1; // 1 = forenklet (fjerne støvler)
  flip?: boolean; // tå mod venstre
  tone?: number; // 0 = rå/bleg læder, 1 = færdig wheat
  laced?: number; // 0..1 snørebånd
  drip?: number; // 0..1 voksdryp ned ad skaftet
  shine?: number; // -1 = ingen, 0..1 lys-sweep position (hoved → tå)
  wings?: number; // 0 = ingen, >0 = vingeudslag 0..1 (åbne)
  wingAmt?: number; // 0..1 hvor meget vingerne er syet på (skala)
  eyes?: number; // 0..1 to nitter popper ind
  smile?: number; // 0..1 sømmen smiler
  tag?: boolean;
  tagText?: string;
  rim?: string; // kantlys-farve
  dark?: number; // 0..1 mørkere (silhuet)
};

export const UPPER =
  "M18 566 C8 500 14 404 30 304 C40 222 48 134 56 56 L58 32 C120 22 200 24 262 34 C276 12 300 -4 330 2 C346 6 352 22 348 48 C358 130 384 236 430 312 C470 372 548 392 590 446 C616 482 618 536 606 566 Z";
export const SOLE =
  "M6 566 L602 562 C618 566 626 590 616 612 C604 632 562 642 520 644 L32 646 C12 646 2 632 2 612 L4 576 Z";
const COUNTER = "M18 566 C8 486 16 404 30 322 C92 334 152 366 192 424 C214 470 220 520 216 566 Z";
const COLLAR = "M54 28 C120 14 200 18 266 30 C272 52 270 72 262 88 C200 78 122 78 48 92 C48 70 50 48 54 28 Z";
const TONGUE = "M262 34 C276 12 300 -4 330 2 C346 6 352 22 348 48 C330 40 296 40 268 52 Z";
const MOC = "M602 528 C598 478 562 440 502 412 C462 392 430 364 414 332";
const QUARTER_SEAM = "M300 566 C300 500 314 440 350 384 C366 360 384 340 404 326";
const EYELETS: [number, number][] = [
  [326, 72],
  [332, 116],
  [339, 160],
  [349, 204],
  [361, 246],
  [377, 286],
  [397, 322],
];
/** forkantens x ved højden y (til snørebånd) */
const edgeX = (y: number) => (y < 48 ? 348 : y < 236 ? 348 + (y - 48) * 0.19 : 384 + (y - 236) * 0.6);

export const Boot: React.FC<BootOpts> = (o) => {
  const id = o.id;
  const tone = o.tone ?? 1;
  const laced = o.laced ?? 1;
  const lod = o.lod ?? 0;
  const wheatHi = mix("#e6d3b4", "#f0b866", tone);
  const wheat = mix("#d2bb97", "#c9852f", tone);
  const wheatLo = mix("#9c8466", "#6e3c12", tone);
  const dark = o.dark ?? 0;
  const wingS = o.wingAmt ?? (o.wings !== undefined && o.wings > 0 ? 1 : 0);
  return (
    <g transform={o.flip ? "translate(620,0) scale(-1,1)" : undefined}>
      <defs>
        <linearGradient id={`${id}up`} x1="0" y1="0" x2="0.35" y2="1">
          <stop offset="0" stopColor={wheatHi} />
          <stop offset="0.45" stopColor={wheat} />
          <stop offset="1" stopColor={wheatLo} />
        </linearGradient>
        <radialGradient id={`${id}hl`} cx="0.32" cy="0.3" r="0.55">
          <stop offset="0" stopColor="#fff2cf" stopOpacity="0.28" />
          <stop offset="1" stopColor="#fff2cf" stopOpacity="0" />
        </radialGradient>
        <linearGradient id={`${id}sole`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#6b4428" />
          <stop offset="0.18" stopColor="#4a2d1b" />
          <stop offset="1" stopColor="#1e120a" />
        </linearGradient>
        <linearGradient id={`${id}col`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#8a5733" />
          <stop offset="0.35" stopColor="#5b351d" />
          <stop offset="1" stopColor="#2e1a0d" />
        </linearGradient>
        <linearGradient id={`${id}ao`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0.7" stopColor="#000" stopOpacity="0" />
          <stop offset="1" stopColor="#000" stopOpacity="0.45" />
        </linearGradient>
        <linearGradient id={`${id}shine`} x1="0" y1="0" x2="1" y2="0.2">
          <stop offset="0" stopColor="#fff" stopOpacity="0" />
          <stop offset="0.5" stopColor="#fff6dc" stopOpacity="0.75" />
          <stop offset="1" stopColor="#fff" stopOpacity="0" />
        </linearGradient>
        <clipPath id={`${id}cl`}>
          <path d={UPPER} />
        </clipPath>
        <pattern id={`${id}su`} patternUnits="userSpaceOnUse" width={180} height={180}>
          <image href={staticFile("tex/suede.png")} width={180} height={180} />
        </pattern>
      </defs>

      {/* vinger bag støvlen (den fjerne vinge) */}
      {wingS > 0 && <Wing id={id + "w2"} open={o.wings ?? 0} s={wingS} far />}

      {/* sål */}
      <path d={SOLE} fill={`url(#${id}sole)`} />
      {lod === 0 && (
        <g>
          {/* knopper */}
          {Array.from({ length: 13 }).map((_, i) => (
            <g key={i}>
              <rect x={24 + i * 44} y={634} width={34} height={16} rx={6} fill="#1a0f08" />
              <rect x={28 + i * 44} y={635} width={26} height={3} rx={1.5} fill="#5a3a24" opacity={0.6} />
            </g>
          ))}
          {/* rand/welt med syning */}
          <path d="M6 566 L602 562 C612 566 618 574 618 584 L4 588 Z" fill="#7a4e2c" />
          <path d="M10 576 L610 572" stroke="#f0c46a" strokeWidth={3} strokeDasharray="9 7" opacity={0.8} />
          <path d="M6 600 L614 598" stroke="#000" strokeOpacity={0.35} strokeWidth={3} />
          <path d="M4 590 L616 588" stroke="#a87444" strokeOpacity={0.5} strokeWidth={2} />
        </g>
      )}

      {/* overlæder */}
      <path d={UPPER} fill={`url(#${id}up)`} />
      <g clipPath={`url(#${id}cl)`}>
        {lod === 0 && <rect x={0} y={0} width={620} height={600} fill={`url(#${id}su)`} opacity={0.22} style={{ mixBlendMode: "overlay" }} />}
        <rect x={0} y={0} width={620} height={600} fill={`url(#${id}hl)`} />
        {/* hælkappe */}
        <path d={COUNTER} fill={wheatLo} opacity={0.35} />
        <path d={COUNTER} fill="none" stroke="#000" strokeOpacity={0.25} strokeWidth={3} />
        {lod === 0 && (
          <g fill="none" strokeLinecap="round">
            <path d="M30 334 C90 346 146 376 184 430 C204 472 208 520 206 566" stroke={PALSTITCH} strokeWidth={2.6} strokeDasharray="8 6" />
            <path d="M28 346 C86 358 138 386 174 436 C194 476 198 520 196 566" stroke={PALSTITCH} strokeWidth={2.6} strokeDasharray="8 6" />
            {/* skaft-søm og vamp */}
            <path d={QUARTER_SEAM} stroke="#000" strokeOpacity={0.28} strokeWidth={3} />
            <path d={QUARTER_SEAM} stroke={PALSTITCH} strokeWidth={2.4} strokeDasharray="8 6" transform="translate(-9,2)" />
            {/* moc-tå (hævet kant) */}
            <path d={MOC} stroke="#fff3d6" strokeOpacity={0.35} strokeWidth={6} />
            <path d={MOC} stroke="#4a2a10" strokeOpacity={0.35} strokeWidth={2} transform="translate(0,6)" />
            <path d={MOC} stroke={PALSTITCH} strokeWidth={2.2} strokeDasharray="6 5" transform="translate(-4,-7)" />
            {/* folder over vristen */}
            <path d="M452 360 C470 372 486 384 496 402" stroke="#5a3210" strokeOpacity={0.35} strokeWidth={4} />
            <path d="M432 384 C452 396 470 412 478 430" stroke="#5a3210" strokeOpacity={0.25} strokeWidth={4} />
            <path d="M455 356 C472 368 488 380 498 398" stroke="#fff0c8" strokeOpacity={0.25} strokeWidth={2} />
          </g>
        )}
        {/* voksdryp */}
        {(o.drip ?? 0) > 0 && <Drips id={id} k={o.drip!} />}
        {/* lys-sweep fra hoved til tå */}
        {o.shine !== undefined && o.shine >= 0 && (
          <rect x={-120} y={-80} width={160} height={800} fill={`url(#${id}shine)`} transform={`translate(${lerp(-60, 680, o.shine)},0) rotate(18)`} style={{ mixBlendMode: "screen" }} />
        )}
        <rect x={0} y={0} width={620} height={600} fill={`url(#${id}ao)`} />
        {dark > 0 && <rect x={0} y={0} width={620} height={600} fill="#0a0604" opacity={dark} />}
      </g>

      {/* tunge */}
      <path d={TONGUE} fill={wheat} />
      <path d={TONGUE} fill="#000" opacity={0.12} />
      <path d="M268 50 C296 40 330 40 348 48" stroke="#fff1cf" strokeOpacity={0.45} strokeWidth={3} fill="none" />
      {/* polstret krave */}
      <path d={COLLAR} fill={`url(#${id}col)`} />
      {lod === 0 && (
        <g fill="none">
          <path d="M58 34 C120 22 200 24 262 36" stroke="#d9a777" strokeOpacity={0.6} strokeWidth={4} strokeLinecap="round" />
          <path d="M54 84 C120 72 200 72 260 82" stroke={PALSTITCH} strokeWidth={2.4} strokeDasharray="7 5" />
          <path d="M70 52 C130 44 190 44 240 50" stroke="#fff" strokeOpacity={0.08} strokeWidth={12} strokeLinecap="round" />
        </g>
      )}

      {/* snørehuller, kroge og snørebånd */}
      {EYELETS.map(([x, y], i) => {
        const hook = i < 3;
        return (
          <g key={i}>
            {hook ? (
              <g>
                <circle cx={x} cy={y} r={9} fill="#2a1a0c" />
                <path d={`M${x - 2} ${y} C${x + 10} ${y - 14} ${x + 24} ${y - 6} ${x + 18} ${y + 6}`} stroke="#e7b852" strokeWidth={6} fill="none" strokeLinecap="round" />
                <circle cx={x} cy={y} r={7} fill="#c99536" />
                <circle cx={x - 2} cy={y - 2} r={2.5} fill="#fff3c4" />
              </g>
            ) : (
              <g>
                <circle cx={x} cy={y} r={11} fill="#d3a23e" />
                <circle cx={x} cy={y} r={6} fill="#24140a" />
                <path d={`M${x - 8} ${y - 6} A10 10 0 0 1 ${x + 4} ${y - 10}`} stroke="#fff6cf" strokeWidth={2.5} fill="none" />
              </g>
            )}
          </g>
        );
      })}
      {laced > 0 && (
        <g strokeLinecap="round" fill="none" opacity={clamp(laced * 1.5)}>
          {EYELETS.slice(0, Math.max(1, Math.round(EYELETS.length * laced))).map(([x, y], i) => {
            const ex = edgeX(y - 14) + 4;
            return (
              <g key={i}>
                <path d={`M${x + 3} ${y + 2} L${ex} ${y - 14}`} stroke="#6a3c14" strokeWidth={10} />
                <path d={`M${x + 3} ${y + 2} L${ex} ${y - 14}`} stroke="#c58a3c" strokeWidth={6.5} />
                <path d={`M${x + 6} ${y - 1} L${ex - 4} ${y - 13}`} stroke="#f2cf8a" strokeWidth={1.6} strokeDasharray="4 4" />
              </g>
            );
          })}
          {laced > 0.95 && (
            <g>
              <path d="M338 60 C318 30 300 34 296 60 C292 92 312 120 300 168" stroke="#7a4a1c" strokeWidth={9} />
              <path d="M338 60 C318 30 300 34 296 60 C292 92 312 120 300 168" stroke="#c58a3c" strokeWidth={6} />
              <path d="M338 60 C354 30 372 40 366 70 C360 104 382 126 376 160" stroke="#7a4a1c" strokeWidth={9} />
              <path d="M338 60 C354 30 372 40 366 70 C360 104 382 126 376 160" stroke="#c58a3c" strokeWidth={6} />
              <rect x={293} y={164} width={10} height={22} rx={4} fill="#3a2414" />
              <rect x={371} y={156} width={10} height={22} rx={4} fill="#3a2414" />
            </g>
          )}
        </g>
      )}

      {/* øjne (to nitter popper ind) og smil */}
      {(o.eyes ?? 0) > 0 && <Face e={o.eyes!} s={o.smile ?? 0} />}

      {/* hængemærke */}
      {o.tag && (
        <g transform="translate(70,70) rotate(-8)">
          <path d="M0 0 C-6 20 -10 40 -8 60" stroke="#3a2414" strokeWidth={4} fill="none" />
          <rect x={-40} y={58} width={64} height={88} rx={10} fill="#b77836" stroke="#5a3418" strokeWidth={3} />
          <rect x={-34} y={64} width={52} height={76} rx={7} fill="none" stroke={PALSTITCH} strokeWidth={2} strokeDasharray="5 4" />
          <text x={-8} y={114} textAnchor="middle" fontFamily="Anton" fontSize={26} fill="#5a3014" opacity={0.85}>
            {o.tagText ?? "USL"}
          </text>
        </g>
      )}

      {/* nær vinge foran */}
      {wingS > 0 && <Wing id={id + "w1"} open={o.wings ?? 0} s={wingS} />}

      {/* kantlys */}
      {o.rim && (
        <g clipPath={`url(#${id}cl)`} style={{ mixBlendMode: "screen" }}>
          <path d={UPPER} fill="none" stroke={o.rim} strokeOpacity={0.35} strokeWidth={16} transform="translate(-6,0)" filter="url(#b5)" />
        </g>
      )}
    </g>
  );
};

const PALSTITCH = "#f2c14e";

const mix = (a: string, b: string, k: number) => {
  const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
  const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
  const c = pa.map((v, i) => Math.round(v + (pb[i] - v) * clamp(k)));
  return `rgb(${c[0]},${c[1]},${c[2]})`;
};

/** glansvoks der løber ned fra kraven mod tåen: rå læder bliver wheat bag en våd front med dryp-fingre */
const FINGERS: [number, number][] = [
  [70, 70], [128, 110], [176, 60], [236, 130], [300, 80], [352, 120], [420, 70], [486, 115], [548, 75], [600, 95],
];
const Drips: React.FC<{ id: string; k: number }> = ({ id, k }) => {
  const Y = -60 + k * 760;
  const pts: string[] = [];
  for (let x = -20; x <= 640; x += 6) {
    let y = Y + Math.sin(x * 0.03) * 8;
    for (const [fx, L] of FINGERS) {
      const d = (x - fx) / 11;
      y += L * Math.exp(-d * d * d * d / 2);
    }
    pts.push(`${x},${y.toFixed(1)}`);
  }
  const d = `M-20 -40 L640 -40 L${pts.reverse().join(" L")} Z`;
  return (
    <g>
      <defs>
        <linearGradient id={`${id}wet`} x1="0" y1="0" x2="0.3" y2="1">
          <stop offset="0" stopColor="#f0b866" />
          <stop offset="0.5" stopColor="#c9852f" />
          <stop offset="1" stopColor="#6e3c12" />
        </linearGradient>
      </defs>
      <path d={d} fill={`url(#${id}wet)`} opacity={0.92} />
      {/* glans på den våde front */}
      <path d={d} fill="none" stroke="#fff2c8" strokeOpacity={0.55} strokeWidth={3} />
      {FINGERS.map(([fx, L], i) => (
        <g key={i}>
          <ellipse cx={fx} cy={Y + L - 6} rx={7} ry={9} fill="#7a4212" opacity={0.55} />
          <circle cx={fx - 3} cy={Y + L - 10} r={3} fill="#fff6dc" opacity={0.85} />
        </g>
      ))}
    </g>
  );
};

/** læder-vinge syet på ved anklen; open 0..1 */
const Wing: React.FC<{ id: string; open: number; s: number; far?: boolean }> = ({ open, s, far }) => {
  const ang = lerp(-14, 62, open) + (far ? 8 : 0);
  const feathers = 6;
  return (
    <g transform={`translate(${far ? 120 : 110},${far ? 250 : 270}) scale(${s * (far ? 0.85 : 1)}) rotate(${ang})`} opacity={far ? 0.7 : 1}>
      {Array.from({ length: feathers }).map((_, i) => {
        const a = -i * lerp(3, 12, open);
        const L = 300 - i * 30;
        return (
          <g key={i} transform={`rotate(${a})`}>
            <path
              d={`M0 0 C${-L * 0.3} ${-30} ${-L * 0.8} ${-44} ${-L} ${-26} C${-L * 0.85} ${-6} ${-L * 0.4} ${14} 0 22 Z`}
              fill={far ? "#7d4a1e" : i % 2 ? "#d8a253" : "#e6b86c"}
              stroke="#5a3214"
              strokeWidth={3}
            />
            <path d={`M-8 6 C${-L * 0.4} ${-10} ${-L * 0.75} ${-22} ${-L + 16} ${-24}`} stroke={far ? "#5a3214" : PALSTITCH} strokeWidth={2} strokeDasharray="6 5" fill="none" />
          </g>
        );
      })}
      <circle cx={0} cy={6} r={16} fill="#c99536" stroke="#6a4416" strokeWidth={3} />
      <circle cx={-4} cy={2} r={4} fill="#fff3c4" />
    </g>
  );
};

/** to messingnitter som øjne + syet smil på tåen */
const Face: React.FC<{ e: number; s: number }> = ({ e, s }) => {
  const eye = (x: number, y: number, k: number) => {
    const p = clamp(k);
    const sc = p < 1 ? p * 1.25 : 1;
    return (
      <g transform={`translate(${x},${y}) scale(${sc})`}>
        <circle r={27} fill="#3a220e" opacity={0.5} />
        <circle r={22} fill="#d7a63f" />
        <circle r={22} fill="none" stroke="#fff0b8" strokeWidth={2} opacity={0.6} />
        <circle r={12} fill="#2a1608" />
        <circle cx={-6} cy={-8} r={5} fill="#fff7d6" />
      </g>
    );
  };
  const sm = clamp(s);
  return (
    <g>
      {eye(486, 404, e * 2)}
      {eye(540, 432, e * 2 - 1)}
      {sm > 0 && (
        <g fill="none" strokeLinecap="round">
          <path d={`M488 ${494 - sm * 8} Q548 ${508 + sm * 46} 598 ${474 - sm * 22}`} stroke="#4a2a10" strokeWidth={10} opacity={0.6} />
          <path d={`M488 ${494 - sm * 8} Q548 ${508 + sm * 46} 598 ${474 - sm * 22}`} stroke={PALSTITCH} strokeWidth={5} strokeDasharray="9 6" />
        </g>
      )}
    </g>
  );
};
