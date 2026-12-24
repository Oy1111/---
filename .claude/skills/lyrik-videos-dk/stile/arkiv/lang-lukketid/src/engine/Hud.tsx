import React from "react";
import { AbsoluteFill } from "remotion";
import { C, clamp, easeInOut, lerp } from "../lib";

const MONO = "SpaceMono, monospace";

/** Kamerasøger: hjørnebeslag, BULB-timer (tid siden lukkeren åbnede), billednummer, eksponeringsskala. */
export const Hud: React.FC<{ t: number; shotStart: number; shotNo: number; red?: number; ev?: number; op?: number }> = ({ t, shotStart, shotNo, red = 0, ev = 0, op = 1 }) => {
  const exp = Math.max(0, t - shotStart);
  const race = red > 0 ? exp * (1 + red * 25) : exp;
  const mm = Math.floor(race / 60);
  const ss = race % 60;
  const timer = `${String(mm).padStart(2, "0")}:${ss.toFixed(1).padStart(4, "0")}`;
  const blink = Math.floor(t * 2) % 2 === 0;
  const col = red > 0.5 ? C.red : C.cream;
  const br = (x: number, y: number, sx: number, sy: number) => (
    <path d={`M${x},${y + sy * 70}L${x},${y}L${x + sx * 70},${y}`} fill="none" stroke={C.cream} strokeWidth={4} opacity={0.55} />
  );
  const marker = lerp(540, 540 + ev * 150, 1);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: op }}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {br(48, 48, 1, 1)}
        {br(1032, 48, -1, 1)}
        {br(48, 1872, 1, -1)}
        {br(1032, 1872, -1, -1)}
        {/* eksponeringsskala */}
        <g opacity={0.6}>
          {Array.from({ length: 13 }).map((_, i) => {
            const x = 540 + (i - 6) * 50;
            const big = (i - 6) % 3 === 0;
            return <line key={i} x1={x} y1={1806} x2={x} y2={big ? 1782 : 1794} stroke={C.cream} strokeWidth={3} />;
          })}
          <path d={`M${marker - 12},1822 L${marker + 12},1822 L${marker},1808Z`} fill={red > 0.5 ? C.red : C.amber} />
        </g>
      </svg>
      <div style={{ position: "absolute", left: 86, top: 70, fontFamily: MONO, fontSize: 30, color: col, opacity: 0.85, letterSpacing: 1, display: "flex", alignItems: "center", gap: 14 }}>
        <span style={{ width: 18, height: 18, borderRadius: 9, background: C.red, opacity: blink ? 1 : 0.25, boxShadow: "0 0 12px #ff2e43" }} />
        BULB {timer}
      </div>
      <div style={{ position: "absolute", right: 86, top: 70, fontFamily: MONO, fontSize: 28, color: C.cream, opacity: 0.6, letterSpacing: 1 }}>
        f/8 · ISO 100
      </div>
      <div style={{ position: "absolute", left: 86, bottom: 76, fontFamily: MONO, fontSize: 28, color: C.cream, opacity: 0.6 }}>
        Nº {String(shotNo).padStart(3, "0")}
      </div>
      <div style={{ position: "absolute", right: 86, bottom: 76, fontFamily: MONO, fontSize: 28, color: C.cream, opacity: 0.6, display: "flex", alignItems: "center", gap: 10 }}>
        <span style={{ display: "inline-block", width: 44, height: 22, border: `3px solid ${C.cream}`, borderRadius: 4, position: "relative" }}>
          <span style={{ position: "absolute", left: 3, top: 3, bottom: 3, width: 26, background: C.cream }} />
        </span>
        RAW
      </div>
    </AbsoluteFill>
  );
};

/** Blænde-iris: 7 lameller der lukker (k: 0 = åben, 1 = lukket). */
export const Iris: React.FC<{ k: number }> = ({ k }) => {
  if (k <= 0.001) return null;
  const n = 7;
  const R = 1150;
  const r = lerp(R, 0, easeInOut(k));
  const twist = k * 40;
  const blades: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * 360 + twist;
    blades.push(
      <g key={i} transform={`translate(540,960) rotate(${a})`}>
        <path d={`M-1400,${r} L1400,${r} L1400,${r + 2400} L-1400,${r + 2400}Z`} fill="url(#gBlade)" stroke="#5a5e6a" strokeWidth={3} transform={`rotate(${-14})`} />
      </g>,
    );
  }
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <svg width={1080} height={1920}>
        <defs>
          <linearGradient id="gBlade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#3b3f4a" />
            <stop offset="0.03" stopColor="#1a1c22" />
            <stop offset="1" stopColor="#07080b" />
          </linearGradient>
        </defs>
        {blades}
        {k > 0.2 && <circle cx={540} cy={960} r={Math.max(0, r)} fill="none" stroke="#9aa3b5" strokeOpacity={0.25 * clamp(k * 2)} strokeWidth={2} />}
      </svg>
    </AbsoluteFill>
  );
};
