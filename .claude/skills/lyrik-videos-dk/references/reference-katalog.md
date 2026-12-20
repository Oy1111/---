# Reference-katalog: hvilken video viser hvad

Brugerens 34 referencer: V1–V5 og N01–N29 (N28 = N15). Fulde noter og kontaktark ligger i repoet under `traening/referencer/` (`NOTER.md`, `ark/`). De er alle edits fra andre skabere: kopiér aldrig deres figurer, watermark eller handles (MusikFraFloor, @404musikdk). Brug kun grammatikken.

## Nye referencer (2026-12-20)

- **R1** "Jamaika – Blændet Af Penge" (24,5 s): 3D-tankstation om natten, pumpe-display der tæller med sangen, rapperens s/h-foto i lyskasse, Anonymous-maske på slangen, indbetalingskort, flyvende 1000-kr-sedler, whip-pans.
- **R2** profil-scroll (60 s): udklippede crew-fotos med ALDI/LIDL-skilte og casino-jetoner, dugget glas med rykker/lønseddel/sedler, Nokia vs. iPhone med patroner, "2 steppers", YouTube 2012, Branco-hjertet.

Fuld analyse og opskrift: `aegte-3d-historie.md`.

- **R3** Gilli-edit (40,8 s): duggede brusedøre; teksten skrives i duggen med dryp; rapperens ansigt gennem tørrede striber; gitter af øjne; rykker, lønseddel og kommunebrev; 1000-kr-sedler; hånd- og fist-bump-udklip; polaroid af silhuet-gruppe; varmt solnedgangsfoto af en gade.
- **R4** DC ft. Jamaika-edit (43 s): rapper og crew klippet ud af musikvideoen med hvid kant, mellem sløret baggrund og murstensmur i forgrunden; ALDI/LIDL-logoer, casino-chips, sedler, hvide silhuetter popper op; røde nøgleord med hvid kant; LIKE/FØLG/SKRIV på muren.
- **R5** Ukendt Kunstner-edit (51,4 s): YouTube 2012 med rapperen udklippet; rigtige fotos af boligområder og Street View; Google-autoudfyld; Windows XP-popups; Danmarkskort, krone, kassettebånd, MP3-konverter.
- **R6** B100-edit (25 s): mørk flat lay oppefra med knaptelefon og iPhone (egen skærm), hylstre, afrivningskalender; luftfoto af bil om natten; låseskærm med ubesvarede opkald.

R3–R6 er analyseret i `foto-25d-collage.md` §1: ét gennemgående sæt pr. video, kun rigtige billeder, én ting pr. linje.

## Scene-typer → reference → vores opskrift

| Scene-type | Reference (tid) | Hvad der sker i referencen | Vores kode |
|---|---|---|---|
| Lyskegle som scene | N21 | Sort bund, diagonal creme lyskegle; tre høje figurer i trenchcoat og hat går i lyset med skygger | `piktogram-noir.html` `sAB` |
| Lys → billygte | N21 | Keglen glider/klapper ned og bliver forlygtens kegle; rød cabriolet kører ind | `sAB` (morph af keglens hjørner) |
| Bold rulles ind og sparkes | N21 | Fabrik med skorstene (røde ringe, røg); bold ruller, spiller sparker | `sC`, `ballC`, `player` |
| Mand → røg → cigar | N21 | Klo-skyggemand bliver grå og kornet, opløses i røg; røgen kommer fra en cigaret i et askebæger | `sDE` (`smokeFill`, `FIN.plume`, morph) |
| Kort folder ud i lyset | N21 | Lyset åbner sig, Italien-kort i rødt vokser | `sDE` + `denmark()` |
| Speedometer 250 | N21 | Speedometer vokser, nål til 250, fart-streger | `sF`, `speedo()` |
| Delt sort/hvid tekst | N21 | Ord der står over keglens kant er halvt hvidt og halvt sort | `FIN.lumMask` + `textPass` |
| Hjerte-lås med øje | V3 (start) | Rødt 3D-ekstruderet hjerte med plade, skruer og nøglehul; øje kigger ud | `lyrik-showcase.html` `heartLock` |
| Rapper med mikrofon | V3 | Zoom ud: rapper i ternet jakke, baglæns kasket, solbriller, mikrofon; skygge på murstensbue; hjertet på brystet | `s2`, `rapper`, `wall`, `silShadow` |
| Hjertet åbner i 3D → døre | V3 | Zoom ind i hjertet, det drejer og åbner; koncentriske hjerter → korridor af røde/grå/creme døre der åbner sig | `heartLock({open,morph})`, `s3` |
| Billedramme / lampe-portal | V3 | Billedramme med lampekegle som portal til næste scene | (ikke bygget endnu: brug `light()` + ramme) |
| Sedler, bundter, tal-skilt | V3 | Illustrerede 1000-kr-sedler, stakke, skilt "38 LAPPER 38.000 kr." | `s7`, `note`, `bundle` |
| YouTube 2012 | V4 | Side med afspiller, note-pille "Kan du huske, da man så lyrics sådan her?", gule pop-up-skilte med X, MS Paint, Google autocomplete, Street View, udklippede fotos | `s4`, `player`, `ytWord` (+ `stil-kit.html` til XP/BSOD) |
| Diskette → sol/måne → by | V5, N07 | Cover/diskette på mørk bund med ætsede bølgelinjer; skodden glider, navet bliver hvid måne/sol; realistisk ætset København (kanal, vindue, roser) eller figur på tag | `s1`, `floppy`, `hub`, `city()` (3D pop-up-kanal), `ENG` |
| Projektor med fotos | N10 | Projektor i mørkt rum viser rigtige fotos og grafik; tinte-split; vinyl, knust glas | `s5`, `projImg` |
| Landkort med rute | N07 | Danmarkskort med rød stiplet rute (Lolland → Skagen) | `denmark()` + stiplet path med `setLineDash` |
| Partikler → form | V2 | Slik strømmer ud og lægger sig som et kranie | `stil-kit.html` `candies[]` (stil-overgange) |
| Tællende pumpe-display + rapperfoto i lyskasse | R1 | Pumpen tæller kr/liter hele sangen; fotoet sidder over displayet | `aegte-3d/` `mkPump`, `pumpDisplay`, `pumpState` |
| Regninger falder på bordet → BETALT-stempel | R1, R2 | Indbetalingskort/rykker i nærbillede, rød glød på REGNINGER | `aegte-3d/` `drop()`, `rykker()`, `stempel()` |
| Sedler regner ned i 3D | R1, R2 | 1000-kr flagrer, drejer og lander | `aegte-3d/` `banknote()` + flutter i `updWorld` |
| Butiksskilt tænder på ordet | R2 | ALDI/LIDL-logo popper op på ordet | `aegte-3d/` `nettoSign`, `lidlSign` + lysstofrørs-flimmer |
| POV-hånd med mønter | (egen) | Mønter lander én ad gangen i hånden på "tæller hver krone" | `aegte-3d/` `mkHand` + `COIN_T` |
| Sko-tramp-wipe | V1 | Kæmpe sneaker træder ned, shake + støv, skub ind i det sorte | `stil-kit.html` `segPikto` |

## Overordnede mål (målt)

- 576×1024, 30 fps. Ny scene hvert 1,3–2,5 s i piktogram-stilene. Lange tagninger i streg- og nat-stilene.
- Tekst i den øverste zone (y 8–35 %). Småord i italic serif, nøgleord i Anton (rødt eller stilens accent).
- Finish-tal pr. video: `traening/referencer/finish_scan.txt` (sort-niveau, korn, vignet, kant-skarphed).
