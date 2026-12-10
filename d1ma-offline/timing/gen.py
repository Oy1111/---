"""Generér src/data/timing.ts + src/data/events.ts ud fra manuelle ankre (sangtid) og beat-grid.
Ankre er læst af den fine Whisper-scanning (0,8 s-vinduer, 0,1 s step), prober (1,4 s-vinduer) og onsets.
Ord uden anker interpoleres stavelsesvægtet mellem nabo-ankrene."""
import json, re, numpy as np

OFFSET = 21.0  # videoens start i sangen
DUR = 55.0

# (linje, {ord-indeks: tid}) – ord-indeks i linjen (0-baseret). Stil pr. linje, nøgleord (indeks), italic (indeks)
L = [
    ("Yeh", {0: 21.95}, "adlib", [], [0]),
    ("Jeg var ikk' på vej, da jeg sagde det, lil' bitch", {0: 23.98, 2: 24.25, 3: 24.5, 4: 24.72, 5: 25.0, 7: 25.3, 8: 25.6, 9: 26.2, 10: 26.42}, "chrome", [4], [9, 10]),
    ("Jeg var ikk' her i landet", {0: 26.62, 2: 26.95, 3: 27.1, 4: 27.3, 5: 27.48}, "chrome", [5], []),
    ("Hun siger, det' min fejl, og jeg burd' føle skyld", {0: 29.45, 1: 29.65, 2: 29.95, 3: 30.25, 4: 30.5, 5: 30.85, 6: 30.95, 7: 31.15, 8: 31.45, 9: 31.85}, "missed", [4, 9], []),
    ("Jeg ka' ikk' mærk' noget", {0: 32.45, 3: 32.95, 4: 33.3}, "frost", [3, 4], []),
    ("Der' vind i min' sejl, pige, jeg kender din type", {0: 34.95, 1: 35.25, 2: 35.55, 3: 35.75, 4: 36.0, 5: 36.75, 6: 36.95, 7: 37.05, 8: 37.4, 9: 37.6}, "wind", [1, 4, 9], [5]),
    ("Jeg vil ikk' sige noget", {0: 37.85, 1: 37.98, 2: 38.15, 3: 38.7, 4: 39.0}, "mute", [3, 4], []),
    ("Har du ikk' forstået?", {0: 40.4, 1: 40.6, 2: 40.9, 3: 41.3}, "chrome", [3], []),
    ("Uhh-ahh", {0: 43.1}, "wave", [0], []),
    ("Jeg var offline, da du ringede, lil' bitch", {0: 46.33, 1: 46.6, 2: 47.02, 3: 47.55, 4: 47.72, 5: 47.95, 6: 48.33, 7: 48.6}, "offline", [2, 5], [6, 7]),
    ("Jeg var ikk' engang vågen", {0: 48.95, 1: 49.1, 2: 49.3, 3: 49.5, 4: 49.95}, "sleep", [4], []),
    ("Erkender min' fejl, du erkender din trip", {0: 51.8, 1: 52.6, 2: 52.85, 3: 53.2, 4: 53.4, 5: 53.95, 6: 54.2}, "missed", [2, 6], []),
    ("La' dig ikk' stride mod", {0: 54.8, 2: 55.15, 3: 55.5, 4: 55.85}, "current", [3, 4], []),
    ("Baby", {0: 57.65}, "call", [0], []),
    ("Du må ku' forstå, når jeg–", {0: 58.9, 1: 59.1, 2: 59.4, 3: 59.72, 4: 60.05, 5: 60.25}, "cutoff", [3], []),
    ("Jeg siger: \"Imma hold you down\", yeh", {0: 61.6, 1: 61.8, 2: 62.25, 3: 62.6, 4: 62.95, 5: 63.1, 6: 65.15}, "anchor", [3, 4, 5], [6]),
    ("Indtil natten kommer krybende", {0: 65.6, 1: 66.38, 2: 66.6, 3: 66.82}, "fog", [1, 3], []),
    ("Alt, hva' jeg må varetage", {0: 67.55, 1: 67.75, 2: 68.18, 3: 68.3, 4: 68.45}, "chrome", [4], []),
    ("Lever, som vi' døende", {0: 69.12, 1: 69.5, 2: 69.7, 3: 69.86}, "dying", [3], []),
    ("Alle kradser snart af", {0: 70.4, 1: 70.55, 2: 71.05, 3: 71.35}, "streak", [1], []),
    ("Drophead spøgelse", {0: 71.95, 1: 72.3}, "ghost", [0, 1], []),
]
# chunk-opdeling: liste af ord-indeks hvor en ny chunk starter
SPLIT = {1: [5], 3: [5], 5: [5], 9: [3], 11: [3]}
OUTRO = 72.95

syl = lambda w: max(1, len(re.findall(r"[aeiouyæøå]+", w.lower())))

words_out, lines_out = [], []
for li, (text, anc, style, keys, its) in enumerate(L):
    ws = text.split()
    n = len(ws)
    T = [None] * n
    for i, t in anc.items():
        T[i] = t
    # ord efter sidste anker: fortsæt med 0,2 s pr. stavelse
    known = sorted(anc)
    for i in range(n):
        if T[i] is not None:
            continue
        prev = max([k for k in known if k < i], default=None)
        nxt = min([k for k in known if k > i], default=None)
        if prev is not None and nxt is not None:
            w = [syl(ws[k]) for k in range(prev, nxt)]
            cum = sum(w[: i - prev])
            T[i] = T[prev] + (T[nxt] - T[prev]) * cum / sum(w)
        elif prev is not None:
            T[i] = T[prev] + 0.2 * sum(syl(ws[k]) for k in range(prev, i))
        else:
            T[i] = T[nxt] - 0.18 * (nxt - i)
    line = []
    for i, w in enumerate(ws):
        line.append({"w": w, "t": round(T[i] - OFFSET, 3), "key": i in keys, "it": i in its})
    lines_out.append({"li": li, "style": style, "words": line})

# chunks
chunks = []
for ln in lines_out:
    li = ln["li"]
    cuts = [0] + SPLIT.get(li, []) + [len(ln["words"])]
    for a, b in zip(cuts, cuts[1:]):
        ws = ln["words"][a:b]
        chunks.append({"li": li, "style": ln["style"], "words": ws, "t0": ws[0]["t"]})
for i, c in enumerate(chunks):
    nxt = chunks[i + 1]["t0"] if i + 1 < len(chunks) else OUTRO - OFFSET
    last = c["words"][-1]["t"]
    # hold chunken til lige før den næste, men højst 2,6 s efter sidste ord
    c["t1"] = round(min(nxt - 0.06, last + 2.6), 3)

# beats: 86 BPM-grid tilpasset librosa
b = np.array(json.load(open("beats86.json")))
P = float(np.median(np.diff(b)))
n = np.round((b - b[0]) / P)
A = np.vstack([np.ones_like(n), n]).T
t0, P = np.linalg.lstsq(A, b, rcond=None)[0]
grid = [t0 + k * P for k in range(-40, 200)]
BEATS = [round(g - OFFSET, 3) for g in grid if OFFSET - 0.2 <= g <= OFFSET + DUR]
print("BPM", 60 / P, "t0", t0)

# hændelsestider (videotid)
def at(li, word):
    for w in lines_out[li]["words"]:
        if re.sub(r"[^\wæøå'–-]", "", w["w"].lower()) == word:
            return w["t"]
    raise KeyError((li, word))

TL = {
    "yeh": at(0, "yeh"), "vej": at(1, "vej"), "sagde": at(1, "sagde"), "bitch1": at(1, "bitch"), "landet": at(2, "landet"),
    "hun": at(3, "hun"), "fejl": at(3, "fejl"), "skyld": at(3, "skyld"), "maerk": at(4, "mærk'"), "noget1": at(4, "noget"),
    "vind": at(5, "vind"), "sejl": at(5, "sejl"), "pige": at(5, "pige"), "type": at(5, "type"), "sige": at(6, "sige"), "noget2": at(6, "noget"),
    "forstaaet": at(7, "forstået"), "uhh": at(8, "uhh-ahh"), "offline": at(9, "offline"), "ringede": at(9, "ringede"),
    "vaagen": at(10, "vågen"), "erkender": at(11, "erkender"), "fejl2": at(11, "fejl"), "trip": at(11, "trip"), "stride": at(12, "stride"),
    "baby": at(13, "baby"), "forstaa": at(14, "forstå"), "naarjeg": at(14, "jeg–"), "hold": at(15, "hold"), "down": at(15, "down"),
    "natten": at(16, "natten"), "krybende": at(16, "krybende"), "varetage": at(17, "varetage"), "lever": at(18, "lever"),
    "doende": at(18, "døende"), "kradser": at(19, "kradser"), "spoegelse": at(20, "spøgelse"), "drophead": at(20, "drophead"),
    "outro": round(OUTRO - OFFSET, 3),
}
# hits (kamera-punch) og drop-shake
HITS = [[TL[k], s] for k, s in [("vej", 0.35), ("landet", 0.45), ("fejl", 0.5), ("skyld", 0.4), ("maerk", 0.3), ("sejl", 0.9), ("type", 0.35),
        ("noget2", 0.4), ("forstaaet", 0.4), ("uhh", 0.6), ("offline", 1.0), ("ringede", 0.5), ("vaagen", 0.4), ("fejl2", 0.45), ("trip", 0.4),
        ("stride", 0.4), ("baby", 0.5), ("naarjeg", 0.7), ("down", 1.0), ("natten", 0.45), ("varetage", 0.35), ("doende", 0.45), ("kradser", 0.6), ("spoegelse", 0.6)]]
SHAKES = [[TL[k], a] for k, a in [("sejl", 14), ("offline", 15), ("down", 15), ("uhh", 8), ("fejl", 6), ("naarjeg", 8), ("kradser", 7), ("landet", 5), ("fejl2", 6)]]
FLASHES = [[TL["sejl"], 0.25, 0.35], [TL["down"], 0.35, 0.4], [TL["kradser"], 0.3, 0.4]]

hdr = f"// AUTO-GENERERET af timing/gen.py – videotid (s). Lyd-offset {OFFSET}s i sangen.\n"
ts = hdr + """export type Word = { w: string; t: number; key: boolean; it: boolean };
export type Chunk = { li: number; style: string; words: Word[]; t0: number; t1: number };
"""
ts += f"export const OFFSET = {OFFSET};\n"
ts += "export const LINES: { li: number; style: string; words: Word[] }[] = " + json.dumps(lines_out, ensure_ascii=False) + ";\n"
ts += "export const CHUNKS: Chunk[] = " + json.dumps(chunks, ensure_ascii=False) + ";\n"
ts += "export const BEATS: number[] = " + json.dumps(BEATS) + ";\n"
ts += "export const HITS: [number, number][] = " + json.dumps(HITS) + ";\n"
ts += "export const SHAKES: [number, number][] = " + json.dumps(SHAKES) + ";\n"
ts += "export const FLASHES: [number, number, number][] = " + json.dumps(FLASHES) + ";\n"
open("../src/data/timing.ts", "w").write(ts)
open("../src/data/events.ts", "w").write(hdr + "export const TL: Record<string, number> = " + json.dumps(TL, ensure_ascii=False) + ";\n")
json.dump([[w["w"], w["t"], ln["li"]] for ln in lines_out for w in ln["words"]], open("words.json", "w"), ensure_ascii=False)
for c in chunks:
    print(f'{c["t0"]:6.2f}-{c["t1"]:6.2f} [{c["style"]}] ' + " ".join(("*" if w["key"] else "") + w["w"] for w in c["words"]))
print(TL)
