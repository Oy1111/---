import React from "react";
import { PDrama, PBroedre, PStum, PLoeve } from "../panels/Hook";
import { PHeart } from "../panels/Heart";
import { PUnge, PInsta, PRamme, PSedler, NaBand } from "../panels/Verse1";
import { PSagt, PGivet, PPlejede, PLigetil, PNi, PFamilie } from "../panels/Verse2";

export const PANELS: Record<string, React.FC<{ t: number }>> = {
  drama: PDrama,
  broedre: PBroedre,
  stum: PStum,
  loeve: PLoeve,
  heart: PHeart,
  unge: PUnge,
  insta: PInsta,
  ramme: PRamme,
  sedler: PSedler,
  nana: NaBand,
  sagt: PSagt,
  givet: PGivet,
  plejede: PPlejede,
  ligetil: PLigetil,
  ni: PNi,
  familie: PFamilie,
};
