---
name: "lyric-video-ultimate"
description: "Hoved-skill til TikTok lyric-videoer (9:16, Remotion, ægte 3D eller 2,5D) for danske rappere: idé-motor der finder et nyt koncept hver gang, stil-katalog (inkl. nye stile), præcis ord-sync, render-pipeline og en edit-log der gør hver video bedre end den forrige. Brug når brugeren beder om en lyric-video / edit / 'ny stil' til en sang."
---

# Lyric-video ULTIMATE

Den samlede skill. Den bygger ovenpå `lyric-video-cinematic` (ord-sync, regler om våben/stoffer/brands, typografi-grundregler) og stil-skillene (`en-tagning-lyric-stil`, `neon-avatar-lyric-stil`) og tilføjer tre ting:
1. **Idé-motoren** (afsnit 2): en fast metode, der hver gang skal finde et NYT koncept og mindst ét nyt trick.
2. **Stil-kataloget** (afsnit 3 + `styles/`): alle stile samlet, så der vælges bevidst – og nye stile gemmes her.
3. **Edit-loggen** (afsnit 7): efter HVER video skrives hvad der virkede, hvad der fejlede, og hvad næste video skal prøve. Læs loggen FØR du starter. Skillen skal blive klogere for hver edit – uden at brugeren beder om det.

Svar på dansk. Byg altid i Remotion i repoet (`<kunstner>-<titel>/`), commit + push når videoen er færdig.

## 1. Input → hurtig plan
- Lyd (mp3), kunstner, titel, tekst, ønsket længde (standard 55 s).
- Find sangens struktur med en grov Whisper-scanning (6 s vinduer, hop 5 s) → intro / omkvæd / vers. Vælg vinduet, så **omkvædet + et helt vers** er med, og videoen slutter på et færdigt ord. Hvis hele det ønskede ikke kan nå at være der, så prioritér: hook-linjen først > helt vers > intro-linje > lang outro.
- Sig til brugeren i én linje hvilket udsnit (mm:ss–mm:ss) du har valgt og hvorfor.

## 2. Idé-motoren (gør det HVER gang, skriv svarene ned i shotlisten)
1. **Find sangens egen metafor.** Læs teksten efter et billede som kunstneren selv bruger ("blokken, som casino"; "spørgsmålene sætter sig fast"; "rutinen er et loop"). Det bliver HELE videoens verden – ikke bare én scene. Skriv: "Koncept: <én sætning>".
2. **Gør verden til et objekt/et spil/et sted man kan holde.** Prøv mindst tre af disse og vælg den stærkeste: modelbane/diorama på et bord · brætspil · flipperspil · snekugle · akvarium · spilleautomat · dukkehus · terrarie · pengeskab · walkie-talkie-kort · mobil-skærm · plade/pladespiller · ur · kort over byen. Skalaspring (kæmpe ting ved siden af miniature-verden) er gratis wow.
3. **Ord → hændelse-tabel.** For hver linje: nøgleord → bogstavelig hændelse i verden (helst en der *bevæger sig*: fordobles, rulles, poppes, falder, tændes, låses op). Brug dobbeltbetydninger. Tjek kataloget i afsnit 5 – genbrug gerne, men mindst 30 % af hændelserne skal være nye.
4. **Rød tråd + afslutning.** Et motiv der går igen (terninger, sjetonstakke, et ur) og en slutning der lukker konceptet (buret løftes, uret slår 00:00, lyset slukker).
5. **Ét nyt trick pr. video.** Noget der aldrig er brugt i en tidligere video (se loggen): ny tekst-animation, ny effekt, ny kamerabevægelse, nyt materiale. Skriv det ind i loggen bagefter med en vurdering.
6. **Forbudt-filter:** våben/skud → fyrværkeri, kamerablitz, champagneprop, startpistol-lyd uden pistol; stoffer → nævnes kun i teksten, billedet viser biler/sirener/fart; ingen rigtige logoer; kunstneren aldrig med våben/stoffer.
7. **Selvkritik før build** (skriv svaret): Er det her mere vildt end sidste video? Hvad ville brugeren kalde "kedeligt"? Ret det før du koder.

## 3. Stil-katalog
| Stil | Hvor | Brug når |
|---|---|---|
| Cinematisk 2,5D (canvas) | `lyric-video-cinematic` | malerisk lys/dis, én scene pr. frase |
| Én tagning (by/rum) | `en-tagning-lyric-stil` | brugeren vil "ingen sceneskift" |
| Neon-avatar / ægte 3D-karakter | `neon-avatar-lyric-stil` | kunstneren i midten, verden skifter bag ham |
| **Miniature-diorama (NY)** | `styles/miniature-diorama.md` | sangen har et sted/spil/system man kan bygge som model: blok, by, casino, fængsel, rute |
- Når brugeren siger "ny stil": vælg en stil der IKKE er brugt til kunstneren før, eller opfind en ny med idé-motoren og gem den som `styles/<navn>.md` + en linje i tabellen.

## 4. Teknisk opskrift (afprøvet)
**Ord-sync** (fuld forklaring i `lyric-video-cinematic` §8):
- Modeller: `sherpa-onnx-whisper-turbo` + `sherpa-onnx-spleeter-2stems-fp16` fra sherpa-onnx GitHub-releases (asr-models / source-separation-models) i `/tmp/mdl`. `pip install librosa sherpa-onnx soundfile`.
- Spleeter-API: `OfflineSourceSeparation(OfflineSourceSeparationConfig(model=OfflineSourceSeparationModelConfig(spleeter=OfflineSourceSeparationSpleeterModelConfig(vocals=…, accompaniment=…), num_threads=4)))`, `sp.process(sample_rate=sr, samples=stereo_T)` → `out.stems[0].data`.
- Fin-scanning: afkod [x, x+0,8] i trin på 0,1 s over hele udsnittet (≈ 0,5 s/afkodning på 4 kerner → 560 vinduer ≈ 6 min, kør i baggrunden). Ordet der STARTER vinduet = ordets start. Lange vinduer (2–3 s) fra et fast start bekræfter rækkefølgen.
- Omkvæd 2 er ofte samme optagelse som omkvæd 1: find forskydningen (her +17,05 s) og genbrug tiderne.
- `timing-tools/words.txt`: én linje = én tekst-bid, `*nøgleord`, `~kursiv`, `{stil}` hvor som helst på linjen, `_` = mellemrum i et ord (`*all_in`). `gen.py` skriver `src/data/timing.ts` + `src/data/events.ts` (navngivne hændelsestider brugt af scene og kamera – ret ét sted).

**3D i Remotion** (`@remotion/three`, se `jamaika-sugo/`):
- `remotion.config.ts`: `setChromiumOpenGlRenderer("angle")` + browser fra `/opt/pw-browsers/chromium_headless_shell-*/…`. Render `--gl=angle`. Simpel geometri + én skygge-spot ≈ 0,5 s/frame ved scale 1 med concurrency 4 (1650 frames ≈ 15 min).
- **Fast antal lys** (lysstyrke 0 når slukket) – aldrig lys der kommer og går (shader-genkompilering).
- **Kamera = nøgleliste** `K(ankomsttid, varighed, orbit(mål, afstand, højde°, azimut°, fov), drift)` + easeInOutCubic + langsom push-in mens shottet holdes. Ankomst ~0,1–0,15 s FØR ordet. Hvis to nøgleord ligger < 0,8 s fra hinanden, så vis begge i ét shot (fx telefonen viser "KONTAKT SVERIGE"), ellers når kameraet aldrig frem.
- **Tekst renderes som et separat lag** (komposition `Text`, ProRes 4444 med alpha) og lægges ovenpå EFTER efterbehandlingen af verdenen. Så kan verden få tilt-shift/bloom/korn uden at teksten bliver sløret.
- Kompositioner: `Sugo` (alt, til stills), `World` (kun 3D), `Text` (kun tekst). `render.sh` gør resten.
- Stills: `COMP=Sugo node stills.mjs out/stN t1 t2 …` (scale 0,5) → `out/sheet.py out/stN` laver kontaktark. Nye mapper pr. runde (rm af mapper kan blive blokeret).

**Tromle-tekst ("jackpot")** – nyt i denne skill: hvert bogstav i nøgleordet er en lodret tromle med 6 tilfældige symboler (7 $ ♦ ♣ ♠ ♥ ×2 A K Q J) der ruller ind (0,26 s, forskudt 0,035 s pr. bogstav) og lander med et lille hop. Guldfolie-gradient med lys-sweep. VIGTIGT: tromlens bredde skal styres af det rigtige bogstav (usynlig kopi i flow + absolut placeret kolonne), ellers giver de brede symboler store huller mellem bogstaverne. Stil-varianter: `double` (ekko-kopi + "×2"), `siren` (rød/blå skift + ryst), `stop` (rød), `sverige` (blå/gul streg under), `pop`.

## 5. Ord → hændelse-katalog (voksende – tilføj nye efter hver video)
- penge/peng'/skejs → sedler regner og bliver liggende; lacag → seddelbundter stables til et tårn; fordobler/dobblet → sjetonstakke fordobles med "×2"-skilt, to terninger kastes og lander på 6+6
- kontakt i et andet land → telefon ligger fladt, ringer, skærmen viser landet (flagfarver, ikke logo) + en bro mod bordkanten med landets navn
- skyde/skjuta/skud → fyrværkeri i landets farver (raket-spor + 90 gnister)
- casino/all in → roulette i gården, alle stakke skubbes ind mod midten
- Task Force/politi/stop → politibiler med blink (2 faste point-lights), bom ned, STOP-skilt der popper (hold det lille og under tekstzonen)
- sirener/fart → biler på ringvej accelererer, politi følger efter, top-down "jagt"
- champagne/pop → flaske tipper, prop flyver, skum-stråle + guldkonfetti over blokken
- habez/fængsel → bur på brættets hjørnefelt; "udenfor" → buret løftes, figuren går ud
- walaal/bror → to små figurer giver dap (helt tæt på – miniature-nærbilleder virker stærkt)
- (tidligere videoer: se `lyric-video-cinematic` §7–9 og stil-skillene)

## 6. Tjekliste før fuld render (fundet ved fejl – tjek ALTID)
- Står der store ting MELLEM kameraet og motivet? (Broens pyloner dækkede sjetonerne; champagneflasken stod foran buret.) Giv store rekvisitter hver sin zone på bordet.
- Er motivet i den nederste 2/3? Er tekstzonen (y 230–620) fri for store skilte?
- Lavvinkel-shots: bunden af billedet bliver tom (plint-side/filt) → hæv vinklen til 20–30°.
- Ting der skal ligge fladt efter en tilfældig drejning: brug Euler-rækkefølge `"YXZ"` (læg ned først, drej så om lodret akse). Med `XYZ` står sedlerne på højkant.
- Mørke sider på ting kun lyst ovenfra (seddeltårn) → lidt emissive på siderne.
- Regn/spredning af objekter skal lande på det de skal ligge på (spredning ≤ plinthens bredde).
- Additive glow-sprites tæt på kameraet giver grå slør → hold kameraet væk fra partikelskyer.
- Video-slut: ligger sidste ord tæt på 55 s, så lav en kort outro der starter PÅ sidste ord.

## 7. Edit-log (nyeste nederst – skriv efter hver video)
### #1 Jamaika – Sugo (55 s, sang 0:12,5–1:07,5) – stil: miniature-diorama
- **Koncept:** "Blokken er et spillebord" – en miniature-boligblok står som model på et grønt casino-filt; alt de satser bliver fordoblet. Rød tråd: sjetonstakke + terninger. Slut: buret på HABEZ-feltet løftes på "udenfor".
- **Nye tricks:** ægte 3D-diorama med skalaspring (kæmpe sjetoner/terninger/telefon/champagne ved siden af små figurer); tilt-shift-miniature-look i ffmpeg (`maskedmerge` med gradient-maske, skarp zone omkring y≈1180); tekstlag renderet separat med alpha; tromle-tekst.
- **Virkede:** nærbilleder af de små figurer (dap), roulette i gården set ovenfra, pengeregn der bliver liggende, top-down shot der viser hele brættet med feltnavne (START, ×2, SVERIGE, HABEZ …).
- **Fejl fundet i stills (rettet):** tromle-bogstaver med huller; sedler på højkant; STOP-skilt over teksten; flaske foran buret; telefon-shot for kort (kontakt→Sverige 0,65 s).
- **Næste gang prøv:** en lille "hånd" (stor, enkel 3D-hånd) der flytter brikker på brættet; dybdeskarphed der flytter sig med motivet (maske pr. shot); kunstnerens navn som et felt på brættet; mere variation i belysning pr. sektion (vers = koldere blå, omkvæd = varm guld).
