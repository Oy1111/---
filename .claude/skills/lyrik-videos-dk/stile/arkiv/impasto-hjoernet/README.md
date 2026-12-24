# Benny Jamz, Noah Carter – Outside (lyric-video, 9:16)

STIL: **Oliemaleriet / Impasto-hjørnet** – hjørnet, hvor brødrene står, males om i alt slags vejr, mens de bliver udenfor.

- `src/paint/` – oliemaleri-motoren (glat base → flow-orienterede penselstrøg, impasto-relief), mini-3D (`g3.ts`) og malerkasse (`kit.ts`).
- `src/scenes/` – scenerne A–U (`hook.ts`, `hook2.ts`, `verse.ts`, `verse2.ts`) og penselstrøgs-overgange (`index.ts`, `wipe.ts`).
- `src/components/` – tekst (nøgleord som tyk maling) og outro.
- `timing-tools/` – ordtider (`words_v2.txt` → `gen.py` → `src/data/timing.ts`). `vocals.wav` er ikke i git (spleeter via `sep.py`).
- `public/song_cut.wav` – lydspor: originalen til sidste sungne ord, derefter instrumental-stem under outroen.

```bash
npm i
node stills.mjs stills 10 20 30          # stills (halv opløsning)
npx remotion render Outside out/master.mp4 --concurrency 4 --jpeg-quality 92 --crf 15
./postfx.sh out/master.mp4 "out/Benny Jamz, Noah Carter - Outside.mp4"
```
