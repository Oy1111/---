import React from "react";
import { SP } from "../engine/Scene";
import { S7Dryp, S8Kop, S9Origami, S10Imitere, S11Varm, S12Solen } from "./V2";
import { H1Kobling, H2Hop, H3Uret, H4Shopping, H5Smaating, H5Tag, H6Maane, H6Vaek } from "./Hook";
import { Outro } from "./Outro";

export type Sc = { from: number; to: number; C: React.FC<SP>; tr?: "iris" | "flash" | "cut" | "white"; v?: number; red?: number };

/** resten af scenerne (vers del 2, hooks, slut, outro) */
export const SCENES2 = (cut: (i: number) => number, OUTRO: number): Sc[] => [
  { from: cut(6), to: cut(7), C: S7Dryp, tr: "iris" },
  { from: cut(7), to: cut(8), C: S8Kop, tr: "flash" },
  { from: cut(8), to: cut(9), C: S9Origami, tr: "iris" },
  { from: cut(9), to: cut(10), C: S10Imitere, tr: "flash" },
  { from: cut(10), to: cut(11), C: S11Varm, tr: "iris" },
  { from: cut(11), to: cut(12), C: S12Solen, tr: "flash" },
  // hook 1
  { from: cut(12), to: cut(13), C: H1Kobling, tr: "white", v: 1 },
  { from: cut(13), to: cut(14), C: H2Hop, tr: "flash", v: 1 },
  { from: cut(14), to: cut(15), C: H3Uret, tr: "iris", v: 1, red: 1 },
  { from: cut(15), to: cut(16), C: H4Shopping, tr: "flash", v: 1 },
  { from: cut(16), to: cut(17), C: H5Smaating, tr: "iris", v: 1 },
  { from: cut(17), to: cut(18), C: H6Maane, tr: "flash", v: 1 },
  // hook 2
  { from: cut(18), to: cut(19), C: H1Kobling, tr: "flash", v: 2 },
  { from: cut(19), to: cut(20), C: H2Hop, tr: "iris", v: 2 },
  { from: cut(20), to: cut(21), C: H3Uret, tr: "flash", v: 2, red: 1 },
  { from: cut(21), to: cut(22), C: H4Shopping, tr: "iris", v: 2 },
  { from: cut(22), to: cut(23), C: H5Tag, tr: "flash", v: 2 },
  { from: cut(23), to: OUTRO, C: H6Vaek, tr: "iris", v: 2 },
  { from: OUTRO, to: 55.01, C: Outro, tr: "iris" },
];
