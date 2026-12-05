---
name: "lyric-advanced-video"
description: "Avanceret TikTok lyric-video (9:16, 1080x1920) i retro graphic-novel-stil som MusikFraFloor-referencen 'Branco – Mellem Finga Muzik Cypher #3.5': kun rød/creme/sort, flade illustrationer med blød skygge og korn, ord-for-ord-tekst med squash-pop og røde nøgleord, ét bogstaveligt billede pr. linje og smarte match-overgange (zoom gennem et hjerte/nøglehul, dør-wipe, Droste-tunnel, forgrunds-wipe med tog, blæk-oversvømmelse, knust glas, iris), tæller-grafik, gennemgående motiv og en outro der looper tilbage til første billede. Brug den når brugeren siger 'lyric-advanced-video', 'som den avancerede video', 'som Branco-videoen' eller sender en lignende reference."
---

# lyric-advanced-video

Svar på dansk. Bygges i kode: én HTML-side med canvas + `engine.js` (i `template/`), renderet med Playwright → ffmpeg. Ord-sync og "faste ønsker" arves fra `lyric-video-cinematic` (§8–9), men våben/logo-reglerne her (afsnit C) går forud: brugeren vil have alt vist som i referencen. Denne skill beskriver stilen, fortællegrebet, overgangene og motoren.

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
| 4,7–7,6 | JEG VIDST' HVA' HÅNDEN KU' / men IKK' HVA' GØBBEN GJORD' | Spotlys-kegle, åben hånd → knytnæve m. røde slag-streger → pistolen på gulvet i lyset | kamera flyver gennem et billede i korridoren |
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
| 24,3–25,3 | for at FÅ FAT i en MERCEDES | Mercedes-stjerne + bil (vises, stiliseret) | match på cirkel |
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
4. **Byg** `index.html` (kopiér `template/`: engine.js + kit-papercut.js + kit-3d.js + scenes3d-textures.js, indlæs i den rækkefølge): `CHUNKS` (tekst), `SCENES` (draw + tr), `FLASH`, `TOTAL`, kald `E.start()`.
5. **Stills:** `node render.mjs stills index.html st --scale 1 <tider…>` → `python3 sheet.py st sheet.jpg 9` → tjek ark + nærbilleder. (Brug scale 1 til stills; scale 0,5 kan give dobbeltbilleder ved meget høj kamera-zoom.)
6. **Render:** `node render.mjs video index.html out.mp4 --fps 30 --scale 1 --workers 4 --audio audio.mp3` (≈1450 frames ≈ 5 min på 4 kerner med papirklip).

### Papirklip + stop-motion (v2 – SKAL bruges)
Brugeren vil have papirklip-fornemmelse og stop-motion, og alt fra referencen vist (også pistolen). Det er standard i denne stil:
- **Stop-motion:** `STOP = { fps: 15, boil: 1.5, edge: '#f0eadb', on: true }` i engine.js. Scenetiden kvantiseres til 15 fps ("on twos"), så alt bevæger sig i små ryk; teksten kører stadig 30 fps men hvert ord ryster lidt pr. stop-frame. Slå fra med `STOP.on=false` til test.
- **`cut(g, id, draw, o)`**: tegner ét papirstykke på et offscreen-lag → fiber-tekstur (source-atop) → lys papirkant (`o.ew`, standard 2,4 px, `o.edge`) → drop-skygge (`o.sh=[blur,dx,dy,alpha]` eller `false`) → "boil" (kanten/positionen hopper lidt pr. stop-frame, seedet af `id`). Giv hvert stykke sit eget faste `id`, så det ryster ens frame til frame. `o.box` kun hvis den er rigelig – en for lille boks klipper figuren; udelad den hellere. `o.ew:0` for baggrunde og lyskegler.
- Genvej i projektet: `piece(g, id, x, y, skala, fn, {r, fx, ew, sh})` = flyt/rotér/skalér + `cut`.
- **Lag-tankegang:** baggrund (fladt/striber) → store udklip uden kant (væg, lyskegle) → møbler/props med kant → figurer med kant 3 → forgrund (dørkarm, søjle) → tekst. Lyskegler er bare lyse udklip (ikke gradienter).
- Post: fiber-overlay (0,8) + korn + vignette – ser ud som fotograferet karton.

### 2.5D/3D-laget (v3 – SKAL bruges; `template/kit-3d.js`)
Referencen er ikke flad: klodser, seddelbundter, skilte og døre har tykkelse og sider, borde/sedler/kort ligger i perspektiv, rummene har gulv, vægge og loft, forgrunden er uskarp (dybdeskarphed), og kameraet kører ind/til siden med parallakse. Brug derfor:
- **Kamera:** `cam3({x,y,z,yaw,pitch,f})` i starten af hver scene (nulstilles automatisk pr. scene). Standard: z=-1400, f=1400 → planet z=0 = skærmen 1:1, så gamle 2D-koordinater passer. y er NEDAD; `pitch>0` = kig ned (bord/gulv ovenfra), `yaw` = drej. Kør kameraet med `lt` (fx `z: -1400 + lt*120`) – det giver dybde-bevægelse.
- **`fig(g, id, z, x, y, skala, fn, o)`** (i projektets index.html): papirfigur som billboard i 3D-punktet (x,y,z) – skaleres af perspektivet og sløres automatisk efter afstand til `DOF.focus`. Forgrundsfigurer (z<0) bliver store og uskarpe som i referencen.
- **`layer(g, z, fn)`**: helt papirplan i dybden z (baggrundsvæg, crew, mørke forgrundsformer) – parallakse + DOF.
- **`box3(g, x,y,z, w,h,d, {col, top, side, tex:{front,top,…}})`**: kasse med synlige sider (backface via projiceret omløbsretning). Bruges til plade-stænger (`slab3`), seddelstakke (`stack3`), skilte (JOBCENTER, SKOLE, BRANCO), dørkarme, korridorkarme, skabe, tælleren "42 LAPPER".
- **`plane3(g, billede, c00,c10,c11,c01, n)`**: hvilken som helst 2D-tegning i perspektiv (affine trekanter, n×n). Til gulv/bord: brug `onFloor(...)` – første hjørne er det FJERNESTE venstre, ellers bliver teksten spejlvendt.
- **`room3(...)`**: gulv/vægge/loft med teksturer (fliser, tapet, linoleum, beton). **`door3(...)`**: dørblad med tykkelse der svinger om hængslet (åbne/lukke i 3D, vinduer der åbnes). **`floorShadow`**, **`pool3`** (lys-pøl på gulvet, lyskegle fra lampen til pølens kanter), **`extrude`** (3D-titelbogstaver), **`art(key,w,h,fn)`** (cache tegninger som teksturer), `dyn()` (tekstur der tegnes om hver frame: kort med rød rute, notesbog-side, tæller).
- **Volumen på alle udklip:** `cut()` har nu blød indre skygge + lys kant (`o.vol`, standard `STOP.vol=.32`), `o.blur` (DOF) og `o.fog`. Baggrunde med `ew:0` får ingen volumen.
- Teksturer ligger i `template/scenes3d-textures.js` (`TX.wood/woodDark/tiles/wallpaper/floorLino/concrete/brick/note/bundleSide/map/door2tv/facadeBlock`, `slab3`, `stack3`).
- Mal-rækkefølge = fjernest først (rum → bagvæg → figurer bagerst → bord → forgrund). Inden for en kasse-række: sortér efter afstand til kameraet.

### Figur-kit (`template/kit-papercut.js`, kræver engine.js)
Farver `C2` (skin, skinS, skinD, dark, hair, grey, white, stripe, red, redD …). Hjælpere: `poly`, `capsule`, `shade`, `hstripes`, `plaid`.
- `hand2(g, pose, o)` – poser open/fist/flat/give/point/grab; håndled i (0,0), fingre mod −y; `o.sleeve` 'stripe' (+rød manchet) / 'skin' / farve / false, `o.arm`, `o.armW`, `o.skin/skinS/skinD/nail`, `o.cuff:false`.
- Drengen: `kid2(g,{arms:'down'|'shrug'|'out', walk, mouth, look, blink})` (fødder i 0, ≈1000 høj), `kidFace`, `kidHair`, `kidBack2(g,{bag})`, `kidProfile2(g,{blink,cap,capCol,top,strap,body})` (kigger mod højre), `runner2(g, fase, {cap,top})`.
- Kunstneren: `artist2(g,{mouth,heart,noMic})` (ternet overshirt, sort tee m. græsk bort + LLLL, hjerte-badge m. nøglehul, wraparound-briller, baglæns kasket, mikrofon), `artistProfile2(g,{capOpen})` (kasketten kan åbne som et låg).
- Fætteren: `cousin2(g,{look,mouth})` (tanktop, perlekæde, lav sort kasket), `cousinProfile2`, `cousinBack2`.
- Props: `pistol` (9×19, slanted greb), `knife`, `slab(w,h,cuts,depth)` (plade der skæres i stænger), `benzStar`, `sedan34({on})`, `note1000` (1000-kr-seddel, stiliseret), `bundle(w,n)` (10.000-bundter), `strain` (rødt S-tog til wipe), `moped`, `bike2`, `lamp2(len,w1,on)`, `block2(x,y,w,h,rows,cols,lit)`, `ticks(...)` (slag-streger), `gear(r,teeth,col,rot)`.

### Motoren (`template/engine.js`)
- **Tekst:** `CHUNKS = [{ w: [['YEAH',.6], ['~fra',1.3], '/', ['*HJERTET',1.4]], end?, align?, y?, tc? }]`. Præfikser: `~` italic småord, `^` stor creme, `*` rødt nøgleord, `!` kæmpe, `!*` kæmpe rødt, `'/'` ny række. `end` = hvornår blokken ryddes (standard: næste bloks første ord). Farven vælges automatisk ud fra scenens `tc` ('dark' = sort tekst på lys baggrund).
- **Scener:** `SCENES = [{ t, tc, draw(g, t, lt), tr }]`. En scene varer til næste scenes `t`. `tr` = overgang ind: `TR.zoom(d, x, y, {k, s0, clip})`, `TR.zoomOut(d, x, y, k)`, `TR.slide(d, dir, vertical)`, `TR.door(d, farve)`, `TR.wipeObj(d, drawObj)`, `TR.iris(d, x, y)`, `TR.flood(d, x, y, farve)`, `TR.dip(d)`, `TR.shatter(d, x, y)`, `TR.cut()`. Under overgangen tegnes begge scener (den gamle får fortsat sin tid).
- **Kamera:** `cam(g, cx, cy, z, sx, sy, rot)`, `camKF(KF, t)`, `shake(t, amt)`, `kick(t)`-pulser fra en beat-liste.
- **Kit:** `door` (åbning i perspektiv, interiør via `inside`, skilt, dørspion, brevsprække), `lamp`, `spot`, `hand` (open/fist/point/wave), `kidHead`, `kidFront` (arme: down/shrug/wave/reach, gang), `kidBack` (evt. rygsæk), `manFront` (kasket, briller, kæde, mikrofon, hjerte-badge der gløder, mund, tanktop), `profile` (kasket/hue/briller, mund), `note` (generisk seddel), `stack`, `block` (boligblok), `bike`, `scooter`, `car`, `burst`, `impact`, `cracks`, `tiles`, `stripes`, `heartPath`, `blob`, `castShadow`, `texture`.
- **Post:** `FLASH = [[t, farve, styrke, henfald]]`, vignette + korn automatisk.
- Ekstra figurer der kan genbruges ligger i `branco-mellem-finga/index.html`: `runner` (løbende dreng fra siden), `rider` (på cykel), `carFront`, `train` (forgrunds-wipe), `sil` (crew-silhuetter), `eyeBig` (øje i dørspion).

## C. Regler
- **Brugerens ønske (v2): vis ALT som i referencen** – pistolen på GØBBEN, kniven og pladen på køkkenbordet, Mercedes-stjernen, 1000-kr-sedlerne, S-toget, Jobcenter-skiltet. Det er en fortællende musikvideo om en fortid; tegn det stiliseret i papirklip, aldrig glorificerende nærbilleder af brug.
- Kunstneren selv vises aldrig med våben eller stoffer; det er drengen/fætteren i historien.
- Aldrig referencens vandmærke/TikTok-logo/slutkort.
- Når brugeren beder om "præcis som videoen": genskab shot for shot (se shotlisten i D) med samme overgange og timing.

## D. Lavet med denne skill
**Branco – Mellem Finga Muzik Cypher #3.5** (projekt `branco-mellem-finga/`, 48,2 s). v2 = shot for shot som referencen i papirklip/stop-motion (v1 var en løsere fortolkning). Shotliste (sek → scene → overgang ind):
0 rød hjerte-dør med øje i nøglehullet + undertekst-boks "Han var 10, da han gik ind ad den forkerte dør" (`window.OVER`) · 0,95 kunstneren foran hvid flise-bue, hjerte-døren krymper til badget · 2,95 zoom ind i badget → koncentriske hjerter · 3,45 dør-wipe → ERGH-korridor af døre (Droste, største ramme tegnes FØRST) · 4,65 zoom gennem billedramme → spotlys: åben hånd → knytnæve (KU') → pistolen glider ind (GØBBEN) · 7,55 slide → drengen bag dørkarm med højdemærker 6–9 år + rødt "10 år" · 8,25 køkkenet gennem døren (fætter, kniv, plade, vægt 0,0→100,0, lampe, dreng m. rygsæk bagfra) · 9,45 zoom → skærebrættet tæt på, skæres på beat · 10,25 zoom ud → fætteren ser op (HVA' LAVER DU?) · 11,25 dør → hvid "2. TV"-dør, stribet knytnæve banker, røde ringe · 12,7 slide → gangen: dør åben, drengen i døråbningen, fætter bagfra, skuldertræk (GØRE?), hånd vinker ind, han går mod kameraet · 16,75 døren lukker · 17,45 smæk-burst (BAG DIG) · 17,75 dip → bord ovenfra med kort (S-banen, Albertslund, Blokland, Syd, Kanalen), stænger flyttes, rød rute (LÆGGER PLANER) · 20,3 S-tog-wipe → to profiler under lampe, tandhjul fra mund til øre, lille rød dør i hovedet (HVORLEDES) · 22,65 lodret slide → JOBCENTER Albertslund, åbningstider, ÅBENT → LUKKET (ARBEJD') · 24,25 dip → Mercedes-stjerne + bil, lygter tænder, lys-sweep · 25,25 SKOLE-facade, skoletasken falder (LOD), han løber · 26,75 sidetracking forbi søjler 11/12/13/14 år, stjerne-ballon, han får kasket · 27,98 cut → "14", sedler regner, tæller 1→42 LAPPER / 42.000 kr. · 30,4 lommen (rødt for, stikninger) · 30,9 cykel ved vinduer, hænder rækker ud (HER/DER) · 33,25 søjle-wipe → blokken, bundter vokser, cykel→knallert→bil · 36,08 notesbog, håndskrift, blæk → rød blod-klat · 37,72 blod-flod → rød sol, profil, kasketten åbner og minder kører rundt (taske, knytnæve, kniv, pistol, dør) · 40,65 iris → gadelygte + crew-silhuetter, glød + røg · 42,55 kunstner + maskeret ven træder frem · 43,45 shatter → F*CK! med flænset papir · 44,75 titel-stempler MELLEM/FINGA/MUZIK + BRANCO-banner + "Cypher #3.5" · 46,75 tre skydedøre LIKE/FØLG/ØNSK NÆSTE SANG · 47,95 zoom ud → hjerte-døren igen (loop).

## E. Lærdomme (opdateres efter hver video)
- Squash-pop + ekstruderet skygge + slid i bogstaverne er det, der får teksten til at ligne referencen. Uden skyggen ser Anton fladt ud.
- Sort tekst på de lyse scener (opgang, dør, notesbog) og creme på de mørke – vælg via `tc` pr. scene; en blok bruger farven fra scenen ved sit første ord.
- Hætte + kasket på samme figur ligner en kutte/nonne – vælg én af dem. Store kroppe skal have skuldre og ærmer, ellers ligner de en trekant.
- En arm der holder noget ovenfra: `hand(..., ang≈π)` så ærmet går opad; ang≈0 giver en "pind" der stikker op fra bordet.
- Personer der skal være i nærbillede uden ansigt (skærebrættet): tegn kun torso, ikke en hel figur med hovedet beskåret.
- Kamera-zoom ×26 på en lille detalje (dørspion) virker fint i vektor; byg detaljen større end resten (r≈17 px) så linjebredder ikke bliver tykke streger.
- **v2 (papirklip):** Brugeren syntes v1 var for lidt detaljeret og manglede ting (pistolen). Ved "lav den som videoen" → genskab hvert shot, hver prop og hver overgang; tegn figurer med ærmer, mønstre (striber, tern, camo), manchetter, knapper, smykker – detaljerne er det, der sælger papirklip-looket.
- Nestede rammer (korridor/Droste): tegn den STØRSTE først og de mindre ovenpå – ellers dækker de store rum de små, og scenen bliver sort.
- `cut()`-boks for lille = halve figurer. Udelad `box`.
- Fiber + korn gør filen stor: komprimér med `-crf 22 -maxrate 6M -bufsize 10M -preset slow` (≈38 MB for 48 s 1080x1920). Fuld render ≈ 5 min på 4 workers.
- Tjek kontaktark ved scale 1 for hver scene før render; let at overse en tom scene (ERGH var sort i første forsøg).
- **v3 (2.5D/3D):** Brugeren sagde at v2 stadig var for flad – "de bruger også 2.5D og 3D". Hver scene skal have mindst ét af: kamera der kører i dybden, ting med tykkelse (box3), noget der ligger i perspektiv (plane3/onFloor), et rum med gulv og vægge (room3), eller en uskarp forgrund (fig med z<0).
- `layer()` alene ignorerer pitch/yaw – placér figurer med billboard-`fig()` (projiceret ankerpunkt), ellers forsvinder de når kameraet hælder.
- Forgrundsfigurer tæt på kameraet: regn y ud fra projektionen (k = f/(z−kamera.z)) – en figur i z=−500 forstørres ~1,7× omkring billedmidten og ryger let ud af billedet.
- Render-tid stiger med volumen-skygger og blur (~2–3× v2). Tjek stills for alle scener først.
