---
name: groen-ild-lyric-stil
description: Use with lyric-video-ultimate or viral-lyric-edit when the user wants the green-fire style (reference N08) - near-black green world where figures are made of green flame (flickering strips, rising tongues, scrolling flame texture, bright rim, bloom), orange and green sparks, a matchstick pedestal with floor reflection and white captions with green glow.
---

# Grøn ild (reference N08)

Svar på dansk. Ord-sync, outro og regler kommer fra lyric-video-ultimate §9. Ingen stoffer eller våben i ilden: brug line-art-ikoner som glas, nøgle eller kort. Finish-laget gælder med TUNG grain (1,69, den højeste i batchen). Bevægelsen er glat (twos 0,08).

## Udseende (målt)
- **Bund:** (10,16,13) med radial grøn dis i midten (rgba(20,90,60,.55)).
- **Figuren ER ilden** (`fireFig` i `stile-pro.html`):
  1. silhuet på offscreen;
  2. vandrette strimler á 8 px forskudt med sinus, så den flakker;
  3. 6 løftede, vaklende kopier giver flammetunger;
  4. `destination-out` scrollende støj;
  5. `source-in` lodret strakt grøn støj-tekstur, der scroller opad;
  6. rim = silhuet minus forskudt silhuet, farvet #d6fff0;
  7. blur-glød lagt på med `lighter`, plus en svag hvid kerne.
- **Gnister:** orange (255,150,60) og mint (120,255,190) stiger op. Tændstik som piedestal med spejling i vådt gulv (flip, alpha 0,16, blur).
- **Tekst:** hvid Anton med grøn glød (shadowColor #1fe39a blur 40, derefter #8affd0 blur 14), nederst eller midt. Script-linjer i italic Playfair bold (PlayB) med samme glød. Nøgleord kan have fersken-glød.
- Valgfrit hook-label øverst i en sort pille-boks ("Den her sang handler ikke om …").

## Bevægelse
- Klip ca. hver 2,4 s. Tændstikken strøges, ilden vokser op til figuren (0,45 s), og figuren danser langsomt.
- Mellem skud: hvid/mint blitz og bokeh-dryp. En ring af 12 prikker om figuren kan vise "døgnet rundt".

## Kode
`stil-overgange/template/stile-pro.html`: `shotD`, `fireFig`, `dancerSil`, `FT`, `sparks`, stil `'glow'`. Profil-hoved i ild med stenrevner: `segFire` i `template/stil-kit-2.html`.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
