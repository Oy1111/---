import React from "react";
import { Exterior } from "./Exterior";
import { S1Drip } from "./S1Drip";
import { S2Window } from "./Window";
import { S3Counter } from "./S3Counter";
import { S4Rack } from "./S4Rack";
import { S5Splash } from "./S5Splash";
import { S6Phone } from "./S6Phone";
import { S7Scroll } from "./S7Scroll";
import { S8Wings, S9Smile } from "./S8Wings";
import { S10Crew } from "./S10Crew";
import { S11Beat } from "./S11Beat";
import { Outro } from "./Outro";

/** [start, slut, navn, komponent] – videotid */
export type SceneDef = [number, number, string, React.FC<{ t: number }>];

export const SCENES: SceneDef[] = [
  [0, 6.3, "ude", Exterior],
  [6.3, 9.99, "dryp", S1Drip],
  [9.99, 14.3, "vindue", S2Window],
  [14.3, 18.2, "disk", S3Counter],
  [18.2, 21.45, "reol", S4Rack],
  [21.45, 26.25, "splash", S5Splash],
  [26.25, 30.4, "telefon", S6Phone],
  [30.4, 36.35, "fugle", S7Scroll],
  [36.35, 38.3, "vinger", S8Wings],
  [38.3, 42.4, "smil", S9Smile],
  [42.4, 46.0, "holdet", S10Crew],
  [46.0, 50.55, "beat", S11Beat],
  [50.55, 55.1, "outro", Outro],
];
