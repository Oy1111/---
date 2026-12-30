---
name: papirklip-moerk-lyric-stil
description: Use with lyric-video-ultimate or viral-lyric-edit when the user wants the dark cut-paper style (reference N27) - black construction-paper background, light-grey paper letters, felt-textured cut-outs in grey, blue-grey and one red accent, soft black drop shadows and stop-motion pops.
---

# Mørkt papirklip (reference N27)

Svar på dansk. Ord-sync, outro og regler (ingen våben/stoffer tegnet, ingen logoer/watermarks) kommer fra lyric-video-ultimate §9. Finish-laget er obligatorisk: `stil-overgange/references/finish-referencekvalitet.md`.

## Udseende (målt)
- **Baggrund:** næsten flad sort karton (16,17,20): `FIN.paper(w,h,{dark:true,col:'#0f1013'})`. Grain svag (0,27) og twos 0,12.
- **Brikker** har ALLE filt/karton-tekstur via `FIN.tex()`:
  - lys papir (212,210,205);
  - lys grå (176,180,186);
  - blågrå filt (104,117,138) kornet ±12;
  - mørk grå filt (70,74,80);
  - stjerne-grå (50,53,60);
  - rød filt (180,34,32), kun til ét objekt pr. scene (hjerte).
- **Skygge:** sort, blød, forskudt ned-højre: `rgba(0,0,0,.78)`, blur 9, (+7,+9).
- **Tekst:** Anton i lys grå papir-tekstur, CENTRERET i toppen. Hvert ord er en let roteret papirbrik (±1,5°) med sort skygge. Ingen farvede ord. Rød bruges kun i motivet.
- **Motiver:** bygning med vinduesgitter (sorte felter, nogle grå), skilt på stænger, profil-figur med hår/hætte i blågrå filt og ansigt i lyst papir (øjenlinje skåret), skår der springer ud fra en ring, mørk stjerne, rødt hjerte. Hætte-figur bagfra i mørk grå filt med søm-linje.
- **Våben fra referencen tegnes ALDRIG.** Erstat med et symbol (skår, stjerne-burst, revne).

## Bevægelse
- Klip ca. hver 5 s. Inde i skuddet bygges scenen op: brikker popper ind på 2'ere med backO (bygning nedefra, skilt fra toppen). Derefter tænder vinduerne ét ad gangen, og skårene springer ud forskudt med 2 frames imellem.
- Hjertet pulserer på hver ottendedel (1,13× i 2 frames). Kameraet bobber på beatet og har en langsom drift.

## Kode
`stil-overgange/template/stile-pro.html`: `shotA1` (blok + vinduer + skilt), `shotA2` (profil + skår + ring + stjerne + hjerte), stil `'cut'` i `paintWord`, `outroLayer` (outro i N27-look).

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
