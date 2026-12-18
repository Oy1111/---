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
- 2026-12: NorthSideBenji - Left Hollywood · Den levende seddel (canvas graverings-motor, pengeseddel/intaglio, 17 scener, 57,4 s = 21 takter, looper: finalen lander i åbningens hele seddel; brugeren bad om 55 s, men verset fra "I'll use you as a focal point" til "But for now" fylder alene 54,7 s, så det blev 21 takter – sig det og tilbyd 55 s-version). Projekt: `benji-left-hollywood/` i repoet.
- 2026-12: King Von - Don't Want to Be Me · Natkridt (canvas kridt-motor, fortovskridt på våd asfalt, én karré + 18 stationer, 55,08 s = 28 takter, looper: kameraet kører én gang rundt om karréen og lander i åbningens kridt-portræt). Brugeren bad om 55 s: hook 2 + hele verset til "bad news, huh?" = 28 takter = 55,08 s. Projekt: `kingvon-dont-want-to-be-me/` i repoet.
- 2026-12: Pop Smoke - Got It On Me · Rosevinduet (canvas glas-motor, blyindfattet farveglas, 2 lancetter med 25 medaljoner + rosevindue, 53,925 s = 20 takter = hook 1 + vers 1, looper: kameraet stiger én periode op ad vinduet til næste rose, og hook 2 starter lige efter med samme lyd). Brugeren bad om 55 s; 53,9 s er det naturlige loop – tilbød 55 s-version. Projekt: `popsmoke-got-it-on-me/` i repoet.
- 2026-12: Ukendt Kunstner - Uden Dig · Solkopien (canvas cyanotypi-motor, solkopier på et valnøddebord i eftermiddagssol, 16 stationer + rekvisitter, 55,958 s = 19 takter = intro-takt + vers 1 til hookens "uden dig?", looper: kameraet kører én periode ned ad bordet og lander i åbningens portræt; "Hva' sku' jeg gøre uden solskin?" følger lige efter i sangen). Brugeren bad om 55 s; 55,96 s er 19 hele takter. Hans Philip som tonet cyanotypi-portræt (Deezer-foto), note "Send den til den, du ikk' ku' undvære". Projekt: `ukendtkunstner-uden-dig/` i repoet.
- 2026-12: Ndotz - Embrace It · Blik-jackpotten (canvas blik-motor, litograferet blik-spilleautomat med 12 paneler på et hjul, 54,259 s = 26 takter à 2,0869 s = intro-takt + hook + vers til "Only you, and me", looper: hjulet lander på jackpot-plakaten igen, og "Homebody" følger lige efter i sangen). Brugeren bad om 55 s; 54,26 s er 26 hele takter. Ndotz er halvtone-tryk på en blikplakat (Deezer-foto), note "POV: this hook lives in your head". Projekt: `ndotz-embrace-it/` i repoet.
- 2026-12: Ndotz - Embrace It (edit v2) · Voksprintet (canvas stof-motor, afrikansk voksprint, 14 stykker stof + portræt-stof, samme timing og lyd som v1 = 54,259 s, looper: sidste stof kastes ind som portræt-stoffet, farverne vaskes tilbage til voks, og banneret går fra EMBRACE IT tilbage til NDOTZ). Brugeren skrev bare "New style" → tilstanden "ny stil, samme timing". Note "POV: she bad and you like this". Projekt: `ndotz-embrace-it-v2/` i repoet.
- 2026-12: Dave & Tems - Raindance · Det gyldne regnmaleri (canvas maler-motor, olie-impasto, 15 scener, 55,8 s = 33 takter, looper: finalen ender i åbningens cover-himmel; vers 1 + Tems' pre-hook, outro oven på de sidste to linjer). Projekt: `dave-raindance/` i repoet.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- **Engelske ordtider:** `scripts/ord/fw_multi.py` (faster-whisper medium.en + small.en, 5 start-offsets) → `fw_median.py` (median pr. ord). Ret de ord, hvor kørslerne er uenige, manuelt i overrides.
- **Malede stile:** `templates/maler-motor/` (grov scene i 360×640 → penselstrøg der koger hver 3. frame → glød → skarpe overlays). Albumcoveret (renset for logo/tekst med cv2.inpaint) kan bruges som verden i første og sidste scene.
- Rapperen som malet karakter: Wikimedia-pressefoto (CC BY-SA) → `character.py` udklip → farvegradér mod paletten (mix ~.7) → mørkere `tintImg()`-version til natscener.
- **Graverede stile:** `templates/graverings-motor/` (tone → pixel-pass med verdens-forankrede intaglio-linjer + linje-oktaver = uendelig zoom fra hel seddel til makro; guilloche/rosetter/mikrotekst; blindpræg→tryk-nøgleord; UV-lampe; overgange dive/press/flip). Rapper-portræt: pressefoto → `character.py` udklip → tonebillede (CLAHE, lysere midtoner) → tegnes i en oval og graveres live (zoom ind i brilleglasset virker).
- En hel video som ÉT objekt (fantasi-pengeseddel) + "plader" (vignetter i samme design-system) gav en stærk rød tråd. Dobbeltbetydninger: trap → musefælde med en 1-seddel som agn, tank → pansret pengebil, Frank's → FRANCS-seddel stemplet NO, nothin' → tom plade med 0-vandmærke, fake → UV-test ("REAL ONE" lyser).
- **Kridt-stile / én verden med kamera-rejse:** `templates/kridt-motor/` (procedural asfalt med højdekort → kridt-pass pr. pixel, så kridtet sætter sig på stenene; lampekegler, vådt skær, regn; stationer langs en rute rundt om en karré; boble-bogstav-nøgleord). Rigtige ting (mønt, sko, avis, revne) oven på kridtet giver kontrast og "wow".
- Rapperen som gadekunst-kridt bagfra (coverets pose) virker respektfuldt og kræver intet ansigt.
- **Glas-stile / periodisk verden:** `templates/glas-motor/` (flade farveformer → pixel-pass med bly, Voronoi-snit, glastekstur, baglys, frost, grisaille). En verden, der er periodisk i rum OG tid (kopi n ved y − n·PERIOD med tiden t − n·TOTAL), giver et loop helt automatisk – slut-hændelser skrives som negativ tid i næste kopi.
- Bevægelses-uskarphed langs kameraets skærm-hastighed + skarp tekst ovenpå gør hurtige pisk-pans (70–146 px/frame) behagelige og læselige.
- Uncial Antiqua som glasbogstaver er læselig; ord står svagt (.48 lys) før de synges og tændes på ordet.
- Rapperen som stiliseret mindefigur i glas (bedende, lukkede øjne, stjernekrone) kræver intet foto og er respektfuld.
- `scripts/loop_check.py side.html`: renderer frame 0 og TOTAL−1/FPS og viser forskellen i bånd. Kør det før hver endelig render.
- Slå ord op pr. linje (`at(linje, ord)`) – aldrig "n-te forekomst" i hele sangen.
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.

- **Blik-stile:** `templates/blik-motor/` (flade lag: lak, materiale og højde → blik-pass med pude-præg, softbox-refleks, halvtone, slid og pærer).
  - Et fast kabinet med et hjul, der skifter panel, gav en tydelig rød tråd og et automatisk loop (panel 12 = panel 0 med negativ tid).
  - Bliklegetøj som ord-hændelser (høj-stryger, muldvarpe-spil, gribemaskine, radiobiler) passer til flirtende hooks.
- **Ord-hændelser i skærmrum** (LIKE-sticker og læbestiftkys på glasset) overlever overgangen. Brug det, når et nøgleord lander i et spin eller klip.
- **Tempo:** krydskorrelation af chroma mellem hook 1 og hook 2 (66,79 s = 32 takter) fastlåste takten præcist (115 BPM). librosa gættede 112.
- **Tekst og titler:** blikplader, der viser stålryggen før ordet og vipper om på ordet (hængsel forneden). Titlen vipper ind i krone-skiltet + plakatens bånd i outroen.

- **Stof-stile:** `templates/stof-motor/`.
  - Voks→farve på nøgleordet (formen står hvid og farven flyder ud fra et punkt) er en tydelig ord-hændelse, der virker til alle motiver.
  - Stof-kast (næste stof kastes ind med bølget kant, søm og skygge) er en flot og billig overgang.
  - Lodrette folder (bølger med stor ku, lille kv) ligner hængende stof. Runde bølger i alle retninger lignede skyer/snavs.
- **Klip-planlægning først:** `scripts/klip_plan.mjs timing.js` gav CUTS før scenerne blev bygget, og `overgang_check` var grøn i første forsøg.
- Mange pisk-pans inde i samme stof (1000+ px på 0,3–0,4 s) virker energisk, når scenerne er mønstrede.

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
- Hvidt vandmærke forsvandt på lyst papir → vandmærkets farve skal følge baggrunden (`measureWM()`).
- Mørk tekst forsvandt ved makro-zoom ind i et mørkt ansigt → tekstfarven skal følge baggrunden (`chunkL()`).
- `destination-out` (huller i et stempel) direkte på scene-lærredet gennemhuller ALT under → tegn stemplet i sit eget lærred først.
- Halation-film-look blæser lyst papir ud → kun højlys over ~0,9 må gløde.
- Producer-tag lige før verset og næste vokal lige efter gjorde et helt-takt-loop umuligt med START efter tagget → lås SLUT før næste vokal (minus crossfade) og regn START baglæns (`loop_audio.py --bars N --barlen SEK`); stille intro-lyd før START er OK.
- `timeout` på en ffmpeg-kommando dræbte postfx midt i og efterlod en halv MP4 (42 MB) → kør lange encodes i baggrunden uden timeout, og tjek varigheden med ffprobe før levering.
- Krydstoning mellem to tekstbidder gav ord oven i hinanden → `chunkWin()` (ingen overlap).
- Gentaget hook: `fw_median.py` blandede de to gentagelser (spredning 4–40 s) → median af den STØRSTE klynge (±0,6 s) + monoton rækkefølge (rettet i scripts/ord/fw_median.py).
- Kontur-tryk i et separat lag over farverne: baggrundens mønster-streger skinnede igennem forgrunds-motiver → `dye()` visker kontur-laget ud under hvert fyld.
- Global funktion `at(x, y, …)` i motoren kolliderede med timing.js' `at(linje, ord)` → giv motorens hjælpere andre navne (`tf`, `T`).
- Helte-motiver tegnet i "naturlig" størrelse (300 px) var for små på 1080×1920 → skalér hovedmotivet til ~45–60 % af bredden.
- Motiv i samme farve som bunden (safran-hat på safran-stof) forsvandt → tjek kontrast mellem motiv og repeat.
- Fodspor tæt efter hinanden lignede en perlekæde → hold afstand, forskyd venstre/højre, og giv dem en svang.
- Stof-tekstur (crackle, vævning, korn) giver store filer: 84 MB ved crf 21 / maxrate 12M (under 100 MB, men hold øje).
- Whisper hørte "78th, grandma" som "San Diego in my" → stednavne/tal i rap skal ofte sættes manuelt (overrides) ud fra naboord.
- Octen-billedsøgning gav 403 igen → YouTube-thumbnail `i.ytimg.com/vi/<id>/maxresdefault.jpg` indeholder ofte coveret.
- Stationer langs en rute overlappede, fordi afstanden (~440) var mindre end tegningens højde (~900) → to baner skiftevis + større karré.
- En sen station tæt på startpunktet blev tegnet færdig og sås i slutbilledet, men ikke i startbilledet → loop-hop. Fang det med `loop_check.py`.
- `render.mjs stills … --scale 0.5` tolkede 0.5 som et ekstra tidspunkt → rettet (værdien efter et --flag springes over).
- Commons/Wikipedia-API gav 429 og Octen 403 igen → stilisér kunstneren uden foto (glasfigur, silhuet, bagfra), når der ikke er et foto.
- Grenze Gotisch/fraktur i versaler var ulæselig som sangtekst → kun til titler/inskriptioner; sangtekst i Uncial Antiqua eller en tydelig serif.
- `destination-in`-maske pr. verdens-kopi slettede de andre kopier → én samlet maske-sti for alle kopier.
- Bevægelses-uskarphed regnede hastigheden med `camAt(t − 1/120)` ved t = 0, men `camAt` brugte `pmod(t)` uden at forskyde y → hastighed = én PERIOD og spøgelses-kopier i frame 0. Periodiske kamera-funktioner skal give næste/forrige kopi uden for [0, TOTAL). `loop_check.py` fangede det (diff 9,8 i stedet for 2,4).
- **Cyanotypi-stile / fotogram:** `templates/cyanotypi-motor/` (ark med lysfølsom belægning → pass med eksponering/skyl/vådt; ting blokerer lyset = hvide silhuetter; rigtige ting i farver ligger ovenpå og løftes af på ordet). Fremkaldelse og blegning ER ord-hændelser: "uden dig" → hendes print bleges væk; "glemmer … minder" → tre minder bleges ét ad gangen.
- **Kunstnerfoto når Commons/Octen fejler:** Deezer API `api.deezer.com/search/artist?q=<navn>` → `picture_xl` (1000×1000, uden login).
- **Dansk tempo:** librosa gættede 107,7 BPM, men taktlængden var 2,945 s (4/3-fejl). Mål takten ud fra afstanden mellem vers 1 og vers 2 (krydskorrelation af chroma) eller autokorrelation af onsets, og tjek det mod sangteksten.
- **Danske ordtider:** `fw_multi.py` tager fulde repo-navne (`mobiuslabsgmbh/faster-whisper-large-v3-turbo`, `--lang da`), og `fw_median.py` har et ALIAS-kort for talesprog (hva'→hvad, sku'→skulle, ikk'→ikke …).
- Stationer placeret med `SY(tk) = Y(tk) + 80` ud fra kameraets fartprofil står altid midt i billedet på deres nøgleord. Langsomme zoner til lange stationer, normaliseret, så loopet holder.
- Glimt/flimmer med `sin(t*7.3)` er ikke periodisk i TOTAL → brug `sin(2π·k·t/TOTAL)` til alt, der kan ses ved loop-punktet.
- `argparse` læser `--offsets -1.2,…` som et nyt flag → skriv `--offsets=-1.2,…`.
- Pixel-pass dividerede med alpha → forkerte farver. `getImageData` er IKKE præmultipliceret.
- Debug-script med Playwright under `file://` gav "tainted canvas" → start Chromium med `--disable-web-security --allow-file-access-from-files`.
- `block(L, poly(...))` tegnede ingenting, fordi sti-funktioner kun bygger stien → brug `blockP` / `fillP` til stier.
- Mange overlappende ting (fjer) med fuld skygge blev næsten sorte → dæmp skyggen pr. ting (`shK`).
- Bidder overlappede, når sidste ord + 0,16 s gik forbi næste bids start → `chunkStart = max(t0 − .2, forrige chunkEnd)`.
- Spin lagt på downbeats (lige før næste linje) ramte linjens SIDSTE nøgleord ved alle 12 skift → læg overgangen i pausen mellem sidste nøgleord og næste første (`scripts/overgang_check.mjs` fanger det).
- En `const` på topniveau, der bruger en konstant fra en senere indlæst fil (`PH` fra main.js i panels.js), kaster ReferenceError og dræber resten af filen (`THEME` "before initialization"). Samme globale `const`-navn i to filer (`OUT`) → "already declared".
- Halvtone-prikker direkte på en farvet baggrund gjorde ansigtet grumset → læg en papir-silhuet (masken som alfa) under prikkerne (`scripts/halftone.py` laver begge).
- Kabinettets uigennemsigtige rude-felt dækkede hjulet, da outro-pladen blev tegnet med `keep` → ryd rude-området i lagene først.
- `fx: true` (spejlvendt objekt) spejlvender også teksten på det (radiobil "2" blev "S") → tegn teksten med `fx: false`.

