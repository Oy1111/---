# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- Når et produkt nævnes (fx "Capri-Sun"), vil brugeren se det tydeligt som DET produkt. Mærkets foto/logo må ikke kopieres → tegn en egen, genkendelig version (form, materiale, sugerør osv.) med navnet som tekst, og animér den på ordet (fald ind, lys-sweep, detalje der reagerer).
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: Mas - Småting · Lang lukketid (Remotion, lang-eksponerings-natfoto gennem en søger, 25 scener, præcis 55 s = vers 1 + hook ×2; Måne-intro udeladt). Projekt: `mas-smaating/`.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- **Lys-stile i Remotion:** `templates/remotion-lys/` (Trail/ribbon i perspektiv, StarTrails, Halo, Bokeh, Street3D, parametrisk silhuet med rim light, søger-HUD + iris, lyspen-tekst, postfx). Én stil-motor = hurtigt til 25 scener.
- **Vokal + præcis sync:** `scripts/ord/separate.py` (spleeter via sherpa-onnx, ingen tensorflow) → Whisper-verifikation på vokalen → `scripts/ord/snap.py` (onset-snap ±0,12 s). Hook 2 låses til hook 1 med `snap.py --repeat` (Småting: 9,605 s, korrelation 0,96).
- **55 s ud af en længere sang:** vælg vers + hele hooket ×2 som ét sammenhængende stykke, læg outroen over starten af næste vers, og fade lyden ud over de sidste ~2,5 s.
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Wikimedia/Openverse giver ofte 429 (delt IP) og Octen 403 – stol ikke på billedsøgning; tegn selv eller brug brugerens egne billeder.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- Kamera-hjælpere skal give ABSOLUTTE koordinater; en `handheld()` der gav offsets, flyttede hele scener ud af billedet.
- Lysstriber tæt på kameraet bliver kæmpe flader → begræns bredden og start dem ≥1,5 enheder foran kameraet.
- Store glødende halos med hvid kerne ligner grå skiver; kerne kun på små lys og solen.
- Fødder/hænder set oppefra ligner klatter (sko på pedal = "dumpling"). Vis handlinger i profil, med benet der kommer fra kroppen.
- Postfx med fuld bloom vasker hvide flader og tekst ud i stile, der allerede gløder → `templates/remotion-lys/postfx.sh` (tærskel 0,7, opacitet 0,3/0,4, gamma 1,0). Den kan også tage en ny lydfil som 3. argument (blødere fade).
- Korn gør den færdige MP4 ~100 MB (55 s): commit den ikke; send den med SendUserFile.
- Origami/fugle i lysstreg: fire spidser op = krone. Lad vingerne overlappe og hælde samme vej, hals og hale i fladere vinkel, og fyld fladerne svagt.
