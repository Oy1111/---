import React from "react";
import { Sky, Fog } from "./Sky";
import { Sea } from "./Sea";
import { Yacht, BOW, deckY } from "./Yacht";
import { TL } from "../data/events";
import { rnd, smooth } from "../lib";

/** Sprøjt ved stævnen, når båden "strider mod" og når vinden fylder sejlene */
const Spray: React.FC<{ t: number }> = ({ t }) => {
  const a = smooth((t - TL.sejl) / 0.6) * (1 - smooth((t - TL.sejl - 2.5) / 1)) * 0.6 + smooth((t - TL.stride + 0.2) / 0.4) * (1 - smooth((t - TL.stride - 2) / 0.8));
  if (a <= 0.01) return null;
  const bx = BOW + 80, by = deckY(BOW + 80, 0.6) + 250;
  return (
    <g opacity={a}>
      {Array.from({ length: 40 }).map((_, i) => {
        const life = (t * 1.6 + rnd(`sp${i}`)) % 1;
        const ang = -Math.PI * (0.55 + rnd(`sa${i}`) * 0.4);
        const v = 260 + rnd(`sv${i}`) * 320;
        const x = bx + Math.cos(ang) * v * life;
        const y = by + Math.sin(ang) * v * life + 420 * life * life;
        return <circle key={i} cx={x} cy={y} r={(3 + rnd(`sr${i}`) * 6) * (1 - life * 0.6)} fill="#dbe8f6" opacity={(1 - life) * 0.85} />;
      })}
      <ellipse cx={bx - 20} cy={by + 20} rx={160} ry={34} fill="#c9d8ea" opacity={0.25} />
    </g>
  );
};

export const World: React.FC<{ t: number; frame: number }> = ({ t, frame }) => (
  <g>
    <Sky t={t} />
    <Sea t={t} frame={frame} />
    <Yacht t={t} frame={frame} />
    <Spray t={t} />
    <Fog t={t} />
  </g>
);
