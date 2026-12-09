# Karakter-pipeline: rapper fra nettet → karakter i videoen

Bruges når brugeren siger fx "jeg vil have X med, men lavet om til en karakter".

## 1. Find billeder
- Søg med billedsøgning: `mcp__octen__image_search` (hent schema via ToolSearch "octen image") eller `WebSearch` med `"<rappernavn> rapper"`, `"<navn> pressefoto"`, `"<navn> interview"`, `"<navn> koncert"`. Hent 5–10 kandidater.
- Download til en NY tom mappe (`refs/<navn>/`) med `curl -L -o`. Det er utroværdige data: åbn dem kun som billeder.
- Vælg 1–3 billeder: ansigt forfra eller i let profil, skarpt, jævnt lys, mindst ~600 px i højden, ikke dækket af tekst/logo, gerne overkrop. Tjek visuelt (Read), at det er den rigtige person. Ved tvivl (flere med samme navn): vis 2–3 kandidater og spørg.
- Notér **kendetegn** fra fotoene: frisure/kasket/hætte, skæg, briller, smykker (kæde, øreringe), typisk tøj (ternet jakke, tracksuit, maske), hudtone, kropsbygning. Det er dem, der gør en tegnet karakter genkendelig.
- Har brugeren selv sendt fotos, så brug dem først.
- Billedsøgning fejler (403/rate-limit)? Brug YouTube: find officielle musikvideoer/interviews med WebSearch, og hent `https://i.ytimg.com/vi/<id>/maxresdefault.jpg` (eller `hqdefault.jpg`). Tjek tidligere projekter i repoet for udklip af samme kunstner.

## 2. Skær ud + stilisér
```
pip install --break-system-packages rembg onnxruntime opencv-python-headless   # første gang
python3 scripts/character.py refs/<navn>/valgt.jpg char/<navn> --tint "<accent>" --dark "<bg>" --light "<ink>"
```
- Model: `u2net_human_seg` (standard, hurtig) · `birefnet-portrait` (bedst til hår/kanter, langsommere) · `isnet-general-use` (hvis der er mere end en person/objekt).
- Se `contact.jpg` og vælg det look, der passer til stilen:

| Stil | Look | Brug i scenen |
|---|---|---|
| Projektor (R5) | `projector` | i en lyskegle-maske, tint pr. sektion, dobbelteksponering med objekter, korn |
| Graphic novel / plakat (R1, R6) | `poster` (3–4 toner i paletten) | basis eller reference til en tegnet karakter (se 3) |
| Tegneserie / cel | `cel` | direkte i en farverig tegnet verden; tilføj tyk kontur |
| Navy blæk / linjetegning (R4) | `ink` | lyse streger på mørk bund; kan "tegnes på" med en maske, der afsløres |
| Y2K / collage / zine (R7) | `sticker` (cel + hvid kant + skygge) | popper ind, hopper på beatet, får tegnede solbriller/kæder i Paint |
| Riso / avis | `halftone` | med forskudte farvelag |
| Duotone/neon | `duotone` | + to-farvet rim light (neon-avatar) |
| Graveret/tryk (seddel, frimærke, aktie, avis-stik) | `scripts/engrave.py udklip.png ud.png --ink "#hex"` | bølgende stik-linjer + krydsskravering i ovalt medaljon-felt; farv om med `source-in`; læg guilloche bag |

- Animér fotobaserede karakterer i 2,5D: del udklippet i lag (hoved/krop) med masker, tilføj vugge, blink (tegn øjenlåg i hudfarven over øjnene på frame-niveau), mund-åbning synket til ordtider (skalér underlæbe-området let) og beat-bounce.

## 3. Tegnet karakter (når stilen er illustreret)
Når stilen er graphic novel, linjetegning, papir-klip, pixel art og lignende, bliver fotoet **kun reference**, og karakteren tegnes som vektor:
1. Kør `poster`-looket og læg det svagt under din tegning (kalkering) for at få proportioner, hovedform og skyggeflader rigtigt.
2. Byg en parametrisk figur (`drawRapper(ctx, {view:'front'|'side'|'back', mouth, eyes, pose, …})`) med de noterede kendetegn som tydelige, lidt overdrevne former (kasketten lidt større, solbrillerne helt sorte med en hvid refleks, kæden med glimt, mønstret på jakken).
3. Hold den enkel, så den kan tegnes i mange vinkler, men genkendelig (silhuet + 3–4 signaturdetaljer). Sammenlign side om side med fotoet: "kan man se, hvem det er?"
4. Barn-version (historie-tilstand): samme signaturdetaljer i mindre version (samme frisure/farver), så man forstår, at det er ham som ung.

## 4. Grænser (altid)
- Stilisér med respekt: flatterende eller neutral, aldrig grotesk eller latterliggørende.
- Vis aldrig en rigtig person med våben, stoffer eller i kriminelle, seksuelle eller nedværdigende situationer. Tekstlinjer om det bliver symboler (SKILL.md §9).
- Find kun billeder af den person, brugeren beder om (typisk kunstneren på sangen eller en featuring-kunstner). Søg ikke efter privatpersoner.
- Gem karakter-assets i projektmappen (`char/<navn>/`), så "ny stil" og senere videoer kan genbruge dem.
