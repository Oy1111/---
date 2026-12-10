import React from "react";
import { AbsoluteFill } from "remotion";
import { C, P2, clamp, easeOut, inv, lerp } from "../lib";
import { Cam, Frame, SP } from "../engine/Scene";
import { Bokeh, Moon, StarTrails, Trail } from "../engine/Light";

const ANTON = "Anton, Impact, sans-serif";
const PLAY = "Playfair, Georgia, serif";

/** Outro: SMÅTING skrives med en lyspen i natteluften → MAS → LIKE / FØLG / SKRIV */
export const Outro: React.FC<SP> = ({ lt }) => {
  const k = (a: number, d = 0.4) => easeOut((lt - a) / d);
  const write = clamp((lt - 0.35) / 1.0);
  const swoosh = (u: number): P2 => [lerp(150, 940, u), 975 + Math.sin(u * Math.PI * 1.2) * -26 + u * 10];
  const rows: [string, string, string, string][] = [
    ["♥", "LIKE", "hvis den ramte", C.red],
    ["✓", "FØLG", "for mere", C.cream],
    ["💬", "SKRIV", "hvad du synes", C.cream],
  ];
  const fl = 0.92 + 0.08 * Math.sin(lt * 21) * Math.sin(lt * 7);
  return (
    <AbsoluteFill>
      <Frame>
        <Cam c={{ z: 1.06 + lt * 0.015, x: 540, y: 980 }}>
          <rect x={-200} y={-200} width={1480} height={2320} fill="#04060c" />
          <StarTrails px={540} py={250} t={6 + lt * 2} n={140} rMax={1700} op={0.5} />
          <Moon x={540} y={250} r={22} op={0.55} />
          <g filter="url(#dof6)" opacity={0.7}>
            {Array.from({ length: 22 }).map((_, i) => (
              <Bokeh key={i} x={((i * 271) % 1180) - 50} y={1500 + ((i * 113) % 420)} r={30 + ((i * 17) % 50)} color={i % 3 === 0 ? C.red : i % 3 === 1 ? C.sodium : "#bcd6ff"} op={0.3} />
            ))}
          </g>
          <Trail fn={swoosh} u0={0} u1={clamp((lt - 1.0) / 0.5)} w={8} color={C.amber} glow={1.6} head={lt < 1.5} />
        </Cam>
      </Frame>
      {/* titlen skrevet med lys */}
      <div style={{ position: "absolute", top: 680, width: "100%", textAlign: "center" }}>
        <div style={{ position: "relative", display: "inline-block" }}>
          <span
            style={{
              fontFamily: ANTON,
              fontSize: 230,
              color: "#fffaf0",
              WebkitTextStroke: `3px ${C.gold}`,
              textShadow: `0 0 14px ${C.gold}, 0 0 40px ${C.gold}, 0 0 90px ${C.amber}, 0 8px 30px rgba(0,0,0,.8)`,
              clipPath: `inset(-40% ${(1 - write) * 100}% -40% -10%)`,
              opacity: fl,
              letterSpacing: 6,
            }}
          >
            SMÅTING
          </span>
          {write > 0 && write < 1 && (
            <div style={{ position: "absolute", left: `${write * 100}%`, top: "50%", width: 0, height: 0 }}>
              <div style={{ position: "absolute", left: -70, top: -70, width: 140, height: 140, borderRadius: 70, background: `radial-gradient(circle, #fff 0%, ${C.gold} 20%, transparent 70%)` }} />
            </div>
          )}
        </div>
      </div>
      <div style={{ position: "absolute", top: 520, width: "100%", textAlign: "center", opacity: k(1.1, 0.5) }}>
        <div style={{ fontFamily: ANTON, fontSize: 96, color: C.cream, letterSpacing: 52, paddingLeft: 52, textShadow: "0 6px 20px #000" }}>MAS</div>
        <div style={{ width: 160 * k(1.2, 0.5), height: 5, background: C.amber, margin: "8px auto 0", boxShadow: `0 0 14px ${C.amber}` }} />
      </div>
      {rows.map(([ic, a, b, col], i) => (
        <div
          key={i}
          style={{ position: "absolute", left: 170 - (1 - k(2.0 + i * 0.3)) * 40, top: 1090 + i * 150, display: "flex", alignItems: "center", gap: 30, opacity: k(2.0 + i * 0.3) }}
        >
          <div
            style={{
              width: 92,
              height: 92,
              borderRadius: 46,
              border: `4px solid ${col}`,
              color: col,
              fontSize: 46,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              boxShadow: `0 0 16px ${col}88`,
            }}
          >
            {ic}
          </div>
          <div style={{ fontFamily: ANTON, fontSize: 110, color: C.cream, textShadow: "0 4px 16px #000" }}>{a}</div>
          <div style={{ fontFamily: PLAY, fontStyle: "italic", fontSize: 50, color: C.sodium, marginTop: 20 }}>{b}</div>
        </div>
      ))}
      <div style={{ position: "absolute", width: "100%", textAlign: "center", top: 1560, fontFamily: PLAY, fontStyle: "italic", fontSize: 46, color: "#a9a3b8", opacity: k(3.1, 0.5) }}>
        og ønsk det næste nummer
      </div>
      {void inv}
    </AbsoluteFill>
  );
};
