---
name: lyrik-videos-dk
description: "Master skill for Danish TikTok lyric edits (9:16, 1080x1920) in the exact look of the user's 34 reference videos: picks the style skill per song or section, plans one literal scene per line, and builds it in canvas code with the reference finish (paper or old-film grain, stop-motion on twos, beat bounce, drop-shake, cut-paper shadows, split black/white text). Adds scene recipes the references use: morph transitions (light->car, moon->ball, man->smoke->cigar), heart-lock -> 3D opening -> door corridor, floppy -> sun -> real Copenhagen photo, YouTube-2012 page with pop-ups, projector with real photos, brand products named in the lyric (e.g. Capri-Sun), Danish banknotes and real rapper photos. Use whenever the user asks for 'lyrik videos dk', a lyric video or lyric edit for a Danish song, a new scene like the references, or sends a song, lyrics, cover or reference video."
---

# Lyrik videos DK: master-skillet

Svar altid på dansk. Det her skill styrer de andre. Det vælger stil, planlægger scener, henter billeder og bygger videoen med de nye scene-opskrifter. Målet er referencekvalitet: det skal ligne et fotograferet papirklip eller en gammel filmstrimmel, ikke "AI-slop".

## 0. Hvad du skal læse

| Behov | Læs |
|---|---|
| Bevægelse, finish og overgange (ALTID) | skill **stil-overgange** (SKILL.md + `references/finish-referencekvalitet.md`) |
| Den nye værktøjskasse: morph, delt tekst, gammel film, skygger, røg, 3D-hjerte, døre, YouTube, projektor, brands, sedler | `references/scene-opskrifter.md` |
| Billeder fra nettet, rappere, brands, penge, kreditering | `references/billeder-og-brands.md` |
| Hvilken referencevideo viser hvad | `references/reference-katalog.md` |
| Kørende kode | `template/piktogram-noir.html` (N21-grammatik) og `template/lyrik-showcase.html` (V3/V4/V5/N10-scener). Begge bruger `template/fin.js` |

## 0b. Før du starter: find de NYESTE regler (brugeren 2026-12-22)

Reglerne og stil-listen ligger på arbejds-grenene, og en ny session starter ofte fra en gammel gren. Brugeren måtte derfor minde om en regel, der allerede var gemt. Gør altid dette først:

1. `git ls-remote --heads origin`, find grenen med det nyeste commit (`gh api repos/<ejer>/<repo>/commits/<sha> --jq .commit.committer.date`), og læs dens `CLAUDE.md`, `stile/README.md` og dette skill.
2. Er din gren en forfader til den, så `git merge --ff-only origin/<gren>`, før du bygger noget.
3. Faste regler: **træk stilen med `python3 stile/vaelg_stil.py`** (næsten altid ny, sjældent en gammel, 3D er kun én af mulighederne; 2026-12-23), sømløst loop på helt antal slag, vandmærke RAPFRADK (danske sange) / MUSICFRAMES (engelske sange), ingen SFX, præcis ord-sync, gem stilen bagefter.

## 1. Arbejdsgang (følg den hver gang)

1. **Sang og tekst.** Tag brugerens lyd og tekst. Find BPM og beat-grid, og lav ordtider.
   - Brug **motion-reel** til transskription og word alignment, hvis teksten ikke er timet.
   - Eller brug `template/timing/`. **Bedst: `ctc_align.py`** (forced alignment af den kendte tekst med omnilingual 1B CTC, på både vokal og mix). Whisper turbo (`fine.py`/`ver.py`) bruges kun til at afgøre usikre ord. Resultatet skrives i markup-filen `tekst.txt` → `gen.py` → `timing.js`. Se README'en og lyric-video-cinematic §8.
   - BPM: autokorrelation af onset-envelopen, ikke `librosa.beat.beat_track` (gav 125 i stedet for 94 BPM på drill).
   - Uden lyd: lav et beat med `template/beat6.py` som skabelon (kun numpy, 90 BPM, SFX på hver hændelse).
2. **Kig på YouTube-linket først: `python3 stile/link.py LINK mappe`** (brugeren 2026-12-23: "kig altid på det link, jeg sender"). COVER = byg stilen ud fra coveret (teknik, farver, motiv, skrift), og spring lodtrækningen over. MUSIKVIDEO = billeder af rapperen må bruges, men kun nogle gange.
   **Træk ellers stilen: `python3 stile/vaelg_stil.py`** (brugeren 2026-12-23: tilfældigt, næsten altid ny, lav chance for en gammel). **En NY næsten hver gang** (brugerens ønske 2026-12-19: "lav ny stil hver edit og gem alle styles"). Se `stile/README.md` for alle stile, der allerede er brugt, og vælg en, der ikke står der, medmindre brugeren beder om en bestemt stil ved navn. Når videoen er færdig: tilføj stilen i `stile/README.md` (navn, udseende, sang, mappe, opskrift) og et preview (`stile/preview/<navn>.jpg`, 8 frames side om side), og skriv en opskrift i `scene-opskrifter.md`.
   **Skift også medie (brugerens rettelse 2026-12-21):** ikke ægte fotos hver gang. Vælg mellem fx helt tegnet/illustreret, glød/partikler, tekstil, tryk, spil, fotocollage, rapperens foto eller musikvideo-frames, og brug ikke samme medie to videoer i træk. Penge kan være én seddel i 3D, tegnet i stilens udtryk. Rapperen (foto/musikvideo) kun i nogle edits. Se sæt R i `references/reference-katalog.md`.
   **Tidligere:** Brug tabellen i §2: ud fra coveret, stemningen eller brugerens ønske. Én stil pr. video, eller én pr. del i en lang sang. Er der et cover, så byg verdenen i coverets farver og motiver (V5 og N07 starter med coveret).
3. **Scene-plan: én bogstavelig scene pr. linje.**
   - Overgangene skal være *morph eller match-cut*, ikke bare klip. Det, der slutter en scene, bliver til det, der starter den næste.
   - Skriv planen som en tabel: tid, tekst, motiv, overgang ind, hvad lander på beatet.
   - Ord-til-objekt-regler: §3.
4. **Byg i canvas.** Kopiér den skabelon, der ligner mest, og hold kontrakten: `#c`, `renderAt(t)`, `TOTAL`, `window.ready`, `?scale=`. Hver scene er en funktion `sX(t)` på egen lag-canvas. Bag på kommer det fælles finish-pas i `renderAt` (§4).
5. **Lyd.** Brug kun brugerens sang. **Ingen SFX**, medmindre brugeren selv beder om det (brugeren fik SFX fjernet igen på Kærlighed, 2026-12-10). `template/remotion-fin/sfx.py` findes, hvis de en dag ønskes.
6. **Kritik-loop.** Render stills: `node template/render.mjs stills side.html mappe t1 t2 …`. Byg et kontaktark med `ffmpeg … tile=8x3` og læg det ved siden af referencens ark. Ret de 3 største afvigelser, og gentag mindst 2 gange.
7. **Loop.** Planlæg overgangen fra outro tilbage til første scene allerede i scene-planen (se §5 og opskrift §O). Tjek med stills af de sidste 3 og første 3 frames side om side.
8. **Render og lever.**
   - Render: `node template/render.mjs video side.html ud.mp4 --audio lyd.wav --workers 4`. Den skriver crf 18 og frames i `ud.mp4_frames`.
   - Lever: `ffmpeg -i ud.mp4 -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "Navn.mp4"`.
   - Slet `_frames`-mappen bagefter (den fylder ~0,5 GB).

## 2. Stil-kort (hvilket skill til hvad)

| Stil | Referencer | Skill |
|---|---|---|
| Piktogram / plakat-noir (creme papir, sort silhuet, ét rødt) | V1, N01, N03, N05, N16, N17, N19, N22, N24, N29 | piktogram-lyric-stil + stil-overgange (`piktogram-pro.html`) |
| **Piktogram noir / spotlight** (mørkt, lyskegle, røg, morph, gammel film) | N21 | dette skill: `piktogram-noir.html` |
| **Rød dør / graphic novel** (hjerte-lås, rapper, døre) | V3 | dette skill: `lyrik-showcase.html` s2–s3; hel video: `hun-sagde-roed-doer/` + opskrift §U |
| **Telefonen** (hele historien på hans telefon: chat, kamera, noter, kalender i 2,5D med hånd) | – | dette skill: `hun-sagde-telefon/` + opskrift §V |
| **Blå time** (papirklip i blåt og guld: himmel, limousine, planeter, København → Bellevue; lyse, drømmende numre) | – | dette skill: `blaa-himmel/` + opskrift §W |
| **Blitz** (engangskamera til en fest: hårdt blitzlys, røde øjne, datostempel, filmrulle mellem billederne; fest-/klubnumre) | – | dette skill: `min-drink/` + opskrift §X |
| **Overvågning** (politiets kameraer: grønlig CCTV, termisk helikopter, bodycam, skærmvæg med 9 feeds, røde sporingsrammer; gade-/gangster-rap) | – | dette skill: `her-eller-habez/` + opskrift §Y |
| **Napoli-plakat** (gamle italienske rejse-/sports-/reklameplakater på en mur: flade serigrafi-farver, halvtone, papir og klister-rynker, 2,5D-lag, riv/kør langs muren/klistre over; bil-/luksus-/Italien-rap) | – | dette skill: `turbo-s/` + opskrift §Z |
| **Asfalt-kridt** (farvet gadekridt på asfalt set oppefra: tegnes frem streg for streg, kogende kridt, rigtige ting med skygge, kameraet kører op ad gaden, svamp og regnvand som overgange; håb/kamp/livet-numre) | – | dette skill: `overleve/` + opskrift §Æ |
| **Stjernebillede** (gammelt stjerneatlas om natten: stjernebilleder der popper frem og forbindes, guld-gravering af tingen, latinske atlas-navne, himlen drejer med stjernespor, morph/zoom/stjerneskud; kærligheds-/længsels-/natte-numre) | – | dette skill: `stjernekigger/` + opskrift §Ø |
| **Tegneserie** (pop-art tegneseriehæfte på avispapir: rasterprikker, tyk tusch der koger, forskudte farveplader, gule fortællebokse, lydord KRAK!/BANG!, ruder der glider/zoomer/sprænger/vendes som blade; gangster-/drømme-/fra-bunden-numre) | – | dette skill: `alt-eller-intet/` + opskrift §AA |
| **Tatovering** (sort-grå tatoveringer på brun hud: kameraet kører hen over én krop, lilla stencil → maskine i sort handske trækker stregerne → skygge → rødme; levende tatoveringer; kroppen vender; køkkenrulle tørrer af til loopet; gangster-/gade-/fra-bunden-numre) | – | dette skill: `alt-eller-intet-tatovering/` + opskrift §AB |
| **Røntgen** (levende røntgenbilleder på mørk blå film: knogler, metal og glas lyser, blødt væv er tåge; radiologens røde tusch; blod er det eneste røde; scannerlinje/film-skift/blitz/glitch; patientkort med rapperens foto; rap med krop, læge, stoffer, slagsmål) | – | dette skill: `cph-platform/` + opskrift §AC |
| **Arkade** (16-bit pixel-platformspil på CRT: rapperen som spilfigur i en sidescroller gennem nattens København; én bane-zone eller spilskærm pr. linje; RPG-dialogboks, HUD, kampskærm, VS med foto-pixelportræt, hitliste, arkadeskab, GAME OVER; mosaik-loop) | – | dette skill: `cph-platform-arkade/` + opskrift §AD |
| **All-in** (spillekort og jetoner på grønt casino-filt under en lampe; ét kamera der kører én hel cirkel rundt om bordet, én kort-scene pr. linje; guldfolie-tekst; outro som jetonskilte og croupier-rive; loop: alt skrabes væk og kortene flyver tilbage i dækket) | – | dette skill: `alting-ingenting/` + opskrift §AE |
| **Postkort** (rejse på et gammelt foldet verdenskort med ægte kystlinjer; hver linje er et ægte foto som postkort med frimærke og poststempel på det rigtige sted; rød stiplet rute med fly; tusch-tekst på malertape; loop: vinden blæser kortene af, kameraet lander på det tomme kort) | – | dette skill: `alting-ingenting-postkort/` + opskrift §AF |
| **Løsesum** (ægte fotos klippet UD med sakse-kant på en grøn skæremåtte set ovenfra; løsesums-tekst af udklippede bladbogstaver; rød tusch-doodles; tegnede danske sedler regner; saksen klipper babyen ud af en bladside som loop) | – | dette skill: `spor-6/` + opskrift §AG |
| **Pitch-deck** (investorpræsentation: hvide dias på navy scene, 3D-overgange med perspektiv-strimler, overskrift bygges ord for ord med highlighter, animerede grafer/stempler, ægte udklip og brugerens egne sedler; terning tilbage til forsiden som loop) | – | dette skill: `ung-entreprenoer/` + opskrift §AH |
| **Dugget rude** (fingertegning og håndskrift i duggen på en bilrude om natten; byens bokeh skinner gennem stregerne, røde nøgleord lyser fra et rødt lys udenfor; aftryk af hånd/knytnæve/læber, flipbog hvert slag, dryp; ting bag glasset; alt dugger til igen som loop) | – | dette skill: `icekiid-cypher/` + opskrift §AI |
| **Modellervoks** (claymation: alt i ler, stop-motion på 2'ere, blød ler-skygge + fingeraftryk + slagskygge, boil; rullede ler-bogstaver der popper og bliver mast; ting bliver mast og nye popper op; lerklump som loop) | – | dette skill: `icekiid-cypher-ler/` + opskrift §AJ |
| **Neonlys-film** (fotorealistisk 3D-spillefilm renderet i Blender/Cycles: én våd københavnsk natgade, rigtige figurer, lysspor, flammer, ur, badekar med guld, fest; hvert vers-afsnit har sin egen duotone-farve; teksten opfører sig som ordet; loop: vennen er tilbage på polaroiden) | – | dette skill: `langt-vaek/` + opskrift §AK |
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
- **Ægte fotos skal klippes UD (brugerens krav 2026-12-21):** aldrig et rektangulært foto lagt oven på scenen. Fjern baggrunden (`spor-6/tools/udklip.py`, rembg/ISNet), giv udklippet sakse-kant og skygge, og animér det i stilen. Brug rapperens foto/musikvideo-frames, når brugeren sender dem (YouTube er blokeret her). Se `billeder-og-brands.md` §1b.
- **Penge / kroner / "lapper"**: brug BRUGERENS EGNE billeder af danske sedler og mønter i `assets/penge/` (sendt 2026-12-21, se `assets/penge/README.md`): udklippede 1000/500/200/100/50-sedler og 9 mønter, der regner, stables, tælles og triller. Altid i bevægelse/perspektiv, aldrig en flad printbar 1:1-kopi.
  - Lav aldrig en 1:1 printbar kopi af en rigtig seddel: altid stiliseret, skæv eller i perspektiv.
- **København / by / et sted**: vis stedet i **stilens eget medie** (tegnet, klippet, trykt, syet, projiceret …) med dybde og liv, og lad det gøre det, linjen siger. Ikke et foto sat ind som baggrund. `city()` (3D-by) bruges kun, når stilen er trukket som 3D, eller brugeren beder om det (2026-12-23).
  - Brug `city()` i `lyrik-showcase.html`: en kanal i Nyhavn-stil, der folder sig op som en pop-up-bog, med gavle, tage, skorstene, både, lygter og spejling. Kameraet flyver ind.
  - Til noir: skylinen `kbh()`.
  - Fotos bruges KUN som "billede i billedet" (projektor, ramme, avis).
- **Danmark / landet**: lon/lat-kortet `denmark()` folder ud (piktogram-noir).
- **Fart / bil / "250"**: cabrio fra lyskeglen, speedometer med fartstriber (`speedo()`).
- **Røg / "røg" / cigar**: plume-røg med kornet stipple (`FIN.plume` + mønster), aldrig glat grå.
- **Hjerte / følelser**: hjerte-lås med øje → åbner → døre (V3).
- **Internet / "kan du huske"**: YouTube 2012-siden med pop-up-skilte og note-pillen "Kan du huske, da man så lyrics sådan her?".
- **Gambling-ord censureres på skærmen (brugerens krav 2026-12-21, TikTok tillader ikke gambling):** "lotto" skrives "L*TTO" (en stjerne i stedet for en vokal), og det samme gælder casino, bet/odds, poker, jackpot og lignende. Sæt stjernen allerede i markup-filen (`!*l*tto`; `mk.py` fjerner kun `*` og `!` foran ordet). Lyden røres ikke. Spørg brugeren, før gambling-billeder (lottokugler, spillemaskiner) tegnes.
- **Gangster-/rapsange vises bogstaveligt (brugerens ønske 2026-12-18):** står der kniv, piller, pistol, machete eller "shooters", så tegnes det: en realistisk kniv i hjertet med smerte (blod løber, hjertet banker, rødt i kanten), piller der vælter ud, folk fra blokken med machetes/pistoler, banden der skyder i alle retninger. Ingen pæne omskrivninger (istap for kniv, snebolde for skud). Hold det stiliseret: skud rammer ting (gnister, kuglehuller, sne der sprøjter), aldrig mennesker, og ingen blod på mennesker. Rigtige kunstnere tegnes ikke med våben. Kode: `december-tagning/weapons.js` (`knifeReal`, `pistolReal`, `pistolSil`, `macheteDraw`, `muzzle`, `tracer`, `pillBottle`). Slå gadesprog op ("gøb"/"bøs" = pistol, "tchicka" = pige, "trammer" = tremmer).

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
- [ ] Brugerens EGET vandmærke, **RAPFRADK på danske sange og MUSICFRAMES på engelske** (2026-12-23), på hele videoen (brugerens krav 2026-12-18): lille og gennemsigtigt midt i billedet, tegnet til sidst i `renderAt` efter tekst og outro: `X.save();X.globalAlpha=.24;txt('RAPFRADK',540,978,40,'#ffffff',{ls:12});X.restore();` Ét og samme sted hele vejen, så loopet ikke hopper. På lyse baggrunde (papir, kort) forsvinder hvid tekst: tilføj en tynd mørk kant før fyldet (`strokeText` med `rgba(28,20,12,.95)`, lineWidth 3,5, alpha .3), og tjek et udsnit i fuld opløsning (Postkort, 2026-12-21).
- [ ] Outro: titel i verdenen → ♥ LIKE "hvis den ramte" · ⊕ FØLG "for mere" · 💬 SKRIV "hvad du synes" + "og ønsk det næste nummer". Rækkerne kommer én ad gangen (~0,25 s mellemrum). Ikoner er tegnet med paths, ikke emoji.
- [ ] Byer og steder er lavet i stilens eget medie med dybde og kamerabevægelse, ikke flade fotos. 3D kun, når lodtrækningen gav 3D, eller brugeren bad om det.
- [ ] Fotos og brands er krediteret (`assets/KREDITERING.md`).
- [ ] **Loop (brugerens krav, altid):** sidste frame glider sømløst over i første frame. Ingen fade til sort, lyset/scenen er tændt fra frame 0, og kameraet er tilbage i startindstillingen. Lyden er et helt antal slag (helst delelig med 8), og slutningen crossfader ind i lyden lige før klippets start. Opskrift: `references/scene-opskrifter.md` §O (én tagning: §Q, gaden som en ring). Ønsker brugeren en bestemt længde, så vælg det nærmeste hele antal slag, der ikke skærer en linje over, og sig hvorfor.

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
