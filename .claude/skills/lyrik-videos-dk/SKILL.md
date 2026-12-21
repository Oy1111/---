---
name: lyrik-videos-dk
description: "Master skill for Danish TikTok lyric edits (9:16, 1080x1920) in the exact look of the user's 34 reference videos: picks the style skill per song or section, plans one literal scene per line, and builds it in canvas code with the reference finish (paper or old-film grain, stop-motion on twos, beat bounce, drop-shake, cut-paper shadows, split black/white text). Adds scene recipes the references use: morph transitions (light->car, moon->ball, man->smoke->cigar), heart-lock -> 3D opening -> door corridor, floppy -> sun -> real Copenhagen photo, YouTube-2012 page with pop-ups, projector with real photos, brand products named in the lyric (e.g. Capri-Sun), Danish banknotes and real rapper photos. Includes the photoreal 'Ægte-3D historie' style (three.js, template/aegte-3d/): a realistic 3D place at night with the rapper's real photo in a lightbox, a counter that ticks with the song (fuel-pump display), real-looking Danish banknotes, indbetalingskort, rykker and lønseddel, Netto/Lidl/Aldi signs, an original 3D white mask hanging on the pump nozzle, realistic hands, BETALT stamps and motion-blurred whip-pans. Also includes the 'FOTO-2.5D collage-historie' style (template/foto-25d/): only real photos, logos and product cutouts (fetched from Wikimedia/Openverse or sent by the user, background removed with udklip.py, also the rapper cut out of the music video) in 2.5D layers with cast shadows, lamp light, dust and grain, one literal real thing per line (a place name shows a photo of it, Lidl shows the Lidl logo, Nokia shows a real Nokia with its own screen), a new set idea for every edit (cork board with red string, fogged glass, wall plus music-video cutouts, YouTube 2012, dark flat lay, newspaper …) and only a few true 3D props. Use whenever the user asks for 'lyrik videos dk', a lyric video or lyric edit for a Danish song, a new scene like the references, or sends a song, lyrics, cover or reference video."
---

# Lyrik videos DK: master-skillet

Svar altid på dansk. Det her skill styrer de andre. Det vælger stil, planlægger scener, henter billeder og bygger videoen med de nye scene-opskrifter. Målet er referencekvalitet: det skal ligne et fotograferet papirklip eller en gammel filmstrimmel, ikke "AI-slop". Eller, i stilen **Ægte-3D historie**, en realistisk 3D-verden med ægte danske ting og rapperens rigtige foto (`references/aegte-3d-historie.md`).

## 0. Hvad du skal læse

| Behov | Læs |
|---|---|
| Bevægelse, finish og overgange (ALTID) | skill **stil-overgange** (SKILL.md + `references/finish-referencekvalitet.md`) |
| Den nye værktøjskasse: morph, delt tekst, gammel film, skygger, røg, 3D-hjerte, døre, YouTube, projektor, brands, sedler | `references/scene-opskrifter.md` |
| Billeder fra nettet, rappere, brands, penge, kreditering | `references/billeder-og-brands.md` |
| **Ægte-3D historie** (realistisk 3D-verden, rapperens foto, ægte danske sedler/regninger/Netto/Lidl, egen hvid maske i 3D, hænder) | `references/aegte-3d-historie.md` + `template/aegte-3d/` |
| **FOTO-2.5D collage-historie** (kun rigtige billeder i lag, rapperen/musikvideo-udklip, korn, skygger, lys, ny sæt-idé hver gang) | `references/foto-25d-collage.md` + `template/foto-25d/` |
| Hvilken referencevideo viser hvad | `references/reference-katalog.md` |
| Kørende kode | `template/piktogram-noir.html` (N21-grammatik) og `template/lyrik-showcase.html` (V3/V4/V5/N10-scener). Begge bruger `template/fin.js` |

## 1. Arbejdsgang (følg den hver gang)

1. **Sang og tekst.** Tag brugerens lyd og tekst. Find BPM og beat-grid, og lav ordtider.
   - Brug **motion-reel** til transskription og word alignment, hvis teksten ikke er timet.
   - Uden lyd: lav et beat med `template/beat6.py` som skabelon (kun numpy, 90 BPM, SFX på hver hændelse).
2. **Vælg stil.** Brug tabellen i §2: ud fra coveret, stemningen eller brugerens ønske. Én stil pr. video, eller én pr. del i en lang sang. Er der et cover, så byg verdenen i coverets farver og motiver (V5 og N07 starter med coveret).
3. **Scene-plan: én bogstavelig scene pr. linje.**
   - Overgangene skal være *morph eller match-cut*, ikke bare klip. Det, der slutter en scene, bliver til det, der starter den næste.
   - Skriv planen som en tabel: tid, tekst, motiv, overgang ind, hvad lander på beatet.
   - Ord-til-objekt-regler: §3.
4. **Byg i canvas.** Kopiér den skabelon, der ligner mest, og hold kontrakten: `#c`, `renderAt(t)`, `TOTAL`, `window.ready`, `?scale=`. Hver scene er en funktion `sX(t)` på egen lag-canvas. Bag på kommer det fælles finish-pas i `renderAt` (§4).
5. **Lyd.** Brug kun brugerens sang. **Ingen SFX**, medmindre brugeren selv beder om det (brugeren fik SFX fjernet igen på Kærlighed, 2026-12-10). `template/remotion-fin/sfx.py` findes, hvis de en dag ønskes.
6. **Kritik-loop.** Render stills: `node template/render.mjs stills side.html mappe t1 t2 …`. Byg et kontaktark med `ffmpeg … tile=8x3` og læg det ved siden af referencens ark. Ret de 3 største afvigelser, og gentag mindst 2 gange.
7. **Render og lever.**
   - Render: `node template/render.mjs video side.html ud.mp4 --audio lyd.wav --workers 4`. Den skriver crf 18 og frames i `ud.mp4_frames`.
   - Lever: `ffmpeg -i ud.mp4 -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "Navn.mp4"`.
   - Slet `_frames`-mappen bagefter (den fylder ~0,5 GB).

## 2. Stil-kort (hvilket skill til hvad)

| Stil | Referencer | Skill |
|---|---|---|
| **Ægte-3D historie** (realistisk 3D-sted om natten, rapperens rigtige foto i lyskasse, tællende display, ægte sedler, indbetalingskort, rykker, lønseddel, Netto/Lidl/Aldi-skilte, realistiske hænder, whip-pan med motion blur) | R1, R2 | dette skill: `template/aegte-3d/` + `references/aegte-3d-historie.md` |
| **FOTO-2.5D collage-historie** (rigtige fotos, logoer og produkter klippet ud i 2.5D-lag, rapperen fra foto eller musikvideo, kastet skygge, lampe, støv, korn; nyt sæt hver gang: opslagstavle, dugget glas, mur + musikvideo, YouTube 2012, flat lay …) | R3, R4, R5, R6 (+ R1, R2) | dette skill: `template/foto-25d/` + `references/foto-25d-collage.md` |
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
| Natkørsel / neon-avatar / VHS / graffiti / chat / månegade / én tagning | N25 / N15 / N02 / N09 / N20 / N04 / N12, N18 | de tilsvarende `*-lyric-stil`-skills |
| Helt ny stil hver gang | – | lyric-video-ultimate (brug finish og opskrifter herfra) |
| Generel 1-scene-pr-linje-skabelon | – | viral-lyric-edit |

## 2b. Gemte stile (brugeren kan bede om dem ved navn)

**Gemte stile bruges KUN, når brugeren selv nævner dem ved navn.** Ingen af dem er standard (brugeren 2026-12-21). Ellers vælges en ny stil til hver video. Uanset stil bruges altid ægte/realistiske billeder: rigtige fotos, logoer, danske sedler, produkter og rapperens foto eller musikvideo.

| Navn | Sådan beder brugeren om den | Kode | Opskrift | Preview | Eksempel |
|---|---|---|---|---|---|
| **Ægte-3D historie** (gemt 2026-12-20) | "Ægte-3D", "realistisk 3D som Jamaika-videoen", "med rigtige sedler/Netto/Lidl og rapperens billede" | `template/aegte-3d/` | `references/aegte-3d-historie.md` | `references/aegte-3d-preview.jpg` | `videoer/eksempel-aegte-3d/` ("Fuld Tank", 32 s, med 3D-masken) |
| **FOTO-2.5D collage-historie** (gemt 2026-12-20) | "foto-2.5D", "2.5D collage", "som Gilli/DC/B100-videoerne" | `template/foto-25d/` | `references/foto-25d-collage.md` | `references/foto-25d-preview.jpg` | `videoer/eksempel-foto-25d/` ("Hele historien", 26,7 s, opslagstavle) |

Når en gemt stil bruges på en ny sang: kopiér kode-mappen, skriv `LINES` og `CAM` efter ordtiderne, byg stederne fra teksten, bed om rapperens foto (`?foto=`), og hold RAPFRADK-vandmærket og det sømløse loop. Ægte-3D har sin egen finish (dybdeskarphed, bloom, motion blur på whip, korn, vignet), så papir- og 2'er-punkterne i §4–§5 gælder ikke for den. Det samme gælder FOTO-2.5D (spot, støv, vignet, korn, skygger fra én lampe). Her skal **sættet være nyt for hvert edit**: se listen og "Brugte sæt" i `references/foto-25d-collage.md`, og skriv det nye sæt ind bagefter.

## 3. Ord → objekt (bogstaveligt, med de ægte ting)

- **Brand nævnt i teksten** (Capri-Sun, Cocio, Faxe Kondi, Haribo, Nike, Louis Vuitton …): tegn det ÆGTE produkt genkendeligt.
  - Rigtig form, farver og navnetræk, men som animeret papir/vektor med skygge.
  - Det falder ind med drop-shake og drejer i 3D (`cos(th)`-skalering + glans der flytter sig).
  - Brugeren har bedt om rigtige produkter. Se opskriften `pouch()` og brand-noterne i `billeder-og-brands.md`.
- **Rapper eller sang nævnt** (fx Gilli, Kesi, Tessa, Branco): vis et foto af personen i projektoren, en billedramme eller en "avis".
  - Foto i prioriteret rækkefølge:
    1. et foto brugeren sender;
    2. et CC-foto fra Openverse eller Wikimedia (`hent_billede.py`), krediteret i `assets/KREDITERING.md`;
    3. en tegnet silhuet med navnet på et skilt.
  - Pres-/albumfotos fra nettet må kun bruges, hvis brugeren har rettighederne eller selv sender dem.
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
- **Våben, piller og bander** vises bogstaveligt, når teksten siger det (brugerens regel, 2026-12-18): stiliseret, ingen blod på mennesker (skud rammer ting), og aldrig i hånden på en rigtig kunstner.
- **Ægte ting frem for symboler** (brugerens ønske, 2026-12-20): sedler, regninger, butikslogoer, pumpe-displays og hænder skal ligne de rigtige. I stilen Ægte-3D historie er rapperens foto altid i billedet. Se `references/aegte-3d-historie.md`.

## 4. Finish-passet (skal med i hver video)

Rækkefølge pr. frame (se `renderAt` i begge skabeloner):

1. Papir (`FIN.paper`) eller mørk bund.
2. Scene-lag på 2'ere (`FIN.step`, 15 fps).
3. Kamera: `FIN.bob` × `FIN.shake` (drop-shake) × `FIN.weave` (filmgate) × langsom drift.
4. Push-overgange med `FIN.smear`.
5. Tekst-split: `FIN.lumMask` af billedet. Lys tekst bliver klippet til de mørke områder og mørk tekst til de lyse, så ordet er halvt hvidt og halvt sort over en lyskant (N21).
6. Efterbehandling i denne rækkefølge:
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
- [ ] Hver landing har shake. Hvert beat har en lille bounce. (SFX kun hvis brugeren beder om det.)
- [ ] Ingen watermark, @-handle eller TikTok-logo fra referencerne, og ingen kopierede figurer. Egne motiver i stilens grammatik.
- [ ] Outro: titel i verdenen → ♥ LIKE "hvis den ramte" · ⊕ FØLG "for mere" · 💬 SKRIV "hvad du synes" + "og ønsk det næste nummer". Rækkerne kommer én ad gangen (~0,25 s mellemrum). Ikoner er tegnet med paths, ikke emoji.
- [ ] Byer og steder er 3D-verdener med dybde, kamerabevægelse og spejling, ikke flade fotos.
- [ ] Fotos og brands er krediteret (`assets/KREDITERING.md`).

## 5b. Finish i Remotion (React/SVG) i stedet for canvas

`template/remotion-fin/` er FIN porteret til Remotion (brugt på Kirkevinduet, Gilli, Atypisk, Kesi - Kærlighed):
- `fin.ts`: `bob(t, nøgletider)` på de rigtige beats (BEATS), `weave`, `shake(t, [[tid, px]])`, `bounce`, `drift`. Læg dem på kamera-transformen; teksten får bob+shake+weave, men ikke drift/zoom.
- `FilmFinish.tsx`: støv/hår, flimmer og svage ridser som overlay øverst. Grain og løftet sort (`colorlevels` ~0,075) lægges på i ffmpeg-postfx, hver frame.
- `sfx.py`: syntetiske SFX (glas-ting, skår, revne, whoosh, thud, chime, pop) på ordtider, −17 dB under vokalen. **Bruges ikke som standard**: brugeren vil kun have sangen.
- `render-chunks.sh`: render i bidder på ~420 frames (én lang Remotion-render med tung SVG dør med Chrome-OOM).
- **Glatte 2,5D-stile** (én verden, kamera-rejse): ingen 2'ere. Brug i stedet bob + weave + drift, så "moving" når ~0,7 i `finish_scan.py` (uden dem: 0,51).
- **Ord-slam på lange ord:** skalér slam ned (0,35× for ord over 8 bogstaver), ellers klippes de ved kanten.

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
