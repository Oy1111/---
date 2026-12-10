import React from "react";
import { at } from "../data/timing";
import { easeIn, easeOut, lin, pulseAt } from "../lib";
import { camKeys, CK, Par } from "../world/fx";
import { BenchSet, BOOT_X, BOOT_Y } from "./Bench";

/** S1: rå støvle → DRYP fra hoved til tå → STOMP → TIMBERLANDS (glans + mærke) */
export const S1Drip: React.FC<{ t: number }> = ({ t }) => {
  const tD = at(1, "Dryp");
  const tTa = at(1, "tå");
  const tS = at(1, "stomp");
  const tT = at(1, "Timberlands");
  const k = easeOut(lin(t, tD + 0.02, tTa + 0.3));
  const keys: CK[] = [
    [6.25, 430, 1010, 1.8],
    [tD, 430, 1000, 1.85],
    [tTa + 0.15, 720, 1330, 1.6],
    [tS - 0.2, 640, 1230, 1.35],
    [tS, 560, 1170, 1.04],
    [tT, 560, 1140, 1.1],
    [10.0, 520, 1120, 1.32],
  ];
  const c = camKeys(t, keys, 0.8);
  const sd = t - tS;
  const shake = sd > 0 && sd < 0.5 ? Math.exp(-sd * 9) * 26 : 0;
  c.sx = Math.sin(t * 93) * shake;
  c.sy = Math.cos(t * 71) * shake;
  // løft og slag
  let lift = 0,
    rot = 0;
  if (t > tS - 0.26 && t < tS) {
    const u = (t - (tS - 0.26)) / 0.26;
    lift = -130 * Math.sin(Math.min(1, u * 1.6) * Math.PI * 0.5) * (u < 0.62 ? 1 : 1 - easeIn((u - 0.62) / 0.38));
    rot = -5 * (lift / -130);
  } else if (sd >= 0 && sd < 0.35) {
    lift = -18 * Math.sin((sd / 0.35) * Math.PI) * Math.exp(-sd * 4);
  }
  const swing = sd > 0 ? 9 * Math.exp(-sd * 0.9) * Math.sin(sd * 4.2) : 0;
  // dråben
  const dropY = -420 + (BOOT_Y + 30 + 420) * easeIn(lin(t, tD - 0.32, tD));
  const showDrop = t > tD - 0.32 && t < tD + 0.02;
  const stream = lin(t, tD, tD + 0.05) * (1 - lin(t, tD + 0.45, tD + 0.7));
  const splash = t > tD ? Math.exp(-(t - tD) * 5) : 0;
  const shine = t > tT - 0.05 ? lin(t, tT - 0.05, tT + 0.7) : -1;
  const tagK = easeOut(lin(t, tT, tT + 0.25));
  return (
    <g>
      <BenchSet
        t={t}
        cam={c}
        boot={{ tone: 0, drip: k, shine: shine >= 1 ? -1 : shine, tag: tagK > 0.05, laced: 1, rim: "#9cc0ff" }}
        bootY={lift}
        bootR={rot}
        stomp={tS}
        swing={swing}
        warm={pulseAt(t, tT, 2) * 0.6}
        extra={null}
      />
      {/* voks: dråbe, stråle og plask (i bænk-rum) */}
      <Par c={c} p={1}>
        {showDrop && (
          <g transform={`translate(${BOOT_X + 150},${dropY})`}>
            <path d="M0 -60 C14 -24 30 6 30 26 C30 46 16 60 0 60 C-16 60 -30 46 -30 26 C-30 6 -14 -24 0 -60 Z" fill="#c9852f" />
            <ellipse cx={-10} cy={20} rx={7} ry={14} fill="#fff4d0" opacity={0.8} />
          </g>
        )}
        {stream > 0 && (
          <g>
            <path d={`M${BOOT_X + 146} -500 L${BOOT_X + 154} -500 L${BOOT_X + 158} ${BOOT_Y + 30} L${BOOT_X + 142} ${BOOT_Y + 30} Z`} fill="#c9852f" opacity={stream} />
            <path d={`M${BOOT_X + 148} -500 L${BOOT_X + 149} ${BOOT_Y + 30}`} stroke="#fff2c8" strokeWidth={2} opacity={stream * 0.8} />
          </g>
        )}
        {splash > 0.02 && (
          <g transform={`translate(${BOOT_X + 150},${BOOT_Y + 32})`} opacity={splash}>
            {Array.from({ length: 9 }).map((_, i) => {
              const a = -Math.PI * (0.1 + (i / 8) * 0.8);
              const d = (1 - splash) * 90;
              return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d * 0.7 + (1 - splash) * (1 - splash) * 60} r={7 * splash + 2} fill="#d8953a" />;
            })}
          </g>
        )}
      </Par>
    </g>
  );
};
