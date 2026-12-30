---
name: papir-collage-lyric-stil
description: Use with lyric-video-ultimate or viral-lyric-edit when the user wants the bright summer felt/paper-collage style (reference N06) - everything cut from textured felt and paper, puppet characters with jointed limbs, a road trip under a ringed sun, sticker-style black-and-white outlined captions and stop-motion on twos.
---

# Filt-collage sommer (reference N06)

Svar på dansk. Ord-sync, outro og regler (ingen rigtige logoer, så bilen er uden mærke; kopiér aldrig watermark) kommer fra lyric-video-ultimate §9. Finish-laget er obligatorisk: `stil-overgange/references/finish-referencekvalitet.md`.

## Udseende (målt)
- **ALT har filt-tekstur** (`FIN.tex()`):
  - himmel (132,190,234);
  - bakker (150,198,118)/(118,170,94);
  - vej (104,106,112);
  - hvidt papir (244,243,238);
  - navy (30,36,58);
  - hud (232,178,140).
- **Solen:** koncentriske filt-ringe (orange 243,151,44 · gul 250,196,62 · rød-orange midte).
- **Skyer:** hvide papir-puffer med blålig skygge (`rgba(20,40,70,.32)`, blur 10, +5/+9).
- **Figurer:** papirdukker med led: arme roterer i skulder og albue, hovedet vipper, munden åbner, øjnene blinker. Hår i lag af gule papirstrimler, røde kinder. Camo-jakke (mønster `CAMO` i `stile-pro.html`) og grå bukser.
- **Tekst = sticker:** sort Anton med hvid kontur (lineWidth 13 % af størrelsen, lineJoin round) og blå-sort skygge. Småord står i italic Playfair, også med kontur. Teksten er centreret i toppen.
- Grain svag (0,09), mætning høj (0,29), lyst (lum 157).

## Bevægelse
- **Stop-motion:** twos 0,30, det højeste i hele batchen. Alt på 2'ere: skyer driver, vejstriber kører mod kameraet, rattet svajer.
- Klip ca. hver 2,8 s. Bogstavelige billeder: "kommer tættere" = figuren vokser mod kameraet.
- **POV-bil:** A-søjler i navy, motorhjelm i hvidt papir, rat og hænder. Solen sidder i forsvindingspunktet og popper (1,2×) på nøgleordet.
- Overgang til næste stil: **match-zoom** ind i solen (×9 med blur, 7 frames).

## Kode
`stil-overgange/template/stile-pro.html`: `shotB`, `cloudP`, `CAMO`, `SKY/GRN/ROAD/...`, stil `'sticker'` i `paintWord`. Papirdukken med led: `kid()` i `template/stil-kit-2.html`.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
