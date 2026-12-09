import React from "react";
import { SceneProps } from "./types";
import { Smoke, camT } from "../ab/parts";
import { BigEye } from "../ab/Eye";
import { WORDS } from "../data/timing";
import { at, clamp, easeIn, kf, pulse } from "../lib";

const SYNS = WORDS.filter((w) => w.l === 4 && w.w.toLowerCase().startsWith("syn")).map((w) => w.t);

/** 4 · ØJET – "Røgskyer slører mit syn, syn, syn, syn, syn": hans øje, røgen driver forbi, hvert SYN = blink + sløring + ekko. */
export const S04Oejet: React.FC<SceneProps> = ({ t, lt, d }) => {
  const tSl = at("slører", 4);
  let blink = 0;
  let blur = clamp((t - tSl) / 1.2) * 3;
  let echo = 0;
  SYNS.forEach((s, i) => {
    const p = pulse(t, s, 0.22);
    blink = Math.max(blink, t >= s && t < s + 0.16 ? 1 - Math.abs((t - s) / 0.08 - 1) : 0);
    blur += p * (4 + i * 1.5);
    if (t >= s) echo = i + 1;
  });
  const open = 1 - clamp(blink);
  const dive = easeIn((lt - (d - 0.7)) / 0.7); // ind i pupillen
  const z = kf(lt, [[0, 1.0], [d - 0.7, 1.12]]) * (1 + dive * 9);
  const smokeK = clamp((t - at("Røgskyer", 4) + 0.3) / 1.0);
  return (
    <g>
      <defs>
        <filter id="s4blur" x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation={blur} />
        </filter>
      </defs>
      <rect width={1080} height={1920} fill="#14081c" />
      <g transform={camT(540, 1180, z, 1)}>
        <g filter={blur > 0.3 ? "url(#s4blur)" : undefined}>
          {/* ekko-kopier (synet dobbelt) */}
          {Array.from({ length: Math.min(echo, 4) }).map((_, i) => (
            <g key={i} opacity={0.22} transform={`translate(${(i % 2 ? 1 : -1) * (30 + i * 22)},${i * 6})`}>
              <BigEye x={540} y={1180} w={980} open={open} id={`s4e${i}`} t={t} reflect={false} />
            </g>
          ))}
          <BigEye x={540} y={1180} w={980} open={open} id="s4e" t={t} shadow="#7a2a8a" />
        </g>
      </g>
      {/* røgen driver ind foran øjet */}
      {Array.from({ length: 8 }).map((_, i) => {
        const sp = 60 + i * 14;
        const x = ((i * 260 + lt * sp) % 1700) - 300;
        return <Smoke key={i} n={i % 3 === 0 ? "smokeV" : i % 2 ? "smoke0" : "smoke1"} x={x} y={900 + ((i * 173) % 700)} s={600 + (i % 3) * 200} o={smokeK * (0.28 + 0.06 * (i % 3)) * (1 - dive)} rot={i * 40 + lt * 12} />;
      })}
      {dive > 0 && <rect width={1080} height={1920} fill="#050208" opacity={clamp(dive * 1.4 - 0.3)} />}
    </g>
  );
};
