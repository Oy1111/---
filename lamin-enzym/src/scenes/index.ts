import React from "react";
import { SceneProps } from "./types";
import { S01Vejen } from "./S01Vejen";
import { S02Parret } from "./S02Parret";
import { S03Skyen } from "./S03Skyen";
import { S04Oejet } from "./S04Oejet";
import { S05Taagen } from "./S05Taagen";
import { S06Oejnene } from "./S06Oejnene";
import { S07Noeglen } from "./S07Noeglen";
import { S08Troejen } from "./S08Troejen";
import { S09Decoy } from "./S09Decoy";
import { S10Sjaelen } from "./S10Sjaelen";
import { S11Pengene } from "./S11Pengene";
import { S12Spejlet } from "./S12Spejlet";
import { S13Ishjertet } from "./S13Ishjertet";
import { S14Fyn } from "./S14Fyn";
import { S15Bagsaedet } from "./S15Bagsaedet";
import { S16Touchdown } from "./S16Touchdown";
import { S17Sygeste } from "./S17Sygeste";
import { S18X5 } from "./S18X5";
import { S19Venter } from "./S19Venter";
import { S20Herfra } from "./S20Herfra";
import { mkPlaceholder } from "./Placeholder";

export type SceneDef = { id: string; from: number; to: number; C: React.FC<SceneProps>; tin?: number; pre?: number; nx?: number; ny?: number };

const B: [string, number, React.FC<SceneProps> | null, number?][] = [
  ["vejen", 0.0, S01Vejen],
  ["parret", 2.2, S02Parret, 0.45],
  ["skyen", 6.75, S03Skyen, 0.4],
  ["oejet", 9.05, S04Oejet, 0.4],
  ["taagen", 13.7, S05Taagen],
  ["oejnene", 19.7, S06Oejnene, 0.5],
  ["noeglen", 23.05, S07Noeglen, 0.35],
  ["troejen", 24.15, S08Troejen, 0.4],
  ["decoy", 26.75, S09Decoy, 0.4],
  ["sjaelen", 29.1, S10Sjaelen, 0.4],
  ["pengene", 31.45, S11Pengene, 0.4],
  ["spejlet", 33.9, S12Spejlet, 0.4],
  ["ishjertet", 36.1, S13Ishjertet, 0.4],
  ["fyn", 39.55, S14Fyn, 0.5],
  ["bagsaedet", 42.25, S15Bagsaedet, 0.35],
  ["touchdown", 44.2, S16Touchdown, 0.35],
  ["sygeste", 46.5, S17Sygeste, 0.35],
  ["x5", 49.35, S18X5, 0.45],
  ["venter", 51.75, S19Venter, 0.4],
  ["herfra", 53.75, S20Herfra, 0.4],
];

export const SCENES: SceneDef[] = B.map(([id, from, C, tin], i) => ({
  id,
  from,
  to: i + 1 < B.length ? B[i + 1][1] : 56.3,
  C: C ?? mkPlaceholder(id),
  tin,
}));
