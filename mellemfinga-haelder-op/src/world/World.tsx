import React from "react";
import { Shell, StreetWindow, WallStuff } from "./Room";
import { Desk } from "./Desk";
import { Booth, Crew } from "./Booth";
import { Money } from "./Money";
import { ev, L, on, pulse } from "./ev";
import { clamp } from "../lib";

export const World: React.FC<{ t: number }> = ({ t }) => {
  const tSed = ev(L.kaster, "sedler");
  const rain = clamp((t - tSed) / 1.2) * (t > ev(L.okay, "okay", 1) + 3 ? 0.5 : 1) + on(t, ev(L.peng, "peeeeng"), 0.3) * 0.5;
  const gold = Math.max(pulse(t, ev(L.gadeplan, "rig"), 1.4), on(t, ev(L.peng, "peeeeng"), 0.3) * 0.6);
  const tD = ev(L.drabt, "drabt");
  const dark = t > tD - 0.02 && t < tD + 0.55 ? 1 : 0;
  return (
    <g>
      <Shell t={t} dark={dark} />
      <StreetWindow t={t} rain={rain} gold={gold} />
      <WallStuff t={t} />
      <Booth t={t} />
      <Crew t={t} />
      <Desk t={t} />
      <Money t={t} />
      {/* rum-dis */}
      <rect x={-1200} y={-200} width={6000} height={2200} fill="url(#gHaze)" opacity={0.6} />
      {dark > 0 && (
        <g>
          <rect x={-2000} y={-2000} width={8000} height={6000} fill="#020103" opacity={0.92} />
        </g>
      )}
    </g>
  );
};
