import React from "react";
import { AbsoluteFill } from "remotion";
import { R } from "../fin";

/**
 * Finish-pas (lyrik-videos-dk §4, efter grain): støv/hår der blinker 1-3 frames, film-flimmer,
 * svage ridser og en sjælden klat. Mørk udgave (lyse partikler), fordi kirken er mørk.
 * Grain og løftet sort lægges på i post/postfx.sh (hver frame).
 */
export const FilmFinish: React.FC<{ t: number; amt?: number }> = ({ t, amt = 1 }) => {
  const W = 1080,
    H = 1920;
  const f = Math.round(t * 30);
  const r = R(f * 31 + 5);
  // støv
  const n = Math.floor(r() * 3.2 * amt);
  const dots = Array.from({ length: n }).map((_, i) => ({ x: r() * W, y: r() * H, rr: 0.8 + r() * 2.2, o: 0.25 + r() * 0.4, i }));
  // hår (holder 3 frames)
  const hb = Math.floor(f / 3),
    rh = R(hb * 977 + 3);
  let hair: string | null = null;
  if (rh() < 0.18 * amt) {
    const x0 = rh() * W,
      y0 = rh() * H,
      l = 30 + rh() * 70;
    hair = `M${x0},${y0} C${x0 + l * 0.4},${y0 - l * 0.3 * rh()} ${x0 + l * 0.6},${y0 + l * 0.5} ${x0 + l * (rh() - 0.2)},${y0 + l}`;
  }
  // flimmer
  const rf = R(f * 613 + 11);
  const fl = (rf() - 0.5) * 2 * 0.03;
  // ridser (blokke af 6 frames), færre end gammel film – det er glas, ikke celluloid
  const scratches: string[] = [];
  for (let s = 0; s < 2; s++) {
    const b = Math.floor((f + s * 3) / 6),
      rb = R(b * 977 + s * 31);
    if (rb() < 0.22 * amt) {
      const x0 = rb() * W,
        len = (0.3 + rb() * 0.7) * H,
        y0 = rb() * (H - len),
        dr = (rb() - 0.5) * 30,
        jx = (rf() - 0.5) * 3;
      scratches.push(`M${x0 + jx},${y0} C${x0 + jx + dr * 0.3},${y0 + len * 0.3} ${x0 + jx + dr * 0.7},${y0 + len * 0.6} ${x0 + jx + dr},${y0 + len}`);
    }
  }
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {fl > 0 ? <AbsoluteFill style={{ backgroundColor: `rgba(255,248,235,${fl})`, mixBlendMode: "screen" }} /> : <AbsoluteFill style={{ backgroundColor: `rgba(0,0,0,${-fl})` }} />}
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        {dots.map((d) => (
          <circle key={d.i} cx={d.x} cy={d.y} r={d.rr} fill={`rgba(235,230,220,${d.o})`} />
        ))}
        {hair && <path d={hair} fill="none" stroke="rgba(230,225,215,.35)" strokeWidth={1.2} />}
        {scratches.map((p, i) => (
          <path key={i} d={p} fill="none" stroke="rgba(235,228,214,.16)" strokeWidth={1.4} />
        ))}
      </svg>
    </AbsoluteFill>
  );
};
