import React from "react";
import { beatPulse, clamp } from "../lib";
import { ev, L, on, onE, pulse } from "./ev";
import { BASE } from "./Room";
import { Person, LOOKS, Look } from "./Person";

export const ARTIST: Look = { skin: "#7a4e34", top: "#16161c", topKind: "hoodie", pants: "#111116", pantsKind: "track", shoes: "#e8e4da", hair: "hood", beard: true };
export const AX = 520, AY = BASE + 70, AS = 3.0;
export const MIC = { x: 700, y: AY - 214 * AS + 10 };

/** Ulvehoved-silhuet (til skyggen), lokal ramme omkring hovedet */
const BeastHead: React.FC<{ k: number }> = ({ k }) => (
  <g>
    <path
      d={`M-34,10 C-40,-20 -30,-40 -22,-${46 + 30 * k} L-10,-36 C0,-40 8,-40 14,-36 L26,-${46 + 30 * k} C32,-36 38,-20 34,0 C${40 + 50 * k},6 ${60 + 50 * k},14 ${66 + 50 * k},22 C${56 + 40 * k},32 30,32 18,28 C10,36 -10,38 -34,10Z`}
      fill="#000"
    />
  </g>
);

export const Booth: React.FC<{ t: number }> = ({ t }) => {
  const tW = ev(L.wahsh, "wahsh");
  const beast = onE(t, tW - 0.05, 0.25) * (1 - on(t, ev(L.drabt, "ik") + 0.2, 0.4));
  const eyes = beast * (0.7 + 0.3 * Math.sin(t * 9));
  const tS2 = ev(L.studie2, "studie");
  const sing = t > tS2 - 0.5 && t < ev(L.uafh, "fattig") + 1;
  const pose = sing || (t > ev(L.wahsh, "ik") - 0.3 && t < ev(L.drabt, "drabt") + 0.6) ? "mic" : "stand";
  const waves = sing ? 1 : 0;
  const lampOn = 1 - (t > ev(L.drabt, "drabt") && t < ev(L.drabt, "drabt") + 0.55 ? 0.85 : 0);
  return (
    <g>
      {/* skygge på skumvæggen (lys fra højre) */}
      <g opacity={0.55 + beast * 0.35} transform={`translate(${AX - 330},${AY - 120}) scale(${1.25 + beast * 0.15},1.15) translate(${-AX},${-AY})`}>
        <Person id="shadow" x={AX} y={AY} s={AS} pose={pose} look={{ ...ARTIST, skin: "#000", top: "#000", pants: "#000", shoes: "#000" }} t={t} rim="#000" shadowLen={0} />
        {beast > 0.02 && (
          <g transform={`translate(${AX + 6 * AS},${AY - 224 * AS}) scale(${AS * 1.1})`}>
            <BeastHead k={beast} />
          </g>
        )}
      </g>
      {eyes > 0.02 && (
        <g transform={`translate(${AX - 330 + 8 * AS * 1.4},${AY - 120 - 222 * AS * 1.15})`}>
          <circle cx={0} cy={0} r={10} fill="#ff2a2a" opacity={eyes} />
          <circle cx={40} cy={2} r={10} fill="#ff2a2a" opacity={eyes} />
          <ellipse cx={20} cy={0} rx={140} ry={80} fill="url(#rRed)" opacity={eyes * 0.6} />
        </g>
      )}
      {/* båslampe */}
      <g transform="translate(860,0)">
        <rect x={-3} y={0} width={6} height={260} fill="#222" />
        <path d="M-60,260 L60,260 L40,220 L-40,220Z" fill="#1a1a20" />
        <ellipse cx={0} cy={262} rx={56} ry={10} fill={lampOn > 0.5 ? "#fff0c8" : "#333"} />
        <path d="M-56,262 L56,262 L320,1500 L-460,1500Z" fill="url(#gLampCone)" opacity={0.45 * lampOn} style={{ mixBlendMode: "screen" }} />
      </g>
      {/* mikrofonstativ */}
      <path d={`M${MIC.x + 140},${AY + 10} L${MIC.x + 140},${MIC.y + 200} L${MIC.x + 30},${MIC.y + 40}`} stroke="#2a2a30" strokeWidth={12} fill="none" />
      <path d={`M${MIC.x + 60},${AY + 10} L${MIC.x + 140},${AY - 40} L${MIC.x + 220},${AY + 10}`} stroke="#2a2a30" strokeWidth={10} fill="none" />
      {/* kunstneren */}
      <Person id="artist" x={AX} y={AY} s={AS} pose={pose} look={ARTIST} t={t} light={1} rim="#ffb066" />
      {/* hovedtelefoner */}
      <g transform={`translate(${AX},${AY}) scale(${AS})`}>
        <path d="M-16,-226 C-14,-252 16,-252 18,-226" stroke="#0a0a0c" strokeWidth={4} fill="none" />
        <ellipse cx={-14} cy={-222} rx={6} ry={9} fill="#141418" />
        <ellipse cx={-14} cy={-222} rx={2} ry={6} fill="#3a3a44" />
      </g>
      {/* mikrofon + popfilter */}
      <g transform={`translate(${MIC.x},${MIC.y})`}>
        <rect x={-18} y={-50} width={36} height={100} rx={18} fill="#2a2a30" />
        <rect x={-18} y={-50} width={36} height={60} rx={18} fill="#8a8a94" />
        {Array.from({ length: 5 }).map((_, i) => (
          <rect key={i} x={-16} y={-44 + i * 10} width={32} height={2} fill="#3a3a44" />
        ))}
        <rect x={-12} y={-44} width={6} height={46} rx={3} fill="#fff" opacity={0.4} />
        <ellipse cx={-70} cy={-10} rx={16} ry={70} fill="#1a1a20" opacity={0.65} stroke="#2a2a30" strokeWidth={5} />
        {waves > 0 &&
          [0, 1, 2].map((i) => {
            const ph = (t * 1.6 + i / 3) % 1;
            return <ellipse key={i} cx={40 + ph * 140} cy={-10} rx={10 + ph * 40} ry={30 + ph * 110} fill="none" stroke="#ffd28a" strokeWidth={4} opacity={(1 - ph) * 0.6 * (0.5 + beatPulse(t))} />;
          })}
        {pulse(t, ev(L.studie2, "ali", 1), 0.5) > 0 && <circle r={160} fill="url(#rWarm)" opacity={pulse(t, ev(L.studie2, "ali", 1), 0.5)} />}
      </g>
    </g>
  );
};

/** Sofaen med crewet. */
export const CREW_Y = BASE + 60;
export const CREW = [
  { x: 2660, look: LOOKS.g1, id: "c1" },
  { x: 2980, look: { ...LOOKS.fb }, id: "c2" }, // Molotov
  { x: 3300, look: LOOKS.g2, id: "c3" },
];

export const Crew: React.FC<{ t: number }> = ({ t }) => {
  const tK = ev(L.kaster, "kaster");
  const throwK = clamp(Math.min((t - tK + 0.25) / 0.25, 1 - (t - tK - 1.2) / 0.5));
  const tM = ev(L.molotov, "molotov");
  const drinkK = clamp(Math.min((t - tM) / 0.4, 1 - (t - ev(L.molotov, "hennessy") - 0.8) / 0.4));
  const blaest = pulse(t, ev(L.blaest, "blæst"), 2.2);
  const nod = beatPulse(t, 7);
  const tPeng = ev(L.peng, "peeeeng");
  const pengK = clamp(Math.min((t - tPeng + 0.2) / 0.25, 1 - (t - tPeng - 1.6) / 0.5));
  return (
    <g>
      {/* sofa ryg */}
      <path d={`M2440,${CREW_Y - 470} C2440,${CREW_Y - 520} 2480,${CREW_Y - 530} 2560,${CREW_Y - 530} L3460,${CREW_Y - 530} C3540,${CREW_Y - 530} 3580,${CREW_Y - 520} 3580,${CREW_Y - 470} L3580,${CREW_Y - 200} L2440,${CREW_Y - 200}Z`} fill="#3a2418" />
      <path d={`M2440,${CREW_Y - 470} C2440,${CREW_Y - 520} 2480,${CREW_Y - 530} 2560,${CREW_Y - 530} L3460,${CREW_Y - 530} C3540,${CREW_Y - 530} 3580,${CREW_Y - 520} 3580,${CREW_Y - 470} L3580,${CREW_Y - 440} L2440,${CREW_Y - 440}Z`} fill="#fff" opacity={0.06} />
      {[2760, 3150].map((x) => (
        <path key={x} d={`M${x},${CREW_Y - 520} L${x},${CREW_Y - 280}`} stroke="#22140c" strokeWidth={6} />
      ))}
      {CREW.map((c, i) => {
        const pose = i === 0 && throwK > 0 ? "sitthrow" : i === 1 && drinkK > 0 ? "sitdrink" : (i === 2 || i === 0) && pengK > 0 ? "sitthrow" : "sit";
        const k = i === 0 ? Math.max(throwK, pengK) : i === 1 ? drinkK : pengK;
        return (
          <g key={c.id} transform={`translate(0,${nod * (i === 1 ? 4 : 6)})`}>
            <Person id={c.id} x={c.x} y={CREW_Y} s={2.85} pose={pose} look={c.look} t={t + i} k={k} light={-1} rim="#ffc27a" />
            {i === 1 && (
              <g transform={`translate(${c.x + (pose === "sitdrink" ? 20 + (66 - 20) * (1 - k) : 66) * 2.85},${CREW_Y + (pose === "sitdrink" ? -104 - (206 - 104) * k : -104) * 2.85 - 30})`}>
                <path d="M-26,0 L-30,-80 L30,-80 L26,0Z" fill="#d8e4f0" opacity={0.35} />
                <path d={`M-26,0 L-28,${-60 + 40 * clamp((t - ev(L.molotov, "suger")) / 0.8)} L28,${-60 + 40 * clamp((t - ev(L.molotov, "suger")) / 0.8)} L26,0Z`} fill="#a8561a" opacity={0.9} />
                <rect x={-30} y={-82} width={60} height={4} fill="#fff" opacity={0.4} />
              </g>
            )}
          </g>
        );
      })}
      {/* sofa sæde + armlæn (foran ben/hofte) */}
      <path d={`M2440,${CREW_Y - 300} L3580,${CREW_Y - 300} L3600,${CREW_Y - 150} L2420,${CREW_Y - 150}Z`} fill="#4a2e1e" opacity={0.0} />
      <rect x={2380} y={CREW_Y - 420} width={110} height={360} rx={40} fill="#432a1c" />
      <rect x={3530} y={CREW_Y - 420} width={110} height={360} rx={40} fill="#3a2418" />
      <rect x={2380} y={CREW_Y - 420} width={110} height={20} rx={10} fill="#fff" opacity={0.08} />
      <rect x={2420} y={CREW_Y - 90} width={1200} height={50} fill="#22140c" />
      {/* røgsky over crewet */}
      {[0, 1, 2, 3].map((i) => (
        <ellipse
          key={i}
          cx={2700 + i * 260 + Math.sin(t * 0.5 + i) * 60}
          cy={CREW_Y - 760 - i * 40 - blaest * 120}
          rx={260 + blaest * 260}
          ry={140 + blaest * 120}
          fill="url(#rSmoke)"
          opacity={0.25 + blaest * 0.6}
        />
      ))}
    </g>
  );
};
