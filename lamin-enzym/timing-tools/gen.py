"""words_manual.txt + beats → src/data/timing.ts (video-tid = sangtid - OFF)."""
import json
OFF, END = 8.70, 65.00
MARKUP = [
    "Kører tilbage ~ind ~til *byen*",
    "~Hun ~vil gern' blande *enzym*",
    "~Hun fortæller, jeg' ~lige | hendes *type,* ~men–",
    "~Jeg' allerede ~på *skyen*",
    "Røgskyer slører ~mit | *syn,* *syn,* *syn,* *syn,* *syn*",
    "Røgskyer slører ~mit | *syn,* *syn,* *syn,* *syn,* *syn*",
    "~yeah | Lad mig kig' *dybt* | ~ind ~i din' *øjn'*",
    "Gi'r dig ~min *bilnøgl'*",
    "~Du ~ved, jeg *elsker* ~at se dig | ~i ~min *trøje*",
    "For mange *mennesker,* | ~lad ~os lave ~en *decoy*",
    "Født ~med ~en ren *sjæl,* | ~nu' ~vi' *stablet*",
    "Laver stadig ~min' *penge,* | ~og ~det føles *godt*",
    "Folk ka' ikk' følg' *med,* | ~ka' ~ikk' følg' *trop*",
    "Stadig koldt *hjerte,* | ka' ikk' *tøes* op, ~nah-nah",
    "Har ~det *forrygende,* | tværs over *Fyn* ~med bagsædet",
    "Bare ~i *bilen,* | hæld ~op ~en *ny* ~en",
    "*Touchdown* | KBH *City,* | ~helt *flyvende*",
    "Folk ~har ~det *sygt,* | ~når ~vi kommer, dét' ~det *sygeste*",
    "Røgskyer ~i ~en *X5'er*",
    "~Hun ~siger, ~hun ikk' venter | meget *længere*",
    "*Tænder,* | ~bare ~let *herfra*",
]
STYLE = ["sunset", "violet", "pink", "sunset", "violet", "violet", "sunset", "gold", "pink", "sunset", "gold",
         "gold", "sunset", "ice", "sunset", "pink", "sunset", "pink", "violet", "sunset", "gold"]
HITW = {"enzym": 1.0, "skyen": 1.0, "dybt": 0.8, "bilnøgl'": 0.6, "trøje": 0.7, "decoy": 0.7, "stablet": 0.6,
        "penge,": 0.7, "trop": 0.6, "hjerte,": 0.7, "fyn": 0.6, "ny": 0.5, "touchdown": 1.0, "flyvende": 0.8,
        "sygeste": 1.0, "x5'er": 0.7, "længere": 0.5, "tænder,": 0.8, "herfra": 0.8, "byen": 0.6, "type,": 0.5}
words = []
for line in open('words_manual.txt', encoding='utf8'):
    if line.startswith('#') or not line.strip(): continue
    li, rest = line.split(':', 1)
    for tok in rest.split():
        w, t = tok.rsplit('@', 1)
        words.append((w, round(float(t) - OFF, 3), int(li)))
hits = []
seen = set()
for w, t, li in words:
    k = w.lower()
    if k in HITW and (k, li) not in seen:
        seen.add((k, li)); hits.append((t, HITW[k]))
    if k.startswith('syn'):
        hits.append((t, 0.45))
beats = [round(b - OFF, 3) for b in json.load(open('beats_full.json')) if OFF - 0.1 <= b <= END]
dur = round((END - OFF) * 30)
ts = ["// GENERERET af timing-tools/gen.py – ret words_manual.txt og kør igen", f"export const OFF = {OFF};",
      f"export const DURATION_FRAMES = {dur};", f"export const TOTAL = {round(END - OFF, 3)};",
      "export type Word = { w: string; t: number; l: number };",
      "export const WORDS: Word[] = " + json.dumps([{"w": w, "t": t, "l": l} for w, t, l in words], ensure_ascii=False) + ";",
      "export const LINE_MARKUP: string[] = " + json.dumps(MARKUP, ensure_ascii=False) + ";",
      "export const LINE_STYLE: string[] = " + json.dumps(STYLE) + ";",
      "export const BEATS: number[] = " + json.dumps(beats) + ";",
      "export const HITS: [number, number][] = " + json.dumps(sorted(hits)) + ";"]
open('../src/data/timing.ts', 'w', encoding='utf8').write("\n".join(ts) + "\n")
# kontrol: antal tokens pr. linje
for i, m in enumerate(MARKUP):
    n = len([x for x in m.split() if x != '|']); c = len([w for w in words if w[2] == i])
    if n != c: print('FEJL linje', i, n, c)
print('ok', len(words), 'ord', dur, 'frames')
