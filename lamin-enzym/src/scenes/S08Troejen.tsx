import React from "react";
import { SceneProps } from "./types";
import { Sparkle, camT } from "../ab/parts";
import { HoodieBack, PRINT } from "../ab/Hoodie";
import { PrintArt } from "../ab/PrintArt";
import { AirbrushGun } from "../ab/Gun";
import { Heart } from "../ab/People";
import { at, ap, clamp, easeInOut, easeOut, kf, lerp, pulse, rnd } from "../lib";

const HX = 540;
const HY = 1250;
const HS = 1.12;

/** 8 · TRØJEN – "Du ved, jeg elsker at se dig i min trøje": hende bagfra i hans hoodie; ELSKER = hjerte sprøjtes på; TRØJE = trykket lyser op. */
export const S08Troejen: React.FC<SceneProps> = ({ t, lt }) => {
  const tE = at("elsker", 8);
  const tT = at("trøje", 8);
  const heartK = easeOut(clamp((t - tE + 0.05) / 0.45));
  const glow = ap(t, tT, 0.25) * (0.7 + 0.3 * Math.sin(t * 9));
  const flash = pulse(t, tT, 0.5);
  const z = kf(t, [[tE - 0.9, 1.08], [tE, 1.02], [tT - 0.2, 1.04], [tT + 0.4, 1.22]], easeInOut);
  const cy = kf(t, [[tE - 0.9, 930], [tE, 1000], [tT - 0.2, 1150], [tT + 0.4, 1420]], easeInOut);
  // hjertet sprayes på øverste højre hjørne af trykket
  const hx = HX + (PRINT.x + PRINT.w - 10) * HS;
  const hy = HY + (PRINT.y + 40) * HS;
  const gunIn = easeOut(clamp((t - tE + 0.5) / 0.4)) * (1 - easeInOut(clamp((t - tE - 0.55) / 0.4)));
  return (
    <g>
      <defs>
        <radialGradient id="s8bg" cx="0.5" cy="0.35" r="0.8">
          <stop offset="0" stopColor="#3a1f6a" />
          <stop offset="0.6" stopColor="#1a0e34" />
          <stop offset="1" stopColor="#07040e" />
        </radialGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#s8bg)" />
      {/* bykyslys-bokeh bag hende (vinduet) */}
      <g transform={camT(540, cy, z, 0.3)}>
        {Array.from({ length: 34 }).map((_, i) => (
          <circle key={i} cx={rnd("bk" + i) * 1300 - 110} cy={200 + rnd("bky" + i) * 1500} r={20 + rnd("bkr" + i) * 60} fill={["#ff8fc8", "#ffcf8a", "#7cc4ff", "#c58cff"][i % 4]} opacity={0.18 + 0.12 * Math.sin(t * 2 + i)} filter="url(#b8)" />
        ))}
      </g>
      <g transform={camT(540, cy, z, 1)}>
        <HoodieBack x={HX} y={HY} s={HS} id="s8h" t={t} glow={glow}>
          <PrintArt t={t} id="s8p" glow={glow} />
        </HoodieBack>
        {/* sprøjtet hjerte */}
        {heartK > 0 && (
          <g>
            <circle cx={hx} cy={hy} r={160 * heartK} fill="url(#rGlowP)" opacity={0.6 * heartK} />
            <Heart x={hx} y={hy} s={230 * (0.6 + 0.4 * heartK)} o={heartK} id="s8hr" rot={12} />
            {Array.from({ length: 16 }).map((_, i) => (
              <circle key={i} cx={hx + (rnd("hs" + i) - 0.5) * 300 * heartK} cy={hy + (rnd("hsy" + i) - 0.5) * 260 * heartK} r={2 + rnd("hsr" + i) * 5} fill="#ff6fae" opacity={0.7 * heartK} />
            ))}
          </g>
        )}
        {gunIn > 0.01 && <AirbrushGun x={lerp(1300, hx + 120, gunIn)} y={hy - 140} rot={140} s={1.2} spray={clamp((t - tE + 0.05) / 0.1) * (1 - clamp((t - tE - 0.45) / 0.15))} t={t} />}
        {flash > 0 &&
          Array.from({ length: 12 }).map((_, i) => {
            const a = (i / 12) * Math.PI * 2;
            const k2 = easeOut((t - tT) / 0.6);
            return <Sparkle key={i} x={HX + Math.cos(a) * (200 + 330 * k2)} y={HY + 250 + Math.sin(a) * (300 + 420 * k2)} s={40 * (1 - k2)} o={1.3 * (1 - k2)} rot={i * 25} />;
          })}
      </g>
    </g>
  );
};
