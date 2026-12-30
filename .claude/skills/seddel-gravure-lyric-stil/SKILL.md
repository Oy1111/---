---
name: "seddel-gravure-lyric-stil"
description: "Use with lyric-video-ultimate when the user wants the banknote-engraving style: every scene full-screen as a copper engraving in one ink colour on tinted banknote paper (wavy lines + cross-hatching), the artist's real photo engraved like a banknote portrait, gold-foil key words, a red serial number counting every sung word, and a UV-light wow moment."
---

# Seddel-gravure (lavet til "Larry - 16")

Svar på dansk. Motor og regler fra `lyric-video-ultimate` (fuldskærm, ord-sync, outro). Projekt: `larry-16/` (Remotion).

## DNA
- **KONCEPT:** sangen er trykt på en pengeseddel; pålydende = titlen/et tal fra teksten. Passer til sange om penge, tal, at tælle.
- **MEDIE:** gravure-filter (`lyric-video-ultimate/templates/gravure/`): alt tegnes i gråtoner, filteret laver bølgede kobberstik-linjer + krydsskravering i én blækfarve. Kunstnerens rigtige foto (udklip, CLAHE) graveres som seddel-portræt.
- **FULDSKÆRM:** scenen fylder hele billedet; teksten ligger øverst på et svagt papir-dis. Seddel-detaljer KUN i kanterne: rødt serienummer `LR 0000123` (tæller op for hvert sunget ord), "16" i hjørnet, mikrotekst-linje, guilloche-bånd forneden, tynd holografisk folie-strimmel i højre kant.
- **PALET:** én blækfarve pr. linje som sedler i forskellige værdier (blå #1d3566, rød #8f1d2c, blå #1c4f9c, orange #a8501a, grøn #20653f, violet #5b2a7c, brun #6b4a1c, grå #2f2f2f) på let tonet papir (#ece6d4 …). Guldfolie (#fff4cf → #e6b85a → #b9822c) til nøgleord og gnister; rødt stempel (#c4202c) til "AFVIST"/overstregning.
- **TYPOGRAFI:** Cinzel 800 versaler i blæk (hvid kant), Cormorant Garamond 600 italic småord, nøgleord i Cinzel Decorative 900 med guld-gradient + blækkontur + skygge. Usungne ord 16 % alpha.
- **KAMERA/OVERGANG:** 3D-lag (papir+guilloche bagest, motiv, guld forrest, sedler/mønter der drejer i forgrunden) og et kamera der drejer; overgange: dyk ind i et objekt (tasken, sprækken, linsen, pæren), seddel-flip, side-curl, tælle-strimler, guld-segl med 16, dolly. Se `lyric-video-ultimate/templates/dybde-3d/`.
- **WOW:** UV-lys – papiret bliver mørkt violet, fluorescerende fibre lyser, blækket gløder magenta, teksten limegrøn.

## Ord → hændelse (Larry - 16)
"læg' 16" → 16 sedler lægges i vifte · "tæller skejsen" → tællemaskine med cifre · "studiet" → ON AIR-lampe tænder, "gejsten" → guldgnister fra mikrofonen · "slanger" → slange kryber mod tasken, rødt AFVIST-stempel · "Smarties" → farvede linser regner ned i euro-farver · "hvid skive på min Carties" → briller med hvide glas i smykkeskrin + "CARTIES · PARIS", glimt på glassene (ingen person i stof-linjer) · "tre centraler i en Yaris" → tre telefoner tænder én efter én i ruderne · "tømmer sparegris" → grisen vipper, mønter falder · "paradis" → UV · "life is too short" → timeglas der løber ud og vender · "stick talk" → lydbølger bliver takkede · "lukker af" → bankboks-dør lukker · "coke i potten" → cola-flaske hælder i gryde, "moonwalk" → figur glider baglæns på månen · "lav profil" → Larry i skygge, "fuck at flash" → blitz streget over · "S63" → coupé ruller ind, lys-sweep på "frisk" · "dag og nat" → sol/måne drejer over byen, vinduer tænder · "tænder mig" → hendes finger på lyskontakten, pæren tænder · "mertah" → podcast-mikrofonerne dæmpes, Larry rolig · "two-face" → Janus-mønt med Larrys foto spejlet · "forvent' af dig?" → guld-"?".

## Fælder
- Filteret skal ligge på en gruppe UDEN transform; transformér scenen i en indre gruppe (ellers ændres linjetætheden med zoom).
- Mørke scener: teksten kræver papir-dis øverst; UV-scener kræver lys blækfarve.
- 55 s render ≈ 7 min med concurrency 4.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
