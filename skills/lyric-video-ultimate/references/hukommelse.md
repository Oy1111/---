# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- **Altid vandmærket MUSICFRAMES** (brugerens navn, 2026-12-16): lille og gennemsigtigt, centreret lige under notens plads (y≈1310), på alle videoer hele vejen igennem (også når noten er væk).
- **Altid en NOTE – kun i starten** (2026-12-16, rettet samme dag): SORT afrundet label med hvid fed tekst midt på skærmen (y≈0,645 H), toner ind og ud i de første ~4 s og er væk resten af videoen, fx "POV: …" eller "<kunstner>s mest undervurderede sang?". Referencerne er danske; til engelske sange skrives noten på engelsk. Se SKILL.md §7 → NOTE.
- **Videoerne skal ALTID loope** (2026-12-16, vist med skærmoptagelse af TikTok-edits): sidste billede = første billede med outroen ovenpå, ingen fade til sort, lyd der looper på slaget. Se scene-haandvaerk.md → Loop.
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: Dave & Tems - Raindance · Det gyldne regnmaleri (canvas maler-motor, olie-impasto, 15 scener, 55,8 s = 33 takter, looper: finalen ender i åbningens cover-himmel; vers 1 + Tems' pre-hook, outro oven på de sidste to linjer). Projekt: `dave-raindance/` i repoet.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- **Engelske ordtider:** `scripts/ord/fw_multi.py` (faster-whisper medium.en + small.en, 5 start-offsets) → `fw_median.py` (median pr. ord). Ret de ord, hvor kørslerne er uenige, manuelt i overrides.
- **Malede stile:** `templates/maler-motor/` (grov scene i 360×640 → penselstrøg der koger hver 3. frame → glød → skarpe overlays). Albumcoveret (renset for logo/tekst med cv2.inpaint) kan bruges som verden i første og sidste scene.
- Rapperen som malet karakter: Wikimedia-pressefoto (CC BY-SA) → `character.py` udklip → farvegradér mod paletten (mix ~.7) → mørkere `tintImg()`-version til natscener.
- Slå ord op pr. linje (`at(linje, ord)`) – aldrig "n-te forekomst" i hele sangen.
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- faster-whisper: `av.open(... metadata_errors)` TypeError → læs lyden med soundfile og giv numpy-array. HF Hub 429 → retry-løkke. Hele sangen kan hænge → transskribér kun afsnittet. Korte 0,8 s-vinduer med medium.en er alt for langsomme (encoder padder til 30 s).
- Tekst malet ind i scenen (skilte, skærme) blev ulæselig efter penselstrøgene → tegn den i `over()` efter malingen.
- Tegnede figurer så robot-agtige ud med tykke kapsel-lemmer og blåt jakkesæt → tilspidsede lemmer, varme mørke farver, rim light, hår/ansigtsskygge.
- Lys-figurer (coverets glød) brændte ud i hvidt → lav glød-alpha og bloomThr .7.
- Krydstoning mellem to tekstbidder gav ord oven i hinanden → `chunkWin()` (ingen overlap).
