---
name: lyrik-videos-dk
description: "ALWAYS use this skill for ANY lyric video, lyric edit, TikTok/Reels edit, fan-edit or music-video-style edit of a song (above all Danish rap), even when the skill is not named and even if the user only sends a song, lyrics, a cover, a rapper's name, a music-video link or a reference video. Master skill for the user's look (37 reference videos, 9:16 1080x1920): picks the style per section (piktogram, papirklip, dugget glas, grime-zine, musikvideo bag muren, noir, Y2K and more), plans one literal scene per line and builds it in canvas code with the reference finish (grain, stop-motion, beat bounce, drop-shake, cut-paper shadows, split text). Sometimes uses real photos from the internet, also of the rapper (user's own, CC, official press/Wikipedia/YouTube thumbnail), cuts them out, animates a realistic knitted balaclava pulled down over the face, puts music-video clips behind a realistic brick wall, builds 3D Copenhagen, YouTube-2012, projector, brands, banknotes. Renders with Playwright or in Remotion Studio."
---

# Lyrik videos DK: master-skillet

Svar altid på dansk. **Brug dette skill automatisk** ved enhver lyric-video, lyric-edit, TikTok-edit eller fan-edit af en sang, også når brugeren ikke skriver navnet (brugerens ønske 2026-12-16). Det her skill styrer de andre. Det vælger stil, planlægger scener, henter billeder og bygger videoen med de nye scene-opskrifter. Målet er referencekvalitet: det skal ligne et fotograferet papirklip eller en gammel filmstrimmel, ikke "AI-slop".

## 0. Hvad du skal læse

| Behov | Læs |
|---|---|
| Bevægelse, finish og overgange (ALTID) | skill **stil-overgange** (SKILL.md + `references/finish-referencekvalitet.md`) |
| Den nye værktøjskasse: morph, delt tekst, gammel film, skygger, røg, 3D-hjerte, døre, YouTube, projektor, brands, sedler | `references/scene-opskrifter.md` |
| Alle 21 stil-familier (37 referencer): look, tekst, bevægelse, outro, kode | `references/stil-katalog.md` |
| Billeder fra nettet, rappere, brands, penge, kreditering | `references/billeder-og-brands.md` |
| **Rapperens foto fra nettet, elefanthue over ansigtet (N31), musikvideo-klip bag muren (N32), Remotion Studio** | `references/rapper-og-musikvideo.md` |
| Hvilken referencevideo viser hvad | `references/reference-katalog.md` |
| Kørende kode | `template/piktogram-noir.html` (N21-grammatik), `template/lyrik-showcase.html` (V3/V4/V5/N10-scener), `template/stil-nye.html` (N30 dugget glas, N31 grime-zine, N32 bag muren), `template/rapper-foto.html` + `rapper-foto-scene.js` (rigtigt foto + elefanthue + filmisk mur). Alle bruger `template/fin.js`, fotoscenerne også `template/foto.js` |
| Remotion Studio | `template/remotion/` (`npm install && npm run dev`). `src/CanvasScene.tsx` viser enhver canvas-scene i Remotion |
| **Cover → 3D-gård, døgn-paletter, time-lapse, skygger på muren, dansk politi, whip-klip** (Drama-eksemplet) | `references/scene-opskrifter.md` §N + `traening/drama/` |
| **Levende oliemaleri (coveret males frem med penselstrøg) + rapperens rigtige foto, hvor MUNDEN BEVÆGER SIG med vokalen** (Baiana-eksemplet) | `references/scene-opskrifter.md` §O + `template/mundsync.js` + `template/mund_js.py` + `traening/baiana/` |
| **Sort-hvidt foto-cover → mørkekammer-intro → hvidt kridt på coverets grå væg, én bogstavelig kridt-scene pr. linje, kridt-jordklode med rigtige steder, udsnit der springer grimme linjer over** (Begyndelsen-eksemplet) | `references/scene-opskrifter.md` §P + `traening/begyndelsen/` |
| **Intet cover og ingen fotos, glad sommer-sang: lys filt-collage (N06) med papirdukke-venner, filt-sol, sticker-tekst, Nyhavn i 3D-filt, producer-tag fjernet med instrumental-stem** (Sommer-eksemplet) | `references/scene-opskrifter.md` §Q + `traening/sommer/` |
| **Hård gade-/trap-tekst uden cover: glat 404-nat-gradient (N11/N14) over København, slang vist bogstaveligt (varer = kasser, trapper = trapper, keys = klaver, bando = tilnagglet hus), sort sedan + rød løber + segl, whisper der misser et vers → forced alignment direkte fra brugerens tekst, loop-søm i sangens eget break** (Præsident-eksemplet) | `references/scene-opskrifter.md` §R + `traening/praesident/` |
| **Pop/arbejder-sang med et cover-foto: piktogram på creme papir (V1/N24) med coverets accentfarve (koboltblå arbejdstøj), én bogstavelig scene pr. linje (stempelur, skab, fabriksport, rutekort, mobil, flyvning, 3D-by, butik, tung kasse, hjem), delt tekst via lumMask, medarbejderkort med coverets foto som titel-kort, udsnit der springer gentagne linjer over på samme takt-fase (chroma-tjek)** (Hjem-eksemplet) | `references/scene-opskrifter.md` §S + `traening/hjem/` |
| **Sort-hvidt musikvideo-thumbnail med et ansigt i iturevne strimler: revet foto-collage på sort (rigtige fotostrimler af øjet og munden + grå halftone-papirklip, løsesums-labels, stempler, én rød accent), øjet der åbnes / gaber, overgange som revne strimler fra skiftevis venstre/højre, udsnit midt i omkvædet med loop-søm på samme akkord** (winwin-eksemplet) | `references/scene-opskrifter.md` §T + `traening/winwin/` |
| **"Ny stil" / "helt ny idé" til en natte- eller bysang: NEONGADEN, én lang, våd natgade, hvor kameraet whip-panner fra facade til facade, og hver linje tænder et neonskilt, der viser ordet bogstaveligt (glas → flimmer → glød + bloom), neon-tekst der tænder ord for ord, spejling i den våde asfalt, regn, biograf-markise som titel, cirkulær gade som loop** (winwin-neon-eksemplet) | `references/scene-opskrifter.md` §U + `traening/winwin-neon/` |
| **"Ny stil" med "ideer ligesom" en creator, der gør ordene bogstavelige (MusikFraFloor-grammatik): SKÆRMTID, hele sangen på rapperens telefon gennem ét døgn, hver linje en app-skærm med dobbelt betydning (Indstilling: win-win, gentag-knappen = recidiv, autokorrektur ark → art, 22:00 → 2200 København N), klistermærker med hvid kant springer ud af skærmen og hober sig op, Anton-tekst med røde nøgleord, outro som store notifikationer, dvale → 07:00 som loop** (winwin-skaermtid-eksemplet) | `references/scene-opskrifter.md` §V + `traening/winwin-skaermtid/` |
| **Hård gade-/drill-tekst uden cover (rivaler, retten, politi, "last man standing"): SKAKBRÆTTET, ét natligt skakparti på sort marmor under én spotlight, rapperen er den sorte konge og hver linje er et træk med dobbelt betydning (frozen = is, strapped = læderrem, luk kæften = boble lynes til, snak på mit navn = SKAK, udeby's = ud over kanten), eget 3D-kamera pr. linje, svævende skilte holdes under teksten, våben og terror-billeder aldrig tegnet** (Bin Laden-eksemplet) | `references/scene-opskrifter.md` §W + `traening/s1-binladen/` |
| **Samme sang i en anden stil, eller gade-/drill-tekst om biler, fart, opkald, politi og byen: FORRUDEN, førersædet om natten gennem en rude der dugger, fryser og fejes af viskerne, fingerskrift i duggen, motorvej med lygter i perspektiv, og hver linje er noget i eller uden for bilen (strapped = selen klikker, vælter dem begge = viskeren fejer to p-bøder af, retten = blåt vejskilt, V12 = omdrejninger i rødt, udeby's = byskilt med rød streg, beviser = kørekort stemplet INTET); looper ved at ruden dugger til og titlen skrives igen** (Bin Laden-eksemplet, anden stil) | `references/scene-opskrifter.md` §X + `traening/s1-binladen-forruden/` |
| **Glad sommer-/venskabs-sang (strand, sol, bål, Sankt Hans, "vi", "i morgen"): ENGANGSKAMERAET, én dag som fremkaldte fotos med blitz, orange datostempel og tusch på kanten, der lander i en bunke på et stribet strandhåndklæde, lyset går fra eftermiddag over bålnat til solopgang, kameraet selv er titlen i frame 0, ét rigtigt foto fra musikvideoen blandt de tegnede, looper ved at vinden blæser fotoene væk** (Nik & Jay-eksemplet) | `references/scene-opskrifter.md` §Y + `traening/nikjay/` |
| **Glad sommer-sang i en NY stil uden fotos (pool, sol, fest, "vi", kærlighed): POOLEN, en pool set lige oppefra gennem et sommerdøgn, nøgleordene er oppustelige badebogstaver der plasker ned i vandet, hver linje bliver til badedyr (flamingo, bil, baderinge, and der bliver KÆMPE), kaustik på mosaikbunden, solnedgang som orange glitter, turkise poollys og bål om natten, outro på tre luftmadrasser, looper ved at titelbogstaverne flyder tilbage** (Nik & Jay 2-eksemplet) | `references/scene-opskrifter.md` §Z + `traening/nikjay-poolen/` |

## 1. Arbejdsgang (følg den hver gang)

1. **Sang og tekst.** Tag brugerens lyd og tekst. Find BPM og beat-grid, og lav ordtider.
   - Brug **motion-reel** til transskription og word alignment, hvis teksten ikke er timet. Dens `lyrics.py` er engelsk: til dansk bruges `template/da_lyrics.py` (demucs + faster-whisper, `language="da"`) og derefter `align.py`.
   - Uden lyd: lav et beat med `template/beat6.py` som skabelon (kun numpy, 90 BPM). Slå dens SFX-del fra: brugeren vil ALDRIG have SFX.
2. **Vælg stil.** Brug tabellen i §2: ud fra coveret, stemningen eller brugerens ønske. Én stil pr. video, eller én pr. del i en lang sang. Er der et cover, så byg verdenen i coverets farver og motiver (V5 og N07 starter med coveret).
3. **Scene-plan: én bogstavelig scene pr. linje.**
   - Overgangene skal være *morph eller match-cut*, ikke bare klip. Det, der slutter en scene, bliver til det, der starter den næste.
   - Skriv planen som en tabel: tid, tekst, motiv, overgang ind, hvad lander på beatet.
   - Ord-til-objekt-regler: §3.
4. **Byg i canvas.** Kopiér den skabelon, der ligner mest, og hold kontrakten: `#c`, `renderAt(t)`, `TOTAL`, `window.ready`, `?scale=`. Hver scene er en funktion `sX(t)` på egen lag-canvas. Bag på kommer det fælles finish-pas i `renderAt` (§4).
5. **Lyd: KUN sangen, ALDRIG SFX** (brugerens regel 2026-12-16). Lydsporet er brugerens sang-udsnit med krydsfade og limiter (~0,82). Ingen whoosh, pop, thud, klik, riser eller plask, heller ikke svagt. Bevægelsen synkes til beatet og vokalen i stedet.
   - **ALTID LOOP** (brugerens regel 2026-12-16):
     - Længden er et helt antal takter tæt på den ønskede længde: `TOTAL = round(N·4·BEAT·30)/30`.
     - Udsnittet starter ~en halv takt før en downbeat, så slut → start rammer beatet.
     - Lyden klippes kun med ~12 ms mikro-fade.
     - Billedet: titel og outro går ud ~0,7 s før slut. Derefter vender åbningsbilledet tilbage (papir-wipe, zoom, morph), så sidste frame = første frame, og kamera-zoom ender på frame 0's værdi.
     - Tjek ved at sammenligne still 0 og still TOTAL−1/30.
6. **Kritik-loop.** Kør først `node template/scan.mjs side.html`: den tegner alle frames hurtigt og fanger exceptions før den lange render. Render stills: `node template/render.mjs stills side.html mappe t1 t2 …`. Byg et kontaktark med `ffmpeg … tile=8x3` og læg det ved siden af referencens ark. Ret de 3 største afvigelser, og gentag mindst 2 gange.
7. **Render og lever.**
   - Render: `node template/render.mjs video side.html ud.mp4 --audio lyd.wav --workers 4`. Den skriver crf 18 og frames i `ud.mp4_frames`.
   - Lever: `ffmpeg -i ud.mp4 -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "Navn.mp4"`.
   - Lyden må ikke kodes to gange (AAC → AAC giver clipping). Læg lyd-filen direkte på: `ffmpeg -i "Navn.mp4" -i lyd.m4a -map 0:v -map 1:a -c copy -movflags +faststart ny.mp4`. Tjek bagefter, at peak er under −0,5 dBFS.
   - Slet `_frames`-mappen bagefter (den fylder ~0,5 GB).

## 2. Stil-kort (hvilket skill til hvad)

| Stil | Referencer | Skill |
|---|---|---|
| Piktogram / plakat-noir (creme papir, sort silhuet, ét rødt) | V1, N01, N03, N05, N16, N17, N19, N22, N24, N29 | piktogram-lyric-stil + stil-overgange (`piktogram-pro.html`) |
| **Piktogram noir / spotlight** (mørkt, lyskegle, røg, morph, gammel film) | N21 | dette skill: `piktogram-noir.html` |
| **Rød dør / graphic novel** (hjerte-lås, rapper, døre) | V3 | dette skill: `lyrik-showcase.html` s2–s3 |
| **Y2K-web / YouTube 2012** | V4 | dette skill: s4 + stil-overgange (`stil-kit.html` page/xpDialog) |
| **Projektor med rigtige fotos** | N10 | dette skill: s5 + `billeder-og-brands.md` |
| Diskette/cover → sol/måne → by | V5, N07 | dette skill: s1 (3D pop-up-København) eller nat-streg-lyric-stil (streg-by) |
| Mørkt papirklip | N27 | papirklip-moerk-lyric-stil |
| Filt-collage sommer | N06 | papir-collage-lyric-stil |
| 404-nat gradient | N11, N14 | gradient-nat-lyric-stil |
| Grøn ild | N08 | groen-ild-lyric-stil |
| Navy streg | V5, N13, N23, N26 | nat-streg-lyric-stil |
| **Dugget glas** (fingerskrift i dug, rum bag glasset) | N30 | dette skill: `stil-nye.html` del A |
| **Grime-zine** (halftone-udklip, løsesums-labels, lime) + rapperens foto med elefanthue | N31 | dette skill: `stil-nye.html` del B, `rapper-foto.html` R1 |
| **Musikvideo bag muren** (udklip bag mur, røde nøgleord) + filmisk nat/realistisk mur | N32 | dette skill: `stil-nye.html` del C, `rapper-foto.html` R2 |
| Natkørsel / neon-avatar / VHS / graffiti / chat / månegade / én tagning | N25 / N15 / N02 / N09 / N20 / N04 / N12, N18 | de tilsvarende `*-lyric-stil`-skills |
| Helt ny stil hver gang | – | lyric-video-ultimate (brug finish og opskrifter herfra) |
| Generel 1-scene-pr-linje-skabelon | – | viral-lyric-edit |

## 3. Ord → objekt (bogstaveligt, med de ægte ting)

- **Brand nævnt i teksten** (Capri-Sun, Cocio, Faxe Kondi, Haribo, Nike, Louis Vuitton …): tegn det ÆGTE produkt genkendeligt.
  - Rigtig form, farver og navnetræk, men som animeret papir/vektor med skygge.
  - Det falder ind med drop-shake og drejer i 3D (`cos(th)`-skalering + glans der flytter sig).
  - Brugeren har bedt om rigtige produkter. Se opskriften `pouch()` og brand-noterne i `billeder-og-brands.md`.
- **Rapper eller sang nævnt** (fx Gilli, Kesi, Tessa, Branco, eller sangens egen rapper): brug **nogle gange et rigtigt foto fra nettet**, mindst én scene pr. video, når rapperen er nævnt.
  - Vis det i projektoren, i en ramme, som zine-udklip med elefanthue (N31) eller som udklip bag muren (N32).
  - Foto i prioriteret rækkefølge:
    1. et foto eller klip brugeren sender;
    2. et CC-foto fra Openverse eller Wikimedia (`hent_billede.py "søgning"`);
    3. en officiel kilde fundet med de godkendte søgeværktøjer: presseside, Wikipedia-billedet (`hent_billede.py --url`) eller thumbnail fra den officielle musikvideo (`hent_billede.py --youtube`). Krediteres som "ikke fri: kun til brugerens egen fan-edit";
    4. en tegnet silhuet med navnet på et skilt.
  - Kreditér altid i `assets/KREDITERING.md`. Scrape aldrig søgemaskiners interne billed-API'er.
  - Opskrift: `references/rapper-og-musikvideo.md`.
- **Elefanthue / maske / "huen ned" / anonym:**
  - rapperens udklip (`ansigt.py`) i `rapper-foto-scene.js`, hvor huen trækkes ned og op med strik, syning, folder, rulle og skygger;
  - kasket eller hjelm angives som `"over"` i ansigt-JSON'en;
  - kun sangens egen kunstner, aldrig tilfældige personer.
- **"Musikvideoen" / klip fra videoen:**
  - Brugerens klip, eller et link hentet med `yt-dlp --download-sections` når brugeren beder om det.
  - Klippet køres gennem `udklip_video.py` og bliver en PNG-sekvens med alfa, der står bag muren (N32).
- **Penge / kroner / "lapper"**: illustrerede danske sedler, der regner ned og stables, med et tal-skilt (`note()`, `bundle()`). Eller et CC-foto af sedler i projektoren.
  - Lav aldrig en 1:1 printbar kopi af en rigtig seddel: altid stiliseret, skæv eller i perspektiv.
- **København / by / et sted**: byg det ALTID som en **3D-verden**, ikke et indsat foto (brugerens krav).
  - Brug `city()` i `lyrik-showcase.html`: en kanal i Nyhavn-stil, der folder sig op som en pop-up-bog, med gavle, tage, skorstene, både, lygter og spejling. Kameraet flyver ind.
  - Til noir: skylinen `kbh()`.
  - Fotos bruges KUN som "billede i billedet" (projektor, ramme, avis).
- **Danmark / landet**: lon/lat-kortet `denmark()` folder ud (piktogram-noir).
- **Fart / bil / "250"**: cabrio fra lyskeglen, speedometer med fartstriber (`speedo()`).
- **Røg / "røg" / cigar**: plume-røg med kornet stipple (`FIN.plume` + mønster), aldrig glat grå.
- **Hjerte / følelser**: hjerte-lås med øje → åbner → døre (V3).
- **Internet / "kan du huske"**: YouTube 2012-siden med pop-up-skilte og note-pillen "Kan du huske, da man så lyrics sådan her?".
- **Våben og stoffer tegnes ALDRIG.** Brug symboler i stedet: rystende hånd, sirene, en "X" over et objekt, røg uden kilde.

## 4. Finish-passet (skal med i hver video)

Rækkefølge pr. frame (se `renderAt` i begge skabeloner):

1. Papir (`FIN.paper`) eller mørk bund.
2. Scene-lag på 2'ere (`FIN.step`, 15 fps).
3. Kamera: `FIN.bob` × `FIN.shake` (drop-shake) × `FIN.weave` (filmgate) × langsom drift.
4. Push-overgange med `FIN.smear`.
5. Tekst-split: `FIN.lumMask` af billedet. Lys tekst bliver klippet til de mørke områder og mørk tekst til de lyse, så ordet er halvt hvidt og halvt sort over en lyskant (N21).
6. **Brugerens vandmærke (ALTID):** `FIN.watermark(M,W*SC,H*SC,'RAPFRADK')`. Det er lille (Anton 40 px på 1080), gennemsigtigt (28 % hvid med en svag mørk kant) og står midt i billedet. Det ligger fast og ryster ikke med kameraet. Kald det i device-koordinater lige før grain.
7. Efterbehandling i denne rækkefølge:
   1. `FIN.grain`;
   2. `FIN.dust`;
   3. `FIN.film` (flimmer, ridser, klat: gammel film);
   4. vignet med multiply.

Objekter **bouncer på beatet** (`FIN.bounce`: squash/stretch 2–4 %). Alt, der **lander**, får en `SHK`-hændelse `[tid, styrke]` (stort objekt 12–15, mellem 6–8, lille 3–4).

## 5. Anti-AI-slop-tjekliste (før levering)

- [ ] Hver figur har cast shadow eller papirklip-skygge. Intet flyder.
- [ ] Mindst halvdelen af overgangene er morph eller match-cut, ikke hårde klip.
- [ ] Grain skifter hver frame. Der er støv, film-flimmer og vignet. Sort er løftet til ~#151515.
- [ ] Figurer er høje og facetterede (hat, frakke, taske, cigaret), ikke pinde. Proportioner som N21/N24.
- [ ] Teksten ligger i den øverste zone, nøgleord slammes på ordtiden, og gamle linjer bliver grå, blurrer og glider op.
- [ ] Mindst ét ord er delt sort/hvidt over en lyskant (hvis scenen har lys og mørke).
- [ ] Hver landing har shake. Hvert beat har en lille bounce. **Ingen SFX**: lyden er kun sangen.
- [ ] **Videoen looper**: et helt antal takter, lyden er klippet på beatet, og sidste frame = første frame.
- [ ] Ingen watermark, @-handle eller TikTok-logo fra referencerne, og ingen kopierede figurer. Egne motiver i stilens grammatik.
- [ ] Brugerens EGET vandmærke **RAPFRADK** er med på hele videoen: lille, gennemsigtigt og midt i billedet (`FIN.watermark`).
- [ ] Outro: titel i verdenen → ♥ LIKE "hvis den ramte" · ⊕ FØLG "for mere" · 💬 SKRIV "hvad du synes" + "og ønsk det næste nummer". Rækkerne kommer én ad gangen (~0,25 s mellemrum). Ikoner er tegnet med paths, ikke emoji.
- [ ] Byer og steder er 3D-verdener med dybde, kamerabevægelse og spejling, ikke flade fotos.
- [ ] Fotos og brands er krediteret (`assets/KREDITERING.md`).

## 6. Værktøjer og plugins (undersøgt 2026-12-10)

- **Har vi og bruger:**
  - motion-reel: beat-grid, alignment, kritik-loop, mix;
  - watch-video: se referencer, keyframes og transskription;
  - de 13 `*-lyric-stil`-skills;
  - lyric-video-ultimate, viral-lyric-edit, stil-overgange;
  - HyperFrames-metoden: `skills/_downloadet/hyperframes`.
- **Foreslået til installation:** plugin **animation-studio** (kode-tegnede, håndanimerede 9:16-shorts).
- **Billeder:**
  - Openverse API (`template/hent_billede.py`): gratis og uden nøgle, men giver 429 i stød, så vent og prøv igen.
  - Wikimedia Commons: 429 fra den delte proxy.
  - Octen image_search: kræver betaling (403).
  - MCP-registret har **Parallel Search** (uden login, med image search). Det kan tilføjes, hvis Openverse ikke rækker.
- Playwright/Chromium er forinstalleret. Brug aldrig `playwright install`.
- **Foto og klip:**
  - `pip install "opencv-python-headless<5" "rembg[cpu]" yt-dlp`. OpenCV 5 mangler CascadeClassifier, derfor <5. rembg henter u2net-modellerne fra GitHub første gang.
  - `ansigt.py` finder ansigt, øjne, mund og hage og laver udklip.
  - `udklip_video.py` laver klip om til en PNG-sekvens med alfa.
- **Remotion** (`template/remotion/`, Remotion 4.0.545):
  - `npm run dev` åbner Studio, `npm run render` laver mp4.
  - `remotion.config.ts` bruger containerens headless Chrome, hvis den findes.
