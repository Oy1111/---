---
name: "lyric-advanced-video"
description: "Avanceret TikTok lyric-video (9:16, 1080x1920) i retro graphic-novel-stil som MusikFraFloor-referencen 'Branco – Mellem Finga Muzik Cypher #3.5': kun rød/creme/sort, flade illustrationer med blød skygge og korn, ord-for-ord-tekst med squash-pop og røde nøgleord, ét bogstaveligt billede pr. linje og smarte match-overgange (zoom gennem et hjerte/nøglehul, dør-wipe, Droste-tunnel, forgrunds-wipe med tog, blæk-oversvømmelse, knust glas, iris), tæller-grafik, gennemgående motiv og en outro der looper tilbage til første billede. Brug den når brugeren siger 'lyric-advanced-video', 'som den avancerede video', 'som Branco-videoen' eller sender en lignende reference."
---

# lyric-advanced-video

Svar på dansk. Bygges i kode: én HTML-side med canvas + `engine.js` (i `template/`), renderet med Playwright → ffmpeg. Ord-sync, våben-/stof-/brand-regler og "faste ønsker" arves fra `lyric-video-cinematic` (læs §8 og §9 dér). Denne skill beskriver stilen, fortællegrebet, overgangene og motoren.

---

## A. Analyse af referencen (top til bund)

**Fil:** `export_…mov`, 576x1024 HEVC, 30 fps, 51,2 s, AAC stereo. Kanal: @musikfrafloor (vandmærke "MusikFraFloor" + TikTok-logo – kopieres ALDRIG). Nummer: Branco – Mellem Finga Muzik Cypher #3.5. Indhold 0–48,1 s, derefter TikToks eget slutkort (ikke vores).

**Historien (én sætning):** "Han var 10, da han gik ind ad den forkerte dør" – den hvide undertitel på intro-billedet. Hele videoen er en barndomsfortælling i scener: kunstneren fortæller → drengen ser fætteren i køkkenet → bank på døren → døren er åben → planer → penge → minder → nætterne → F*CK.

**Gennemgående motiv: DØRE.** Hjerte-dør med nøglehul (intro), korridor af røde døre (ERGH), 2.TV-døren der bankes på, døren der står åben / lukkes bag ham, jobcenter-døren (LUKKET), skoledøre, og outroen er tre døre (LIKE / FØLG / ØNSK NÆSTE SANG). Til sidst zoomer den tilbage til hjerte-døren med øjet → videoen looper.

### Tidslinje (sekunder → hvad der sker)
| tid | tekst | billede | overgang ind |
|---|---|---|---|
| 0,0–0,9 | YEAH | Rød hjerte-dør, øje i nøglehullet blinker, hvid undertitel i boks | – |
| 0,9–2,5 | LA' MIG LIGE SNAKKE fra HJERTET / til DEM den HER GANG | Kunstner m. mikrofon foran hvid flisevæg (rundbue), hjerte-badge på brystet | hjerte-døren krymper ned og BLIVER badget på jakken (skala-match) |
| 2,5–3,4 | F*CK / DET DER | samme, så zoom ind i badget | badget vokser til skærmfyldende koncentriske hjerter |
| 3,5–4,7 | ERGH | Uendelig korridor af røde døre (Droste), kameraet flyver ind | døren svinger op som wipe |
| 4,7–7,6 | JEG VIDST' HVA' HÅNDEN KU' / men IKK' HVA' GØBBEN GJORD' | Spotlys-kegle, åben hånd → knytnæve m. røde slag-streger → (våben) | kamera flyver gennem et billede i korridoren |
| 7,6–8,3 | TI ÅR GAMMEL | Drengen kigger frem bag dørkarm med højde-mærker (6/8/10 år) | slide |
| 8,3–10,2 | så MIN FÆTTER HAK' EN PLADE / på KØKKENBORDET | Set over drengens skulder (rød rygsæk) ind i køkken: lampe, fætter skærer | slide til højre (kamera-pan) |
| 10,2–11,3 | HAN SAGDE HVA' LAVER DU? | Fætteren ser op | cut-in / pull-back |
| 11,3–12,7 | LÆR at BANK' på MIN DØR | Hvid dør "2.TV", knyttet hånd banker → røde ringe | dør svinger ind |
| 12,8–17,0 | men den VAR ÅBEN FÆTTER / HVA' SKU' JEG GØRE? / HAN SAGDE F*CK DET KOM IND SÅ / men LUK DØREN | Drengen i døråbningen, trækker på skuldrene, fætterens hånd vinker ind, drengen går mod kameraet | – (samme scene, kamera og figur bevæger sig) |
| 17,0–17,7 | BAG DIG | Døren smækker: sort + radielle røde/hvide streger, støv | dør-smæk |
| 17,7–20,3 | JEG SAGDE HVA' LAVER DU FÆTTER? / HAN SAGDE JEG LÆGGER PLANER | Ovenfra: rundt bord, kort med S-bane/lokalområde, hænder flytter brikker, rød rute | sort dip |
| 20,3–20,6 | – | Rødt S-tog kører gennem billedet | forgrunds-wipe |
| 20,6–22,7 | så HAN FORTALT' MIG HVORDAN og HVORLEDES | To profiler under lampe, tandhjul/lille dør i drengens hoved | – |
| 22,7–24,3 | HVORDAN MAN IKK' BEHØVES et ARBEJD' | Jobcenter-dør, ÅBENT-skilt → LUKKET | pan ned |
| 24,3–25,3 | for at FÅ FAT i en MERCEDES | Bil + logo (vi tegner ALDRIG logoet) | match på cirkel |
| 25,3–26,8 | så JEG LOD SKOLETASKEN STÅ | Skole-døre, rød taske falder, drengen løber ud | slide |
| 26,8–28,0 | GIK i SVING og JAGTED' DRØMME | Sidelæns tracking forbi søjler med alder "11 år / 12 år / 13 år" – han bliver ældre mens han løber | søjle = forgrunds-wipe |
| 28,0–30,5 | 14 ÅR GAMMEL med 42 LAPPER | Kæmpe rødt "14", sedler vælter ind, tæller-skilt "N LAPPER · N.000 kr." tæller op | – |
| 30,5–30,9 | på LOMMEN | Sedler ned i jakkelomme | – |
| 30,9–33,3 | VI LAVEDE LIDT HER og LIDT DER | Cykel langs vinduer, hånd-til-hånd | pan |
| 33,3–36,1 | VAR VANT til HURTIG' PENG' så VI LAVED' LIDT MER' | Bred boligblok; seddelstakke vokser; cykel → knallert → Mercedes | – |
| 36,1–37,8 | MIT BLÆK FØLES LI'SOM BLOD | Linjeret papir, hånden skriver de tidligere linjer i håndskrift; BLOD = rød klat spreder sig | hård cut |
| 37,8–40,7 | LIGE NU / og DÅRLIGE MINDER KØRER RUNDT i MIT HOVED' / LIGE NU | Rød baggrund, kunstner i profil; kasketten åbner og små rum (minder: køkken, dør, våben) kører rundt | blod-flod |
| 40,7–43,4 | og ALLE DE NÆTTER JEG VAR UDE / det FORSTOD DE NU | Gadelygte-kegle, crew-silhuetter på bænk foran blokken | iris (rund) |
| 43,4–44,7 | F*CK! | Kunstner på rød cirkel, glas knuses | knus |
| 44,8–46,7 | MELLEM FINGA MUZIK / BRANCO / Cypher #3.5 | Titel stemples ind (bred slab-serif, versaler), rødt banner med kunstnernavn, radielle streger | sort |
| 46,8–48,0 | LIKE / FØLG / ØNSK NÆSTE SANG | Tre døre åbner én efter én: rød (hjerte), creme (plus), rød (chat-boble) | – |
| 48,0–48,1 | – | Tilbage til hjerte-døren med øjet = LOOP | dør-wipe |

### Stil-bibel
- **Palet (målt):** næsten-sort #181818–#1c1a19 (≈30 % af billedet), signalrød #c82828 (lys #d84838, mørk #781818), creme/ben #e8e4d6 / papir #f2ede0, grå #383838 / #484848 / #8a8680, hud beige #d8c8a8. INGEN andre farver. Rød er altid accenten (døre, tasken, nøgleord, slag-streger, blod).
- **Illustration:** flade former med bløde gradienter, ingen konturstreger; én lyskilde (pendellampe / spotkegle / gadelygte) med cremefarvet lyskegle; blød kastet skygge på gulv/væg; let papirtekstur og filmkorn over alt; vignette. Personer: store runde øjne med glans (drengen), voksne ofte med solbriller/kasket eller som rene silhuetter. Ansigter i halvprofil/forfra, ingen linjer.
- **Komposition:** tekst i øverste tredjedel (y≈200–700), motivet i midten/nederst. Tit set over skulderen på drengen (bagfra i forgrunden) eller ovenfra (bord). Stor variation: total → nær → ovenfra → profil → tal-grafik.
- **Kamera:** altid i bevægelse: langsom push-in, panorering mellem rum, zoom-punch på nøgleord, rystelse på slag.

### Typografi (det vigtigste at ramme)
- **Anton-versaler** (smal, fed) til alt; **Playfair italic med små bogstaver** til småord (fra, til, den, men, så, på, og, et, i, at, med, det).
- 3 størrelser: alm. linje ≈ 85–95 px, stor creme ≈ 150 px, rødt nøgleord ≈ 170–200 px; tal/udråb kæmpe (≈330 px: "14", "42", "ERGH", "F*CK!").
- **Farve efter baggrund:** sort tekst på lyse scener, creme på mørke; nøgleordet altid rødt med mørk kontur + ekstruderet skygge (retro-tryk); creme ord på mørkt har også ekstruderet mørk skygge.
- **Ord-animation:** hvert ord kommer på sin ordtid med et *squash-pop* (starter smalt/klemt, scaleX 0,25→1 med overshoot). Røde nøgleord kommer stort og sløret ind (1,55×, 25 % alpha, blur) og smækker på plads. Gammel tekst bliver grå og klemmes sammen (≈0,14 s) lige før næste blok.
- Let slid/grunge i bogstaverne. Rækkerne bygges op (1–3 rækker), ryddes på frase-skift.
- Specielle: håndskrift (Caveat-agtig) til notesbogen og "10 år"-mærker; titlen i bred slab-serif (Ultra-agtig) + rødt banner.

### Overgangs-grammatikken (referencens "magi")
Næsten ingen rene klip – hvert skift er en *idé*:
1. **Skala-match:** et objekt bliver til et andet (hjerte-dør → badge på brystet; badge → skærmfyldende hjerter).
2. **Zoom gennem en form** (nøglehul, hjerte, dør, billedramme) – den nye scene vokser ud af formen.
3. **Droste-tunnel:** uendeligt gentagne døre/rammer man flyver ind i.
4. **Dør-wipe:** en dør svinger ind foran og åbner til næste scene.
5. **Forgrunds-wipe:** et tog/en søjle passerer tæt på kameraet, scenen skifter bag det.
6. **Kamera-pan/slide** mellem to rum (gangen → køkkenet).
7. **Oversvømmelse** (blæk → blod fylder skærmen), **iris** (rund lukning), **knust glas**, **burst** (radielle streger på et smæk).
8. **Loop:** sidste billede = første billede.

### Grafiske greb
- Tæller-skilt der tæller op i takt (1 LAP 1.000 kr. → 42 LAPPER 42.000 kr.) med sedler der vælter ind.
- Alder som højde-mærker på dørkarm / skilte på søjler (10 år, 11 år, 12 år …) – tiden går uden ord.
- Recap: notesbogen viser de tidligere linjer i håndskrift (sangteksten er hans "blæk").
- Minder der kører rundt i hovedet (små rum/kort i kredsløb).
- Røde slag-streger (impact) rundt om knytnæver/banke/smæk, røde ringe på banken.

---

## B. Sådan laver du en ny video i stilen

1. **Lyd + tekst → ordtider** (se `lyric-video-cinematic` §8: whisper-turbo fin-scanning + verifikation). Har brugeren en referencevideo med samme lyd og brændt tekst, kan ordtiderne aflæses fra den: træk tekstzonen ud i 10 fps (`fps=10,crop=576:420:0:40,scale=192:140`) som tidsstemplede ark og læs hvornår hvert ord dukker op – præcist til ±0,05 s.
2. **Koncept + motiv:** find ét gennemgående objekt i teksten (her døre) og lad intro og outro være samme billede (loop).
3. **Shotliste:** én scene pr. frase (1–3 s), og pr. scene: nøgleord → bogstaveligt billede → ORD → hændelse → overgangstype (vælg fra listen ovenfor, aldrig to ens i træk).
4. **Byg** `index.html` (kopiér `template/`): `CHUNKS` (tekst), `SCENES` (draw + tr), `FLASH`, `TOTAL`, kald `E.start()`.
5. **Stills:** `node render.mjs stills index.html st --scale 1 <tider…>` → `python3 sheet.py st sheet.jpg 9` → tjek ark + nærbilleder. (Brug scale 1 til stills; scale 0,5 kan give dobbeltbilleder ved meget høj kamera-zoom.)
6. **Render:** `node render.mjs video index.html out.mp4 --fps 30 --scale 1 --workers 4 --audio audio.mp3` (≈1450 frames ≈ 6–10 min på 4 kerner).

### Motoren (`template/engine.js`)
- **Tekst:** `CHUNKS = [{ w: [['YEAH',.6], ['~fra',1.3], '/', ['*HJERTET',1.4]], end?, align?, y?, tc? }]`. Præfikser: `~` italic småord, `^` stor creme, `*` rødt nøgleord, `!` kæmpe, `!*` kæmpe rødt, `'/'` ny række. `end` = hvornår blokken ryddes (standard: næste bloks første ord). Farven vælges automatisk ud fra scenens `tc` ('dark' = sort tekst på lys baggrund).
- **Scener:** `SCENES = [{ t, tc, draw(g, t, lt), tr }]`. En scene varer til næste scenes `t`. `tr` = overgang ind: `TR.zoom(d, x, y, {k, s0, clip})`, `TR.zoomOut(d, x, y, k)`, `TR.slide(d, dir, vertical)`, `TR.door(d, farve)`, `TR.wipeObj(d, drawObj)`, `TR.iris(d, x, y)`, `TR.flood(d, x, y, farve)`, `TR.dip(d)`, `TR.shatter(d, x, y)`, `TR.cut()`. Under overgangen tegnes begge scener (den gamle får fortsat sin tid).
- **Kamera:** `cam(g, cx, cy, z, sx, sy, rot)`, `camKF(KF, t)`, `shake(t, amt)`, `kick(t)`-pulser fra en beat-liste.
- **Kit:** `door` (åbning i perspektiv, interiør via `inside`, skilt, dørspion, brevsprække), `lamp`, `spot`, `hand` (open/fist/point/wave), `kidHead`, `kidFront` (arme: down/shrug/wave/reach, gang), `kidBack` (evt. rygsæk), `manFront` (kasket, briller, kæde, mikrofon, hjerte-badge der gløder, mund, tanktop), `profile` (kasket/hue/briller, mund), `note` (generisk seddel), `stack`, `block` (boligblok), `bike`, `scooter`, `car`, `burst`, `impact`, `cracks`, `tiles`, `stripes`, `heartPath`, `blob`, `castShadow`, `texture`.
- **Post:** `FLASH = [[t, farve, styrke, henfald]]`, vignette + korn automatisk.
- Ekstra figurer der kan genbruges ligger i `branco-mellem-finga/index.html`: `runner` (løbende dreng fra siden), `rider` (på cykel), `carFront`, `train` (forgrunds-wipe), `sil` (crew-silhuetter), `eyeBig` (øje i dørspion).

## C. Regler
- Ingen våben på skærmen: "gøbben"/"pistol" → knytnæve, rødt glimt, kæmpe skygge, revne i væggen. Stoffer kun antydet (brun "plade" på et skærebræt) – aldrig kunstneren selv.
- Ingen rigtige logoer (Mercedes-stjernen, sedlernes rigtige motiver, S-togs logo, Jobcenter-skilt): navnet må stå som tekst; tegn generiske ting (bil uden logo, "NÆRTOG", "SØGES MEDARBEJDER").
- Aldrig referencens vandmærke/TikTok-logo/slutkort.
- Reference = grammatik, ikke skabelon: lav egne kompositioner, egen karakter og egne ideer til hver linje (se tabellen i D for hvordan vi gjorde).

## D. Lavet med denne skill
**Branco – Mellem Finga Muzik Cypher #3.5** (projekt `branco-mellem-finga/`, 48,2 s, lyd fra brugerens video 0–48,2 s). Koncept "DØRENE": start helt inde i en dørspion på 2.TV, hvor et øje blinker → træk ud til kunstneren i opgangen (stort rødt "2 SAL" på væggen) → hjerte-badget gløder på HJERTET → zoom ind i hjertet → uendelig vindeltrappe set ovenfra (ERGH) → spotlys-hånd (åben → knytnæve, rødt glimt + revne på GØBBEN/GJORD') → drengen bag dørkarmen med "10 år"-mærke → køkkenet over hans skulder → skærebræt tæt på (stykker skæres på beat) → fætteren peger → 2.TV-døren med røde bankeringe → døren åbner, drengen trækker på skuldrene, fætterens hånd vinker ind, han går mod kameraet, døren smækker → burst på BAG DIG → bordkort ovenfra (STATIONEN/BLOKKEN/CENTRET), rød rute på LÆGGER PLANER → "NÆRTOG" kører igennem → to profiler, ikoner (bil, seddel, nøgle) flyver fra mund til øre, en lille rød dør åbner i drengens tinding på HVORLEDES → opslagstavle, "SØGES MEDARBEJDER" rives af på ARBEJD' → bil-forlygter tænder i garagen, lys-sweep på MERCEDES → skoletasken falder og bliver stående, han løber → løber forbi lygtepæle "11/12/13 år" og vokser, drømmen = rød bil-kontur → "14" + sedler regner + tæller 1→42 → lommen → cykel-levering ved vinduer (HER/DER) → seddelstak vokser op ad blokken, cykel → knallert → bil, sedler flyver over taget på MER' → notesbog med de tidligere linjer, blækket bliver rødt på BLOD → blod-flod → profil på rød sol med minde-kort i kredsløb → iris → gadelygte, crew, mor i vinduet vender sig og lyset slukker på NU → knust glas → F*CK! → titel-stempel → tre døre LIKE/FØLG/ØNSK NÆSTE SANG → rød dør-wipe tilbage til dørspionen (loop).

## E. Lærdomme (opdateres efter hver video)
- Squash-pop + ekstruderet skygge + slid i bogstaverne er det, der får teksten til at ligne referencen. Uden skyggen ser Anton fladt ud.
- Sort tekst på de lyse scener (opgang, dør, notesbog) og creme på de mørke – vælg via `tc` pr. scene; en blok bruger farven fra scenen ved sit første ord.
- Hætte + kasket på samme figur ligner en kutte/nonne – vælg én af dem. Store kroppe skal have skuldre og ærmer, ellers ligner de en trekant.
- En arm der holder noget ovenfra: `hand(..., ang≈π)` så ærmet går opad; ang≈0 giver en "pind" der stikker op fra bordet.
- Personer der skal være i nærbillede uden ansigt (skærebrættet): tegn kun torso, ikke en hel figur med hovedet beskåret.
- Kamera-zoom ×26 på en lille detalje (dørspion) virker fint i vektor; byg detaljen større end resten (r≈17 px) så linjebredder ikke bliver tykke streger.
