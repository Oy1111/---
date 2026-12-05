import { wordTimes } from "../data/timing";

const w = (line: number, word: string, fb: number, i = 0) => wordTimes(line, word)[i] ?? fb;

/** Navngivne nøgletider (videotid, sek.) – hentet fra ordtiderne */
export const T = {
  plat1: w(0, "plat", 0.85), kron1: w(0, "kron", 1.45),
  dig1: w(1, "dig", 3.25), mig1: w(1, "mig", 3.85), zone1: w(1, "zone", 5.1),
  plata1: w(2, "plata", 5.45), plomo1: w(2, "plomo", 5.9),
  render1: w(3, "render", 7.7), nine1: w(3, "9er", 8.4), stoler1: w(3, "stoler", 8.85), nogen1: w(3, "nogen", 9.55),
  plat2: w(4, "plat", 9.95), kron2: w(4, "kron", 10.5),
  dig2: w(5, "dig", 12.3), mig2: w(5, "mig", 12.75), zone2: w(5, "zone", 14.3),
  plata2: w(6, "plata", 14.5), plomo2: w(6, "plomo", 15.0),
  render2: w(7, "render", 16.7), nine2: w(7, "9er", 17.4), stoler2: w(7, "stoler", 17.95), nogen2: w(7, "nogen", 18.5),
  prover: w(8, "prøver", 18.9), flous: w(8, "flous", 19.8), escobar: w(8, "escobar", 20.55),
  grinder: w(9, "grinder", 21.25), vaek1: w(9, "væk", 22.9), herfra: w(9, "herfra", 23.1),
  snakker: w(10, "snakker", 24.0), stort: w(10, "stort", 24.3), eksempler: w(10, "eksempler", 24.95),
  samme: w(11, "samme", 26.2), forandret: w(11, "forandret", 27.6),
  folks: w(12, "folks", 28.9), aendret: w(12, "ændret", 29.85),
  nogenkom: w(13, "nogen", 31.35), videre: w(13, "videre", 32.4), sad: w(13, "sad", 33.2), fast: w(13, "fast", 33.4), kaelder: w(13, "kælderen", 34.2),
  saa: w(14, "så", 35.7), stress: w(14, "stress", 36.2), juuen: w(14, "juuen", 37.0), hjaelp: w(14, "hjælp", 37.7),
  willy: w(15, "a-willy-wi-i-i", 38.46),
  jeg: w(16, "jeg", 40.5), hort: w(16, "hørt", 41.0), set: w(16, "set", 41.45), snak: w(16, "snak", 41.9), politi: w(16, "politi-i-i", 43.0),
  saadet: w(17, "så", 45.3), hurtig: w(17, "hurtig", 45.6), vaek2: w(17, "væk", 46.15), stash: w(17, "stash", 46.65), forbi: w(17, "forbi", 47.76),
  ingen: w(18, "ingen", 50.3), bumser: w(18, "bumser", 50.7), gor: w(18, "gør", 51.7),
  og: w(19, "og", 52.4), giver: w(19, "giver", 52.9), beregnet: w(19, "beregnet", 53.45), born: w(19, "børnne", 54.36),
};
