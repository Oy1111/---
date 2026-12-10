import React from "react";
import { at, BEATS } from "../data/timing";
import { backOut, clamp, easeOut, pulseAt } from "../lib";
import { camKeys, CK, Par, Sparks } from "../world/fx";
import { Hammer } from "../world/props";
import { BenchSet, BOOT_X, BOOT_Y } from "./Bench";

const BX = -150; // støvlen rykket til venstre

/** beat-kurve: 1 på hvert slag, falder hurtigt */
const beatEnv = (t: number, from: number) => {
  let e = 0;
  for (const b of BEATS) {
    if (b < from || b > t) continue;
    e = Math.max(e, Math.exp(-(t - b) * 7));
  }
  return e;
};

/** kassettebånd (generisk); lokalt 0,0 = midte */
const Tape: React.FC<{ label: string; s?: number; r?: number; spin?: number; color?: string }> = ({ label, s = 1, r = 0, spin = 0, color = "#1c1c22" }) => (
  <g transform={`rotate(${r}) scale(${s})`}>
    <rect x={-120} y={-76} width={240} height={152} rx={12} fill={color} />
    <rect x={-120} y={-76} width={240} height={10} rx={5} fill="#fff" opacity={0.12} />
    <rect x={-100} y={-62} width={200} height={70} rx={6} fill="#f2ead8" />
    <rect x={-100} y={-62} width={200} height={16} fill="#c8402a" />
    <text x={0} y={-6} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#1a1008">
      {label}
    </text>
    <rect x={-62} y={16} width={124} height={40} rx={20} fill="#0a0a0c" />
    {[-36, 36].map((cx) => (
      <g key={cx} transform={`translate(${cx},36) rotate(${spin * (cx > 0 ? 1 : 1.3)})`}>
        <circle r={16} fill="#e8e0cc" />
        {[0, 60, 120, 180, 240, 300].map((a) => (
          <rect key={a} x={-2} y={-14} width={4} height={6} fill="#1a1a1a" transform={`rotate(${a})`} />
        ))}
      </g>
    ))}
    <path d="M-80 76 L-70 56 L70 56 L80 76 Z" fill="#000" opacity={0.25} />
  </g>
);

/** radio/kassettebåndoptager (generisk, intet mærke); lokalt: bund-midte */
const Boombox: React.FC<{ env: number; t: number; label: string; labelK: number; eject: number }> = ({ env, t, label, labelK, eject }) => {
  const sp = 1 + env * 0.08;
  return (
    <g>
      <ellipse cx={0} cy={6} rx={250} ry={22} fill="#000" opacity={0.55} filter="url(#b8)" />
      {/* håndtag */}
      <path d="M-150 -270 L-150 -330 C-150 -350 150 -350 150 -330 L150 -270" stroke="#2a2a30" strokeWidth={18} fill="none" />
      <rect x={-240} y={-280} width={480} height={280} rx={26} fill="#2a2b31" />
      <rect x={-240} y={-280} width={480} height={20} rx={10} fill="#fff" opacity={0.1} />
      <rect x={-240} y={-280} width={480} height={280} rx={26} fill="url(#gLampPool)" opacity={0.25} />
      {/* højttalere */}
      {[-150, 150].map((x) => (
        <g key={x} transform={`translate(${x},-120)`}>
          <circle r={88} fill="#141418" />
          <circle r={84} fill="none" stroke="#5a5c66" strokeWidth={3} />
          <g transform={`scale(${sp})`}>
            <circle r={66} fill="#22232a" />
            <circle r={40} fill="#30323a" />
            <circle r={16} fill="#5a5c66" />
            <circle cx={-6} cy={-6} r={5} fill="#c9ccd2" opacity={0.6} />
          </g>
        </g>
      ))}
      {/* VU-metre */}
      {[-40, 40].map((x, i) => {
        const a = -50 + 100 * Math.min(1, env * (0.8 + i * 0.25) + 0.08 * Math.sin(t * 31 + i));
        return (
          <g key={x} transform={`translate(${x},-232)`}>
            <rect x={-34} y={-30} width={68} height={40} rx={4} fill="#f2e2b0" />
            <rect x={-34} y={-30} width={68} height={40} rx={4} fill="#ffcf6a" opacity={0.35 + env * 0.5} />
            <path d="M-24 0 A26 26 0 0 1 24 0" stroke="#5a3a18" strokeWidth={2} fill="none" />
            <path d="M14 -16 A26 26 0 0 1 24 0" stroke="#c8402a" strokeWidth={4} fill="none" />
            <line x1={0} y1={6} x2={0} y2={-24} stroke="#1a1008" strokeWidth={2.5} transform={`rotate(${a},0,6)`} />
          </g>
        );
      })}
      {/* kassettedæk */}
      <rect x={-62} y={-190} width={124} height={140} rx={8} fill="#111114" />
      <g transform={`translate(0,${-120 - eject * 90})`}>
        <g transform="scale(0.46)">
          <Tape label="KAY · BEAT" spin={t * 400} />
        </g>
      </g>
      <rect x={-62} y={-190} width={124} height={140} rx={8} fill="#9cc0ff" opacity={0.08} />
      {/* tape-mærkat "KAY" */}
      {labelK > 0 && (
        <g transform={`translate(0,-30) rotate(-4) scale(${backOut(clamp(labelK), 2)})`}>
          <rect x={-90} y={-22} width={180} height={44} fill="#e8dcb8" opacity={0.95} />
          <text x={0} y={12} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize={34} fill="#1a1008">
            {label}
          </text>
        </g>
      )}
      {/* knapper */}
      {[-200, -170, 170, 200].map((x) => (
        <rect key={x} x={x - 10} y={-264} width={20} height={14} rx={3} fill="#5a5c66" />
      ))}
    </g>
  );
};

/** vækkeur med to klokker; hands i omdrejninger */
const AlarmClock: React.FC<{ spin: number; ring: number }> = ({ spin, ring }) => {
  const rr = Math.sin(ring * 60) * 8 * Math.min(1, ring * 4) * (ring > 0 ? 1 : 0);
  return (
    <g transform={`rotate(${rr})`}>
      <ellipse cx={0} cy={4} rx={110} ry={14} fill="#000" opacity={0.5} filter="url(#b5)" />
      <path d="M-70 -10 L-90 10 M70 -10 L90 10" stroke="#8a6a2a" strokeWidth={10} strokeLinecap="round" />
      {[-70, 70].map((x) => (
        <g key={x} transform={`translate(${x},-190) rotate(${x > 0 ? 30 : -30})`}>
          <path d="M-36 10 C-36 -34 36 -34 36 10 Z" fill="#d9a43a" />
          <path d="M-28 0 C-24 -20 -6 -26 4 -24" stroke="#fff3c0" strokeWidth={4} fill="none" opacity={0.7} />
        </g>
      ))}
      <rect x={-4} y={-230} width={8} height={40} fill="#8a6a2a" />
      <circle cx={0} cy={-100} r={100} fill="#b8862a" />
      <circle cx={0} cy={-100} r={86} fill="#f4efe2" />
      {Array.from({ length: 12 }).map((_, i) => (
        <rect key={i} x={-3} y={-180} width={6} height={i % 3 ? 10 : 18} fill="#2a1a10" transform={`rotate(${i * 30},0,-100)`} />
      ))}
      <line x1={0} y1={-100} x2={0} y2={-148} stroke="#1a1008" strokeWidth={7} strokeLinecap="round" transform={`rotate(${spin * 30 + 330},0,-100)`} />
      <line x1={0} y1={-100} x2={0} y2={-168} stroke="#1a1008" strokeWidth={4} strokeLinecap="round" transform={`rotate(${spin * 360},0,-100)`} />
      <circle cx={0} cy={-100} r={8} fill="#c8402a" />
      <path d="M-60 -160 C-40 -176 -10 -184 10 -182" stroke="#fff" strokeWidth={8} fill="none" opacity={0.4} />
    </g>
  );
};

/** S11: "Kay på det beat og jeg lagde en sang, 2 timer senere, vi har 3 sange, what?" */
export const S11Beat: React.FC<{ t: number }> = ({ t }) => {
  const tKay = at(12, "Kay");
  const tBeat = at(12, "beat");
  const tSang = at(12, "sang");
  const t2 = at(12, "2");
  const tSen = at(12, "senere");
  const t3 = at(12, "3");
  const tSange = at(12, "sange");
  const tW = at(12, "what");
  const BB_X = 840;
  const BB_Y = 1470;
  const keys: CK[] = [
    [46.0, 850, 1330, 1.55],
    [tBeat, 840, 1350, 1.5],
    [tSang - 0.1, 780, 1420, 1.3],
    [t2, 900, 1240, 1.7],
    [tSen + 0.1, 880, 1280, 1.55],
    [49.0, 560, 1420, 1.04],
    [tW - 0.08, 540, 1400, 1.0],
    [tW + 0.06, 600, 1350, 2.25],
    [50.55, 610, 1345, 2.4],
  ];
  const c = camKeys(t, keys, 0.7);
  const env = beatEnv(t, 46.4) * (t > tBeat - 0.3 ? 1 : 0.5);
  const wd = t - tW;
  const shake = (wd > 0 && wd < 0.4 ? Math.exp(-wd * 8) * 26 : 0) + env * 4;
  c.sx = Math.sin(t * 89) * shake;
  c.sy = Math.cos(t * 71) * shake;
  // hammerslag på hvert beat fra "beat"
  let ham = 40;
  for (const b of BEATS) {
    if (b < tBeat - 0.05 || b > 49.0) continue;
    const d = t - (b - 0.12);
    if (d >= 0 && d < 0.5) ham = d < 0.12 ? 40 - (d / 0.12) * 58 : -18 + Math.min(1, (d - 0.12) / 0.3) * 58;
  }
  const hits = BEATS.filter((b) => b >= tBeat - 0.05 && b <= 49.0);
  const eject = clamp((t - tSang + 0.1) / 0.12) * (1 - clamp((t - tSang - 0.05) / 0.05));
  // kassetter på forkanten af bænken
  const tapes = [
    { t0: tSang, label: "SANG 1", x: 300, r: -8, c: "#1c1c22" },
    { t0: t3 - 0.02, label: "SANG 2", x: 520, r: 4, c: "#3a1c14" },
    { t0: tSange - 0.05, label: "SANG 3", x: 740, r: -3, c: "#14243a" },
  ];
  const spin = t < t2 ? 0 : Math.pow(clamp((t - t2) / (tSen - t2 + 0.1)), 1.4) * 24;
  const ring = t > tSen - 0.05 && t < tSen + 0.9 ? t - tSen + 0.05 : 0;
  const what = easeOut(clamp(wd / 0.12));
  return (
    <g>
      <BenchSet
        t={t}
        cam={c}
        boot={{ tone: 1, wings: wd > 0 ? 1.05 : 0.5 + env * 0.3, wingAmt: 1.3, eyes: 1, smile: wd > 0 ? 0 : 1, laced: 1, rim: "#ffcf7a" }}
        bootX={BX}
        bootY={-env * 26 - (wd > 0 ? 40 * Math.exp(-wd * 3) : 0)}
        bootR={env * (Math.floor(t * 2) % 2 ? 3 : -3)}
        swing={env * 3}
        warm={env * 0.4 + pulseAt(t, tW, 3) * 0.5}
        showTin={false}
        noHammer
        extra={
          <g>
            <g transform={`translate(${BB_X},${BB_Y}) scale(0.92)`}>
              <Boombox env={env} t={t} label="KAY" labelK={(t - tKay + 0.05) / 0.2} eject={eject} />
            </g>
            <g transform={`translate(${BB_X + 120},${BB_Y - 300}) scale(0.62)`}>
              <AlarmClock spin={spin} ring={ring} />
            </g>
          </g>
        }
      />
      <Par c={c} p={1}>
        {/* kassetter der lander */}
        {tapes.map((tp, i) => {
          const k = clamp((t - tp.t0) / 0.3);
          if (k <= 0) return null;
          const fromX = i === 0 ? BB_X : tp.x;
          const fromY = i === 0 ? BB_Y - 260 : 900;
          const x = fromX + (tp.x - fromX) * easeOut(k);
          const arc = i === 0 ? -Math.sin(k * Math.PI) * 260 : 0;
          const y = fromY + (1770 - fromY) * (i === 0 ? easeOut(k) : k * k) + arc;
          return (
            <g key={i} transform={`translate(${x},${y})`}>
              <ellipse cx={0} cy={70} rx={130} ry={14} fill="#000" opacity={0.5 * k} filter="url(#b5)" />
              <Tape label={tp.label} s={0.9} r={tp.r * k + (1 - k) * 40} color={tp.c} />
            </g>
          );
        })}
        {hits.map((h, i) => (
          <Sparks key={i} t={t} t0={h} x={720} y={1690} n={10} seed={i + 20} power={0.5} />
        ))}
        {/* hammer i handske fra højre */}
        {t < 49.1 && (
          <g transform={`translate(1110,1560) rotate(${ham})`}>
            <g transform="translate(-300,0)">
              <Hammer x={0} y={0} s={1.1} />
            </g>
            <path d="M40 -70 L700 -90 L700 90 L40 70 Z" fill="#15161c" />
            <path d="M40 -70 L700 -90 L700 -70 L40 -52 Z" fill="#ffb85c" opacity={0.25} />
            <rect x={-48} y={-50} width={120} height={100} rx={36} fill="#2a1a10" />
            {[-30, -6, 18, 42].map((x) => (
              <rect key={x} x={x - 12} y={-58} width={24} height={34} rx={12} fill="#3a2516" />
            ))}
            <rect x={-60} y={-8} width={44} height={30} rx={15} fill="#3a2516" />
          </g>
        )}
        {/* WHAT?: O-mund + spørgsmålstegn */}
        {wd > 0 && (
          <g>
            <g transform={`translate(${BOOT_X + BX + 548},${BOOT_Y + 498 - 40 * Math.exp(-wd * 3)}) scale(${backOut(clamp(wd / 0.15), 2.5)})`}>
              <ellipse rx={24} ry={30} fill="#2a1608" />
              <ellipse rx={24} ry={30} fill="none" stroke="#f2c14e" strokeWidth={4} strokeDasharray="7 5" />
            </g>
            {["?", "!", "?"].map((q, i) => (
              <text
                key={i}
                x={BOOT_X + BX + 470 + i * 90}
                y={BOOT_Y + 300 - what * (60 + i * 30)}
                textAnchor="middle"
                fontFamily="Anton"
                fontSize={90 + i * 10}
                fill="#f2c14e"
                opacity={what}
                transform={`rotate(${(i - 1) * 14},${BOOT_X + BX + 470 + i * 90},${BOOT_Y + 300})`}
              >
                {q}
              </text>
            ))}
          </g>
        )}
      </Par>
      {pulseAt(t, tW, 7) > 0.01 && <rect width={1080} height={1920} fill="#fff2d0" opacity={pulseAt(t, tW, 7) * 0.4} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
