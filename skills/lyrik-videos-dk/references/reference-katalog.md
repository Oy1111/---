# Reference-katalog: hvilken video viser hvad

Brugerens 37 referencer: V1–V5 og N01–N32 (N28 = N15). N30 dugget glas, N31 grime-zine (Wesmo – Top Boy, elefanthue), N32 musikvideo bag muren (DC ft. Jamaika): se `stil-katalog.md` familie 19–21 og `rapper-og-musikvideo.md`. Fulde noter og kontaktark ligger i repoet under `traening/referencer/` (`NOTER.md`, `ark/`). De er alle edits fra andre skabere: kopiér aldrig deres figurer, watermark eller handles (MusikFraFloor, @404musikdk). Brug kun grammatikken.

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
| Sko-tramp-wipe | V1 | Kæmpe sneaker træder ned, shake + støv, skub ind i det sorte | `stil-kit.html` `segPikto` |

## Overordnede mål (målt)

- 576×1024, 30 fps. Ny scene hvert 1,3–2,5 s i piktogram-stilene. Lange tagninger i streg- og nat-stilene.
- Tekst i den øverste zone (y 8–35 %). Småord i italic serif, nøgleord i Anton (rødt eller stilens accent).
- Finish-tal pr. video: `traening/referencer/finish_scan.txt` (sort-niveau, korn, vignet, kant-skarphed).
