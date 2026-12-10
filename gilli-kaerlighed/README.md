# Gilli, Atypisk, Kesi – Kærlighed · "Kirkevinduet"

TikTok lyric-video (1080×1920, 30 fps, 55 s) bygget i Remotion (React/SVG).

**Koncept:** kvarterets historie er sat i blyindfattet glas i ét kæmpe kirkevindue, som læses nedefra og op. I midten sidder et gråt glashjerte mellem to brødre. Det tænder aldrig og revner på fjerde "kærlighed". Først ved daggry i rosetten øverst tænder hjertet, og kameraet trækker ud til hele vinduet.

- Udsnit: sang 7,13–62,13 s (hook 1 + omkvæd + vers 1; hook 2 spiller under outroen, så videoen looper).
- Ordtider: `timing-tools/words_final.txt` (sangtid). `python3 timing-tools/gen.py` skriver `src/data/timing.ts`.
- Kamera: `src/world/camera.ts` (keyframes `[t, x, y, zoom, rot]`). Felternes placering: `POS`.
- Felter: `src/panels/*.tsx`. Glas-kit: `src/glass/`. Tekst: `src/components/Lyrics.tsx`.

## Kommandoer

```bash
npm i
npx remotion studio                                   # preview (Kaerlighed + Lab)
node stills.mjs /tmp/st 4.3 16.4 49.5                 # stills af hele videoen
COMP=Lab PANEL=heart node stills.mjs /tmp/lab 16 18   # ét felt alene
npx remotion render Kaerlighed out/raw.mp4 --concurrency=4 --crf=14
post/postfx.sh out/raw.mp4 public/kaerlighed.mp3 "out/Gilli, Atypisk, Kesi - Kærlighed.mp4"
```

`timing-tools/strip.py` viser hvæs- og stemme-strimler med ordtider under (20 ms pr. tegn), til manuel ordtidskontrol.
