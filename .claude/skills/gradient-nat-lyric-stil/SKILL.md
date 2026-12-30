---
name: gradient-nat-lyric-stil
description: Use with lyric-video-ultimate or viral-lyric-edit when the user wants the smooth '404' night-gradient style (references N11/N14) - soft vector night scenes with gradients, rim-lit hooded figure from behind, moon spotlight, rain, warm city windows and bokeh, marble-textured Anton captions with a red/pink italic accent word.
---

# 404-nat gradient (referencer N11, N14)

Svar på dansk. Kopiér aldrig handle/watermark (@404musikdk, TikTok-logo). Ord-sync, outro og regler kommer fra lyric-video-ultimate §9. Finish-laget gælder, men denne stil er GLAT: twos 0,06–0,08, så alt animeres på 1'ere.

## Udseende (målt)
- **Himmel:** lodret gradient #1b1e4e → #2a2c62 → #0f1029 (N11). N14-varianten er varm brun/rød med kraftig grain (1,46).
- **Månen** har glød og en lyskegle ned mod figuren (`lighter`, alpha 0,22 → 0,03). Stjerner blinker.
- **By:** skyline i #232456 → #14143a med varme vinduer (#f5c66a/#ffe2a6, enkelte blå), der blinker langsomt. Bag gelænderet ligger et sløret varmt vinduesbånd (blur 10).
- **Figur bagfra med hætte:** næsten sort navy (#07071a) med **rim-light**: skygge-glød rgba(190,205,255,.9) blur 14 forskudt +6 x, plus en indvendig lys kant-streg. Svage folde-linjer.
- **Regn** på 1'ere (ny tilfældighed hver frame). Bokeh-cirkler i varm, lilla og pink.
- **Tekst:** Anton med **marmor-tekstur** (lys grå med årer) og stor blød skygge. Accent-ordet i italic Playfair rød-pink (#ff5b6e, N14) eller lys grå (N11). Teksten står i toppen og fader + skalerer ind på 1'ere. Forrige linje bliver grå.

## Bevægelse
- Klip hver 1,9–3,6 s. Langsom dolly-in (zoom +1,2 %/s) på 1'ere.
- **Signatur-overgange:**
  - øjenlåg åbner → kameraet kører ind i pupillen → stjerneby;
  - speedometer-nål med stjerne-flare + RGB-split;
  - baglygte-bjælke glider ind;
  - match-zoom ud af månen.

## Kode
`stil-overgange/template/stile-pro.html`: `shotC`, `hoodBack()`, `CITY`, `MARBLE`, stil `'marble'`. Hætte-figur forfra, lampekegle, gauge og RGB-split: `seg404` i `template/stil-kit-2.html`.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
