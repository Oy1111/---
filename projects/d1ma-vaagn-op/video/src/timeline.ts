import React from "react";
import WORDS from "./data/words.json";
import type { Chunk } from "./lib/captions";

export type SceneProps = { now: number; t0: number; t1: number };

/** WORDS: [ord, tid, linje] */
export const W = WORDS as [string, number, number][];
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå']/g, "");

/** Tid for n'te forekomst af et ord (1-baseret). */
export const at = (word: string, n = 1): number => {
  let c = 0;
  for (const w of W) if (norm(w[0]) === norm(word) && ++c === n) return w[1];
  throw new Error("ord ikke fundet: " + word + " #" + n);
};
/** Tid for et ord i en bestemt linje (første forekomst i linjen). */
export const atL = (word: string, line: number): number => {
  const w = W.find((x) => x[2] === line && norm(x[0]) === norm(word));
  if (!w) throw new Error("ord ikke fundet: " + word + " i linje " + line);
  return w[1];
};
/** Tid for ord nr. i i en linje (0-baseret). */
export const lineWords = (li: number) => W.filter((w) => w[2] === li).map((w) => w[1]);

export const VAAGN = at("Vågn");
export const TOTAL = Math.round((VAAGN + 5.2) * 10) / 10; // VÅGN OP (2,2 s) + outro (3 s)

/** Papirmånen synker over hele videoen (gennemgående motiv) og vender til sol på "Vågn op". */
export const moonAt = (now: number) => {
  const k = Math.min(1, now / VAAGN);
  return { x: 820 - k * 120, y: 300 + k * k * 520 };
};

// ---------- chunks (tekst-markup) ----------
// Hver chunk = en linje-bid, der vises samlet. Tider hentes fra WORDS i rækkefølge.
const CH: { text: string; quiet?: boolean; speaker?: "hun" | "han"; y?: number }[] = [
  { text: "Jeg er *her*", speaker: "han" },
  { text: "Du er ude og gøre din _egen_ *ting*", speaker: "hun" },
  { text: "Jeg' ikke ude og gøre _min_ ting, jeg–", speaker: "han" },
  { text: "Jeg synes _bare_", speaker: "hun" },
  { text: "Du skal *pakke* dine fucking ting", speaker: "hun" },
  { text: "_og_ bare !skride! ud af vores *liv*", speaker: "hun" },
  { text: "Du har alligevel ikk' været *her* _for_ _os_ overhovedet", speaker: "hun" },
  { text: "Hvad snakker du *om?*", speaker: "han" },
  { text: "Prøv at høre her, jeg' i gang med _at_ *prøve*", speaker: "han" },
  { text: "Du har *alligevel* ikk' været her for os overhovedet", speaker: "hun" },
  { text: "_at_ finde ud af–", speaker: "han" },
  { text: "Jeg prøver _at_ !fiks'! det", speaker: "han" },
  { text: "!E-Boks! _fra_ *kommunen*" },
  { text: "Hun *slukker* telefonen" },
  { text: "Hun !græder! _inde_ _i_ sengen," },
  { text: "_imens_ børnene er i *stuen*" },
  { text: "_Og_ hun stoler kun på *Gud*" },
  { text: "Hun siger ikk' noget _til_ *nogen*" },
  { text: "For hun ved, hun mister *alt*," },
  { text: "den samme dag, hun mister !troen!" },
  { text: "Med en mand, der' *indespærret*" },
  { text: "Hun så, da han blev *værre*" },
  { text: "Hun så, hvordan han *boozer*," },
  { text: "_til_ han *glemmer*, hvem han er" },
  { text: "Men du' far til din' *børn*, perker," },
  { text: "der' ikk' nogen *udveje*" },
  { text: "Hun siger til ham: \"Uden *dig*," },
  { text: "jeg ka' ikk' dæk' !huslejen\"!" },
  { text: "Når hver en *krone* er opkrævet" },
  { text: "Dage, der ikk' var nok *mad*" },
  { text: "Minder hende om *kolde* bade," },
  { text: "og dengang hun blev voldtaget", quiet: true },
  { text: "Og alle de ting, hun *opdagede*," },
  { text: "var galt med hendes *opvækst*" },
  { text: "!Posttraumatisk!," },
  { text: "_som_ _der_ ikk' var nok at *slås* med" },
  { text: "Hun sku' ikk' ha' set de *ting*" },
  { text: "Glemmer ikk' de *vigtige* ting" },
  { text: "Ka' ikk' byde hendes *børn*" },
  { text: "det samme !system!," },
  { text: "_der_ *svigtede* hende" },
  { text: "Så hun ku' *ende* det her nu" },
  { text: "_og_ la' dem glemme, hun er *væk*" },
  { text: "Men !Djævlen! ligger *skjult*," },
  { text: "_der_ _hvor_ *hævnen*, den er bedst" },
  { text: "!Vågn! !op!" },
];

const buildChunks = (): Chunk[] => {
  const out: Chunk[] = [];
  let wi = 0;
  for (const c of CH) {
    const n = c.text.split(/\s+/).filter(Boolean).length;
    const t = W.slice(wi, wi + n).map((w) => w[1]);
    if (t.length !== n) throw new Error("chunk/ord passer ikke: " + c.text);
    out.push({ ...c, t });
    wi += n;
  }
  if (wi !== W.length) console.warn("ord tilovers", W.length - wi);
  // sidste chunk ("Vågn op") holdes til outroen
  out[out.length - 1].end = VAAGN + 2.1;
  return out;
};
export const CHUNKS = buildChunks();

// ---------- scener ----------
import { S01Facade } from "./scenes/S01Facade";
import { S02EBoks } from "./scenes/S02EBoks";
import { S03Lejlighed } from "./scenes/S03Lejlighed";
import { S04Troen } from "./scenes/S04Troen";
import { S05Faengsel } from "./scenes/S05Faengsel";
import { S06Labyrint } from "./scenes/S06Labyrint";
import { S07Mad } from "./scenes/S07Mad";
import { S08Kulde } from "./scenes/S08Kulde";
import { S09Minder } from "./scenes/S09Minder";
import { S10System } from "./scenes/S10System";
import { S11Vindue } from "./scenes/S11Vindue";
import { S12VaagnOp } from "./scenes/S12VaagnOp";
import { S13Outro } from "./scenes/S13Outro";

export type Scene = { from: number; to: number; C: React.FC<SceneProps>; wipe?: boolean };
const lineStart = (li: number) => W.find((w) => w[2] === li)![1];
export const B = {
  s2: at("E-Boks") - 0.06,
  s3: at("græder") - 0.4,
  s4: lineStart(13) - 0.12,
  s5: lineStart(16) - 0.12,
  s6: lineStart(19) - 0.12,
  s7: lineStart(21) - 0.12,
  s8: lineStart(23) - 0.12,
  s9: lineStart(24) - 0.12,
  s10: lineStart(26) - 0.12,
  s11: lineStart(29) - 0.12,
  s12: VAAGN - 0.08,
  s13: VAAGN + 2.2,
};
export const SCENES: Scene[] = [
  { from: 0, to: B.s2, C: S01Facade },
  { from: B.s2, to: B.s3, C: S02EBoks },
  { from: B.s3, to: B.s4, C: S03Lejlighed },
  { from: B.s4, to: B.s5, C: S04Troen },
  { from: B.s5, to: B.s6, C: S05Faengsel },
  { from: B.s6, to: B.s7, C: S06Labyrint },
  { from: B.s7, to: B.s8, C: S07Mad },
  { from: B.s8, to: B.s9, C: S08Kulde },
  { from: B.s9, to: B.s10, C: S09Minder },
  { from: B.s10, to: B.s11, C: S10System },
  { from: B.s11, to: B.s12, C: S11Vindue },
  { from: B.s12, to: B.s13, C: S12VaagnOp },
  { from: B.s13, to: TOTAL, C: S13Outro },
];
