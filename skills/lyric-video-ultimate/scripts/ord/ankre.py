"""Ordtider fra MANUELLE ankre (når align.py fejler, fx fordi fyld/ad-libs/skits dominerer scanningen).
Sæt et anker (sangtid) på de ord, du kan se i scan.json / probe.py / onsets – især nøgleord og linjestarter.
Ord uden anker interpoleres stavelsesvægtet mellem nabo-ankrene; ord efter sidste anker får 0,2 s pr. stavelse.

brug: python ankre.py ankre.json [OFFSET] > words.json
ankre.json: [["linjetekst", {"ord-indeks": tid, ...}], ...]   (ord-indeks 0-baseret, tid i sangtid)
ud: [{"li": linje, "i": ord-indeks, "w": ord, "t": tid - OFFSET}, ...]

Tip: hold stil/nøgleord/italic pr. linje i samme liste i dit projekt (se d1ma-offline timing/gen.py),
og generér både timing.ts og events.ts (navngivne ordtider: TL.offline, TL.baby …) derfra, så alt rettes ét sted."""
import json, re, sys

syl = lambda w: max(1, len(re.findall(r"[aeiouyæøå]+", w.lower())))


def interp(words, anc):
    n = len(words)
    T = [None] * n
    for i, t in anc.items():
        T[int(i)] = float(t)
    known = sorted(int(k) for k in anc)
    for i in range(n):
        if T[i] is not None:
            continue
        prev = max([k for k in known if k < i], default=None)
        nxt = min([k for k in known if k > i], default=None)
        if prev is not None and nxt is not None:
            w = [syl(words[k]) for k in range(prev, nxt)]
            T[i] = T[prev] + (T[nxt] - T[prev]) * sum(w[: i - prev]) / sum(w)
        elif prev is not None:
            T[i] = T[prev] + 0.2 * sum(syl(words[k]) for k in range(prev, i))
        else:
            T[i] = T[nxt] - 0.18 * (nxt - i)
    return T


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf8"))
    off = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    out = []
    for li, (text, anc) in enumerate(spec):
        ws = text.split()
        for i, t in enumerate(interp(ws, anc)):
            out.append({"li": li, "i": i, "w": ws[i], "t": round(t - off, 3)})
    print(json.dumps(out, ensure_ascii=False))
