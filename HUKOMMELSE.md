# Hukommelse (samlet fra alle grene og begge konti, 2026-12-23)

Læs før hver video. Reglerne fra brugeren står i `CLAUDE.md` og gælder altid. Her står baggrunden, hvad der virker, og hvilke fælder der er. Tilføj nyt efter hver video, og ret det, der ikke længere er sandt. Er to punkter uenige, gælder det nyeste fra brugeren.

## Brugerens ønsker, med dato

- **2026-12-23, kl. 10.29 og 10.43 dansk tid (nyeste, sagt to gange med 30 referencevideoer):** "Du skulle ikke lave 3D hele tiden, du skal lave en ny og god og kreativ idé for hver gang" og "Kun nogen få gange at 3D skal være der". To videoer i træk (Neonlys-film og Vaskekælderen) blev opfattet som 3D, selv om den ene var "ægte ting". Derfor: 3D ca. hver 20. video og mindst 8 imellem, og "ting" og "sted" bygges af fotos, tryk, udklip eller tegning. Tjeklisten over det, referencerne har til fælles, står sidst i `reference-katalog.md`.
- **2026-12-23 (vigtigst, sagt tredje gang med de samme referencer):** "Lav en ny idé for hver edit … nogle gange bruger den musikvideoer fra rapperen eller billeder eller realistiske billeder af ting og så helt nye idéer." Det er IDÉEN, der skal være ny, ikke kun tegnestilen. Referencernes opskrift:
  1. Én fysisk ting eller ét sted fra titlen bærer hele videoen (persienner, projektor, benzinstander, dugget spejl, lysbord, to telefoner på et bord, en mur).
  2. Rapperens foto eller musikvideo er med i ca. 8 af 13, realistiske ting i ca. 5 af 13, og tegnet i ca. 4 af 13. Aldrig det samme to gange i træk.
  3. Lille linje og ét kæmpe nøgleord i smal, fed skrift i øverste tredjedel. Sort eller creme og ÉN accentfarve. Ordene kommer ét ad gangen, og det kommende ord står svagt.
  4. Teksten bliver også skrevet på tingene i scenen (display, mærkat, dug, skilt).
  5. Outroen foregår i samme verden (skilte på pinde, lysbordet, bonen).
- **2026-12-23:** Stilen trækkes tilfældigt: næsten altid ny, lav chance for en gammel. 3D er tilladt, men kun få gange (se øverst). (Erstatter "2,5D/3D altid" fra 12-09 og "3D kun når brugeren beder om det".)
- **2026-12-23:** Vandmærke: RAPFRADK til danske sange, MUSICFRAMES til engelske. (Erstatter "RAPFRADK altid" og "MUSICFRAMES altid".)
- **2026-12-23:** Altid loop i billede og lyd ("AND REMEMBER MAKING IT LOOP"). Outro på engelsk, når sangen er engelsk.
- **2026-12-21:** Gambling-ord censureres på skærmen (L*TTO), fordi TikTok fjerner dem. Rapperen (foto/musikvideo) kun i nogle edits. Ikke samme medie to gange i træk.
- **2026-12-20:** Ægte ting frem for symboler: sedler, regninger, butikslogoer og produkter skal ligne de rigtige.
- **2026-12-18:** Våben, piller og lignende vises bogstaveligt, når teksten siger det: stiliseret, intet blod på mennesker, aldrig i hånden på en rigtig kunstner. (Erstatter "tegnes aldrig" i de ældre skills; 12-10: "alkohol, stoffer og våben må gerne vises".)
- **2026-12-16:** En NOTE i starten: sort, afrundet label med hvid fed tekst (y ≈ 0,645 af højden), toner ind 0,2–0,6 s og ud 3,6–4,1 s. Fx "POV: …" eller "<kunstner>s mest undervurderede sang?". På sangens sprog.
- **2026-12-10:** Ingen SFX, kun sangen. Produkter i teksten (Capri-Sun …) skal kunne genkendes som DET produkt og animeres på ordet.
- **2026-12-09:** Scenen fylder hele skærmen, aldrig et lille billede i en ramme. Mange forskellige overgange, meget kamera, og det hele i takt med musikken. Aldrig samme overgang to gange i træk; dyk gerne IND i en ting til næste scene.
- **Rapperen som karakter:** søg "<navn> rapper", så det er den rigtige. Gør ham til en figur i stilens medie. Eget univers og egen figur, ikke referencens foto klistret ind.
- **Arbejdsform:** kør hele vejen uden at spørge undervejs. "Continental", "Co" og "Continue" betyder fortsæt. Kort og konkret på dansk.
- **Længde:** brugeren skriver fx "55 sec". Kan hele teksten ikke være der, så vælg det stærkeste udsnit, sig hvilket, og hvad der er udeladt.
- **Klokkeslæt:** giv dansk tid, regn 30 minutter til sidste kontrol, og send en hel video, så snart den findes.

## Det virker (genbrug)

- **Find et ord, der betyder mange ting.** "Kort" er samlekort, taletidskort, boardingkort, landkort, rødt kort og 15 andre. Så skriver scenerne sig selv, hver linje får sin egen vittighed, og alt hører stadig til samme verden (Alt er kort, §AN, `kold-sport/kode/`).
- **Kort-motoren** (`kold-sport/kode/kort.py`): tegn et kort i skia, og læg det på en flade set oppefra med papirkant, slid, glans, folie og kontaktskygge. Ligner et foto, kræver ingen 3D og tager 1–3 s pr. billede pr. proces. Et kort, der *smækkes ned på ordet* (0,20 s fald, lille hop, støv), er en ord-hændelse, der virker til alt.
- **Små "rigtige" tekster er halvdelen af humoren:** "TIL FOLK MED MEGET AT SIGE", "ER DU SIKKER?", "FØRER: FOR HURTIG". Skriv mindst én på hver ting.
- **Rapperens covers i høj opløsning:** Deezers åbne API har alle covers (op til 1200 px, stabilt). iTunes giver op til 3000 px, når `100x100bb` i billedadressen skiftes til `3000x3000bb`, men svarer nogle gange 403. Se `kold-sport/kode/hent.py`. Klip ud med BiRefNet, gør det sort-hvidt, og fjern coverets påtrykte tekst (`kold-sport/kode/rens.py`), ellers står der titel og label på trøjen.
- **Hvid tekst over noget hvidt:** læg et mørkt felt, der hører til scenen, bag teksten (et motorvejsskilt, en kortbagside), i stedet for en skygge.
- **Render i 12 bidder med en kø på 4** (`xargs -P4`) i stedet for 4 faste dele: tunge scener holder ikke resten op, og en rettelse koster kun en bid.
- **Ægte ting som plader pr. lysgruppe** (Vaskekælderen, §AL, `vender-i-morgen/kode/`): render hver indstilling som ÉT stillbillede pr. lyskilde i hvidt lys, og læg dem sammen med valgfri farve pr. billede. Så koster nat → morgen, blink i takt og alle tekstrettelser ingen ny render. Hele 55 sekunder færdiggøres på ca. 7 minutter. Klart den hurtigste vej til noget, der ligner fotos. Tekst sættes på tingene med homografi og på stof med et UV-pas.
- **Se hele filmen på kontaktark, FØR den rigtige render** (`samlet.py ark`), og se derefter 3 billeder på hver side af hvert klip (`klip.py`). Næsten alle fejl sad i klippene: dobbelte kanter, hop, og den samme overgang to gange i træk.
- **Én idé, der betyder to ting:** ordet "verden" var en tromle med en jordklode, så hvert omkvæd kunne vise det samme på en ny måde (kloden, en væg af maskiner, et øje, ordene på lågens ring). Led efter den ting, der kan være titlen på flere måder.
- **Sæbeskum, tårer og dråber** ser først ægte ud, når de er små kupler med lys kant, glans og brydning, i mange størrelser. Flade pletter ligner puds, og tynde streger ligner ridser.
- **Slør uden striber:** læg zoom- og drejeslør på i to omgange (grovt, så fint) med helt jævne prøver uden dobbelte endepunkter.
- **Ægte 3D uden GPU:** `bpy` + Cycles på 4 kerner klarer 720×1280 ved 5 samples med OIDN på ca. 12 s pr. frame i alt (tre renders samtidig). 55 s video tog ca. 3,5 times render. Hele pipelinen (figurer med stof, aske, røg, 3D-nøgleord, kamera, finish) ligger i `gips-og-guld-lyric-stil/template/`.
- **Render kun hver anden frame:** resten beregnes præcist fra dybde + kamera (`warp.py`, ca. 1 s pr. frame). Figurerne står på toere og kameraet på enere, så det ligner stop-motion. Kun piskesmæld og hårde hændelser renderes rigtigt (`vaelg.py`).
- **Sømløst loop** (målt på King Von v2: springet sidste→første er lige så lille som mellem to almindelige naboer):
  1. Mål tempoet med `scripts/loop/tempo.py`. Beat-trackeren sagde 161,0 bpm, men sangen er præcis 160,00, og det er nok til, at loopet kommer skævt.
  2. Vælg en længde, der er et helt antal takter (55,5 s = 148 slag), så lilletrommen fortsætter i takt.
  3. Slut lyden med det stykke musik, der ligger lige FØR klippets start i sangen (skift på et trommeslag). Så er overgangen en ægte del af sangen.
  4. Lad kameraet rejse tilbage til billede 0 på ca. 1 s, med samme lys, blænde og kamera-uro som i starten, og brems ned, så farten passer. Ting, der er sket (tårer, revner), spoles baglæns i dykket.
  5. `scripts/loop/loopmux.py` lægger lyden på uden AAC-hul. `looptjek.py` måler resultatet. `blink.py` finder korte blink i billedet.
- **Vandmærke på både lys og mørk bund:** creme på mørkt og blæk på lyst, valgt pixel for pixel ud fra sløret lysstyrke, 66 % synligt, blød skygge og tynde billedramme-hjørner (`maerke()` i `gips-og-guld-lyric-stil/template/outro.py`). Det må ikke tone ind i billede 0, for så ses loopet.
- **Læg teksten på stills, før der renderes** (`STILL=1 comp.py stills …`). Så opdages det i tide, når et ord dækker et ansigt.
- **Planlæg et tomt tekstfelt i hver indstilling** (y 0,08–0,30), og flyt kameraet i stedet for teksten.
- **Lys-dramaturgi:** lad lyset skifte præcis på downbeats (mørklægning, vinduer der tænder, spot). Det giver flere "wow" end nye scener.
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Automatisk blink-kontrol:** sammenlign hver frame med gennemsnittet af dens to naboer, og se kun på de 20 værste (`blink.py` i `gips-og-guld-lyric-stil/template/`). Den fandt på 15 sekunder de fejl, som kontaktarkene ikke viste.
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
- **Én verden i Remotion/SVG:** `templates/remotion-enverden/` (kamera med log-zoom, `lockTo` til objekter der bevæger sig, smear + dybdeskarphed med skarpt fokus-lag ovenpå, indlejret `<svg>` som vindue ind til et andet rum). Én stor SVG-verden (~6000 enheder) holder til zoom 0,55–18 uden at falde fra hinanden.
- **Fortælling i en telefon:** låseskærm med notifikationer, der tikker ind på ordene, signal-bjælker der falder, "Ingen forbindelse", batteri 1 % → skærmen dør på det afbrudte ord. Brugeren kan læse historien uden teksten.
- **Ordtider med manuelle ankre** (`scripts/ord/ankre.py` + `probe.py`), når DP-alignment fejler; hold stil/nøgleord/italic pr. linje i samme liste og generér både `timing.ts` og en navngivet hændelsestabel (`TL.offline`).
- Render i bidder (`lyrik-videos-dk/template/remotion-fin/render-chunks.sh`, ~420 frames, frisk browser pr. bid) og film-look i ffmpeg bagefter (bloom, halation, korn, løftet sort).
- **Lab-komposition** (ét felt centreret, props `{panel, t0, z}`) til at bygge og tjekke scener enkeltvis; hele videoens kontaktark (36 stills) tager kun ~30 s med `stills.mjs` fra én bundle.
- **Vers med tæt rap:** automatisk DP-alignment presser verset sammen. Lås linjestarter fra 0,8 s-scannet, afkod 1,8 s-vinduer pr. linje, og ret ordene med `scripts/ord/strip.py` (hvæs/stemme-strimler).
- **Udsnit til en ønsket længde:** vælg et udsnit, der slutter lige før hooket gentages, og lad det næste hook spille under outroen → videoen looper tilbage til starten.
- **Postfx på stills først:** `scripts/postfx-glas.sh still.png - ud.png` viser look'et på 3 stills, før hele videoen kodes.
- **Lys-stile i Remotion:** `templates/remotion-lys/` (Trail/ribbon i perspektiv, StarTrails, Halo, Bokeh, Street3D, parametrisk silhuet med rim light, søger-HUD + iris, lyspen-tekst, postfx). Én stil-motor = hurtigt til 25 scener.
- **Vokal + præcis sync:** `scripts/ord/separate.py` (spleeter via sherpa-onnx, ingen tensorflow) → Whisper-verifikation på vokalen → `scripts/ord/snap.py` (onset-snap ±0,12 s). Hook 2 låses til hook 1 med `snap.py --repeat` (Småting: 9,605 s, korrelation 0,96).
- **55 s ud af en længere sang:** vælg vers + hele hooket ×2 som ét sammenhængende stykke, læg outroen over starten af næste vers, og fade lyden ud over de sidste ~2,5 s.
- **Autotune/rap-vokal:** isolér vokalen (spleeter via sherpa-onnx) → scan.json → `scripts/ord/spekt.py` (spektrogram-strimler med beat-grid, scan-tekst og dine ordtider ovenpå) → skriv `words_manual.txt` i hånden → `scripts/ord/manual2ts.py` → `timing.ts` med `at(linje, ord)`. Regel: onset ≈ starten af det SIDSTE scan-vindue, hvis tekst begynder med ordet, justeret til nærmeste onset/1/8-grid.
- **2,5D-motor:** `templates/remotion-25d/` (keyframe-kamera med log-zoom + håndholdt drift, parallakse-lag, lyskegle, støv, sne, røg, gnister, tekstur-mønstre, film-look). Ét gennemgående "helte-objekt" (støvlen), der får nye egenskaber pr. linje (dryp → vinger → øjne/smil → overrasket), binder 13 scener sammen.
- Nøgleord som "brændemærke" i en læderlap (glød der køler af + røg) passer til håndværks-universer; samme brænding genbrugt på titlen i outroen.
- **Gravure-motoren** (`templates/remotion-gravure/`): S-kanal = tone/vinkel/mønster → kobberstik pr. pixel; `lighter`/`screen rgb(k,0,0)` lysner, `multiply rgb(k,255,255)` mørkner uden at ødelægge vinkel/mønster. Guldfolie = alt der lyser; rødt = stempler/serienumre.
- **Fuld skærm fra en vignet-verden:** én `BASE`-matrix (skala 1,12) for alle scene-lag + baggrunde fyldt til (−500,−400)…(1580,2300), så beat-ryst og kamera aldrig viser kanten.
- **Overgange som funktioner af (A-billede, B-billede, p):** render begge scener i hver sin buffer i overgangsvinduet (−0,2 s/+0,22 s om scenestart, snappet til nærmeste beat). 3D (terning/kortflip/vip) = billedet tegnet i 90 lodrette (120 vandrette) strimler med perspektiv f/(f+z) – hurtigt, ingen WebGL.
- **Beat-kamera:** zoom +1,2 % pr. beat, +1,6 % og 5 px ryst pr. downbeat, +5 % / 18 px / lille rul på nøgleord; dobbelt så meget i hooket. RGB-split kun ved hit > 0,3 og ≤ 9 px, ellers bliver teksten grumset.
- **Airbrush-skyer:** `scripts/skyer.py` (shaded puffs). Ét sæt PNG'er + `Cloud`-komponent med bund-midte-placering giver hurtigt dybe sky-landskaber.
- **Bogstavelige objekter i SVG** (pengesedler, nøgle, hånd, øje, ishjerte, flamme, sidespejl, Fyn-kort fra lon/lat med Catmull-Rom-kyst) bygget som små komponenter med egen gradient + rim light holder stilen ens på tværs af 20 scener.
- **Outro-greb der virker:** sidste billede er et tryk på ryggen af en trøje (titel + kunstner står i trykket), kameraet trækker ud, LIKE/FØLG/SKRIV under.
- Byg 3 scener ad gangen og se et kontaktark efter hvert hold: hurtigere end én ad gangen og fanger stadig fejlene.
- Remotion-render af 56 s med tunge SVG-filtre: ~6 min med `--concurrency=4`; ffmpeg-film-look (`postfx.sh`: bloom + halation + korn + vignet) ~4 min. Farv halationen efter stilens palet (pink til airbrush, varm orange til nat-realisme).
- Slå ord op pr. linje (`atL(ord, linje)` / `wt(linje, ord)`) – aldrig "n-te forekomst". Normalisér opslagsordet (apostrof, komma) på begge sider.
- **Malet look:** `templates/remotion-oliemaleri/` (glat base → penselstrøg der følger kanterne, koger hver 3. frame, impasto-relief; skarpt `top`-lag til regn/glød; penselstrøgs-wipes). ~0,8 s/frame/tråd.
- **Lydhale:** når outroen ville ramme næste afsnits vokal → `scripts/hale_instrumental.py` (original mix til sidste ord, crossfade til instrumental-stem, fade ud). Brug `song_cut.wav` i Remotion uden `trimBefore`.
- **Ord-hændelser der virker:** én konkret ting pr. nøgleord på præcis ordtiden (kagestykket glider ud på "kagen", glasur hældes på "glasur", pærer tænder på "ansigt", "2"-flag popper på "to", startlys bliver røde på "ræs", en løber stikker af på "tyvestart").
- **Canvas-motor i Remotion** (`templates/canvas-motor/`): ét `renderAt(ctx, t)` bruges både af `dev.html` (Playwright-stills på sekunder) og af en Remotion-komposition (canvas tegnet i `useLayoutEffect`). Hurtig iteration + rigtig Remotion-render med lyd.
- **Graveret portræt af et foto:** `scripts/engrave.py` (bølgende linjer + krydsskravering + prikker) → PNG med alpha, der kan farves om i canvas. Virker til alle "tryk"-stile (sedler, frimærker, aktier, avis-stik).
- **Tekst-glød bag captions** (blød radial papirfarve, alpha ~0,9 i midten) gør teksten læselig over travle baggrunde uden en hård boks.
- **Skjult lag = wow:** samme objekt vist to gange med et nyt "lys" (UV-lampe, modlys, varmekamera) giver hook 3 en ny oplevelse uden nye scener.
- Hook gentaget: genbrug hook-markup og hændelser ved at forskyde tiden (`tl = t - forskel`), men vis den i et nyt lys/udsnit.
- **CSS-3D i Remotion** (perspektiv + preserve-3d + translateZ-lag) giver ægte dybde uden WebGL og renderer hurtigt (~0,5 s/frame). Gravure-filteret virker pr. lag (unikke filter-id'er pr. lag!).
- **Gravure-filter** (`templates/gravure/Engrave.tsx` + `screens.py`): tegn alt i gråtoner (gradienter = skygger) → SVG-filter laver bølgede kobberstik-linjer + krydsskravering i én blækfarve. Virker også på et udklippet pressefoto (rembg → gråtone + CLAHE → `<image>` i den filtrerede gruppe).
- **Kunstnerfoto via WebSearch → kunstnerens Viberate-side → `og:image`** (curl af én side) virkede, da octen gav 403 og billedsøgning-scraping blev blokeret.
- **Vokal-energistrip** når Whisper hallucinerer ("Hvad er det?", "Danske tekster af …") i hurtig rap: spleeter-vokal (sherpa-onnx `OfflineSourceSeparation`, `sherpa-onnx-spleeter-2stems-fp16`) → én tekstlinje pr. sekund med ` .:-=+*#%@` for RMS → pauser ses tydeligt; placér linjerne efter takt (1 linje ≈ 4 beats) + 3,5 s-vinduer (det vindue der STARTER med linjens første ord).

## Fælder (er sket – undgå)

- **To ordblokke, der deler tid, må ikke stå samme sted.** Lægger sangeren næste linje oven i den forrige (fx "stop'" og "selvom"), så sæt den nye linje under den gamle, og lad den stå tændt, når den nye blok kommer.
- **Ting, der flyver forbi eller bag om kameraet, dækker hele billedet i 1–2 billeder** (gråt eller hvidt blink). Regn dybden ud for ALLE hjørner: ton ud under ca. 0,55 m, og tegn slet ikke under 0,3 m. At gøre dem mørke er ikke nok.
- **Blink ses ikke på et kontaktark med 0,1–0,5 s mellem billederne.** Kør `python3 .claude/skills/lyric-video-ultimate/scripts/loop/blink.py film.mp4`: den finder 1–4 billeder, der afviger fra både før og efter. Regelmæssige mønstre i fart (sæderækker, striber) kan give falsk alarm; se de fundne steder igennem.
- **Hurtige støvkorn bliver til prikkede striber**, når slør laves med et fast antal prøver. Lad antallet følge farten: afstand / (0,8 × radius).
- **Bogstaver står dobbelt i hurtig bevægelse**, når sløret er få kopier oven i hinanden. Regn bevægelsen i forhold til KAMERAET (følger det med, er der intet slør), og fyld mellemrummet mellem kopierne ud med et kort stregslør i bevægelsens retning (`_linje` i `kold-sport/kode/kort.py`).
- **Se hver bid i stor størrelse, mens resten renderer.** Småting ses ikke på arket: skilte, der dækker hinanden på et kort, tekst, der stikker ud af sin ramme, når tallet får to cifre, ting på hovedet, noget skåret af i kanten. Ret dem som små lapper (`kold-sport/kode/lap.sh` renderer et stykke, `scripts/loop/lapper.py` samler billednøjagtigt) i stedet for at rendere hele bidder om.
- **`from modul import *` tager ikke navne med `_` med.** Importér dem ved navn.
- **Stopper du et script, kører dets ffmpeg videre** og skriver i den samme fil som den næste. Tjek med `ps -eo pid,etimes,args | grep ffmpeg`, stop dem ved id, og skriv altid til en midlertidig fil, der omdøbes til sidst (`lapper.py` gør det).
- **Ting, der vender hurtigere end ca. 3 billeder pr. gang** (sider i en bladrebog, splitflap), flimrer. Regn 10-14 tidspunkter pr. billede og tag gennemsnittet, og lad de vendte sider blive liggende, så baggrunden er rolig.
- **`while pgrep -f "script.py"`** finder sin egen kommandolinje og venter for evigt. Vent på en linje i en logfil i stedet.
- **Blender løber tør for hukommelse** med flere stofting med SUBSURF + SOLIDIFY (11 GB for seks trøjer). Bag modifierne ned i nettet først (`bag_fast()`), så fylder de 1,2 GB.
- **Bøjler stikker gennem skuldrene:** læg bøjlens arme bag om trøjen, og vis kun midterstykket i halsen.
- **Krydsfade mellem få render-billeder giver spøgelser:** lav mellembillederne med optisk flow, og sluk rumlyset i det område, der åbner sig.
- **Kommer ting op én ad gangen, skal deres skygge følge med** (maske med både ting og skygge), ellers hænger skyggerne der før tingen.
- **Kameraet og pladen hører sammen:** ændres udsnittet i 3D, skal pladen renderes om, før 2D-kameraet bedømmes.
- Bevægelse på toere + motion blur giver halvgennemsigtige figurer, hvis springet ligger inde i lukkertiden: læg nøglen en halv frame før.
- Guld-script oven på guldrevner forsvinder: skift småordene til creme, og mørkn bunden bag teksten.
- Pytter og blanke flader spejler studielyset som hvide krimskrams under teksten: gør fladen mat dér, hvor teksten står.
- Baggrundsjob, som værktøjet selv holder øje med, dør, hvis de pauses (SIGSTOP). Start lange renders løsrevet, og vent på en `.done`-fil.
- **Nærbilleder skal ses i 1:1, FØR den lange render starter.** Kontaktarket skjulte en takket halskant, et ansigt ude af fokus og sting ved siden af munden, så 45 billeder måtte renderes om. Tjek hals, mund, hænder og øjne, og sammenlign kameraets fokusafstand med dybden dér, hvor ansigtet er.
- Skriver brugeren "hvornår er den færdig?", så giv et klokkeslæt i dansk tid (serveren går i UTC), og ret det selv, hvis det skrider. Send et smugkig, så snart et sammenhængende stykke er klar.
- **Sæt 30 minutter af til sidste kontrol, når du giver et klokkeslæt.** King Von-videoen blev lovet til kl. 3.15 og kom 3.36, fordi kontrollen fandt knækkede gitterstænger i mellembillederne, takkede kanter lige før droppet og en hvid stribe i sidste sekund.
- **Et filter, der fjerner støv, fjerner også tynde ting** (stænger, ledninger, tråde). Fjern kun små, løse pletter, og se altid på en scene med gitter eller ledninger bagefter.
- Test altid med friske stills. Gamle stills i samme mappe fik mig næsten til at rette et kamera, der allerede var rettet.
- **Mp3-filer kan være ødelagt indeni** (sket 2026-12-23): 10–60 ms støj med toppe op til fem gange fuldt udslag. Kør `scripts/loop/lydtjek.py SANG start slut` på udsnittet, FØR lyden bruges. Den viser stederne, og `vender-i-morgen/lyd/reparer.py` har de tre måder at reparere på: dæmp kun det ødelagte sidesignal, brug den raske kanal, eller genskab hullet ud fra lyden før og efter.
- **Filmkorn gør filen stor:** crf 17 gav 166 MB for 55 s, og GitHub tager højst 100 MB pr. fil. Styr bitraten i stedet (11,6 Mbit/s = 80 MB), og kod i baggrunden.
- **AAC giver et klik ved loopet:** pakkerne fyldes op med stilhed i kanterne (her 19 ms). Brug `loopmux.py` i stedet for en almindelig `-c:a aac`.
- Lange engelske rækker rammer let det lyse fortov eller kanten. Mål rækkens bredde, og hold hele linjen på den mørke flade.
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
- `align.py` satte "Yeh" 25 s for sent, fordi gentaget fyld ("Hvad er det?") dominerede scanningen → manuelle ankre.
- Hvidt blink på "offline/slukket" over lyse flader gav et gråt, udvasket billede → brug et mørke-dyk.
- Et nærbillede (zoom 12) af noget på en båd, der krænger, gled ind under teksten → lås kameraet til båden.
- Lyse materialer i måneskin (sejl, skrog) gjorde hele billedet gråt, når de fyldte billedet → midt-grå/blå.
- Regex til ord-opslag skal tillade tankestreg (`jeg–`), ellers KeyError.
- **Lang Remotion-render med tung SVG (mange mønstre/felter) dør med "Page crashed"** (Chrome-fanen OOM ~3 GB efter ~1200 frames). Render i bidder på ~420 frames med frisk browser pr. bid og `ffmpeg -f concat -c copy` (se `gilli-kaerlighed/post/render-chunks.sh`). Bidder er også hurtigere end én lang render.
- Ordopslag med normaliseret ord: `wt(linje, "speed")`, ikke `"speed'"` (apostrof/tegnsætning strippes) – ellers kaster opslaget.
- Farve-`mix` mellem komplementærfarver (blå→amber) bliver gråt midtvejs → krydsfade lag i stedet.
- Tekstur-billede strakt over store felter ligner tåge → mønster i fast verdensskala.
- **Et skill brugeren nævner, men som ikke er indlæst, kan ligge på en anden gren.** "lyrik-videos-dk" og "stil-overgange" lå kun på `claude/cool-allen-vh9yns` (`.claude/skills/`). Søg ALTID i alle remote-grene før du siger, at det ikke findes: `for b in $(git branch -r); do git ls-tree -r --name-only $b | grep -i <navn>; done`. Kopiér til `~/.claude/skills/<navn>` (bliver indlæst med det samme) og til `.claude/skills/` på arbejdsgrenen.
- Wikimedia/Openverse giver ofte 429 (delt IP) og Octen 403 – stol ikke på billedsøgning; tegn selv eller brug brugerens egne billeder.
- Kamera-hjælpere skal give ABSOLUTTE koordinater; en `handheld()` der gav offsets, flyttede hele scener ud af billedet.
- Lysstriber tæt på kameraet bliver kæmpe flader → begræns bredden og start dem ≥1,5 enheder foran kameraet.
- Store glødende halos med hvid kerne ligner grå skiver; kerne kun på små lys og solen.
- Fødder/hænder set oppefra ligner klatter (sko på pedal = "dumpling"). Vis handlinger i profil, med benet der kommer fra kroppen.
- Postfx med fuld bloom vasker hvide flader og tekst ud i stile, der allerede gløder → `templates/remotion-lys/postfx.sh` (tærskel 0,7, opacitet 0,3/0,4, gamma 1,0). Den kan også tage en ny lydfil som 3. argument (blødere fade).
- Korn gør den færdige MP4 ~100 MB (55 s): commit den ikke; send den med SendUserFile.
- Origami/fugle i lysstreg: fire spidser op = krone. Lad vingerne overlappe og hælde samme vej, hals og hale i fladere vinkel, og fyld fladerne svagt.
- DP-alignment (align.py) og automatisk "fuzzy" ordmatch fejler på autotune-vokal (sekunders drift) → tim manuelt med spekt.py.
- Personer/ben i forgrunden dækker skilte bag dem: ton benene ud opad (mask med gradient), og hold vigtige skilte over hovedhøjde.
- Flere ens rekvisitter (to hamre) i samme billede forvirrer – fjern sættets standard-rekvisit, når scenen animerer sin egen.
- SVG-vinkler: rotate(+) drejer med uret; en vinge der peger mod venstre (−x) skal have POSITIV vinkel for at løftes. Tjek "åben/løftet" i en still.
- Remotion-render af 1650 frames med mange blur-filtre: ca. 15–20 min på 4 kerner (`--concurrency=4`); start den i baggrunden og lav §8 imens.
- Tekst oven på mørke scener forsvinder, hvis mørket ligger i O-laget (konturlaget over teksten-knockouten): tegn store mørke flader (kikkertsigte, nat) i tone-laget S, så papir-knockouten kan rydde dem.
- Effekter, der var tegnet til vinduet (negativ-tryk, sigte-maske, lyskegler til y=1720), skal udvides til hele skærmen – søg efter faste koordinater (`WIN`, 640, 1708, 1720) efter en layout-ændring.
- `--concurrency` må ikke være højere end antal kerner (4 her) – ellers fejler Remotion straks.
- Autotunede hooks transskriberes dårligt: sæt tiderne fra beat-grid + stemme-onsets (vokal-stem via Spleeter) og verificér med dekodning af [t−0,03, t+0,7] (hører den forrige ord, er tiden for tidlig).
- Uklare ord i teksten ("[?]") gættes ud fra lyden og NÆVNES i leveringen (Enzym: "stablet").
- SVG-fælder (filter i scale, camT-centrum, boble-fontens "5", hænder): se `scene-haandvaerk.md`.
- Whisper (dansk) hører engelske ord i en dansk sang forkert ("Outside" → "Altså") og hallucinerer i hooks → find linjestarter fra vokal-fraser (energi i `vocals.wav`) og lås dem manuelt; brug Whisper kun til at verificere.
- 3D-props placeret for langt ude i siden havner uden for 9:16-billedet (startlys, gadeur). Tjek `pj.pt()`-x mellem 80 og 1000, før du bygger detaljer på dem.
- Lemmer som tynde streger ligner tændstikmænd. Silhuet-figurer i action: lemmer ≥ 1/6 af længden i bredde, puffer-krop ≥ 70 % af skulderbredden, hætte og hvide sneaker-såler.
- Emoji (♥ ✓ 💬) og "×" findes ikke i headless Chrome/Anton → SVG-ikoner og "&".
- To fly/objekter, der krydser samme himmelstykke samtidig, ser ud som en fejl: læg dem i hver sin tid eller højde.
- Octen-billedsøgning gav 403 igen (2026-12-09): gå direkte til YouTube-thumbnails (`i.ytimg.com/vi/<id>/maxresdefault.jpg`) og tidligere projekters assets.
- Remotion-render: brug `--browser-executable=/opt/pw-browsers/chromium_headless_shell --gl=swangle`, og sæt `--timeout=600000`, når init bygger store canvas (standard 30 s timer ud i hver fane). `continueRender` først EFTER første tegnede billede.
- Whisper-scan af ~55 s med 2 processer tager ~25 min – start den først, og byg stil/karakterer imens.
- En "tegnet person" af få primitiver ligner en klump: byg den af skraverede flader (ben, sko, krop, arme, hænder, hætte) med lys fra én side.
- Stempler/overlays må ikke dække titlen i outroen; læg dem på kanten af banderolen/objektet.
- Kamera-udsnit, der lægger en stor overskrift fra scenen bag tekstzonen (y≈200–560), gør teksten ulæselig: flyt kameraet, så overskriften er uden for zonen, eller dæmp den.
- Lange streger (flænger, ruter) uden clip/fade kan løbe ind i senere scener på samme flade – fade dem ud ved næste station.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver). På et foto: inpaint logoet væk (cv2.inpaint) før brug.
- Rigtig person + stof-linje ("Kokain … Carties"): vis IKKE kunstneren i den scene – vis genstanden alene (brillerne i et smykkeskrin).
- Scene i et lille vindue/en ramme = afvist af brugeren. Altid fuldskærm.

## Lavede videoer på denne gren

- 2026-12-23: Benny Jamz - Kold Sport · Alt er kort (samlekort på sort is, tegnet i skia + covers som udklip, ingen 3D, 24 scener, 55,23 s = 26 takter ved 113 BPM, looper). Projekt: `kold-sport/`.
- 2026-12-23: Dangho, Doller - Vender i Morgen · Vaskekælderen (ægte ting som plader fra Blender/Cycles, 29 scener, 55,23 s, sangen 1:20–2:15, looper). Projekt: `vender-i-morgen/`.
- 2026-12-22: Ukendt Kunstner - Langt væk · Neonlys-film (3D, 54,5 s). Projekt: `langt-vaek/`.

## Lavede videoer på andre grene

- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: King Von, Lil Durk - From The Hood · Gips & Guld (ægte 3D i Blender/Cycles, v2: 55,5 s med loop, vandmærke og engelsk outro, sangen 1:36–2:31). Projekt: `videoer/king-von-from-the-hood/`, stil-skill: `gips-og-guld-lyric-stil`.
- 2026-12: NorthSideBenji - Left Hollywood · Den levende seddel (canvas graverings-motor, pengeseddel/intaglio, 17 scener, 57,4 s = 21 takter, looper: finalen lander i åbningens hele seddel; brugeren bad om 55 s, men verset fra "I'll use you as a focal point" til "But for now" fylder alene 54,7 s, så det blev 21 takter – sig det og tilbyd 55 s-version). Projekt: `benji-left-hollywood/` i repoet.
- 2026-12: King Von - Don't Want to Be Me · Natkridt (canvas kridt-motor, fortovskridt på våd asfalt, én karré + 18 stationer, 55,08 s = 28 takter, looper: kameraet kører én gang rundt om karréen og lander i åbningens kridt-portræt). Brugeren bad om 55 s: hook 2 + hele verset til "bad news, huh?" = 28 takter = 55,08 s. Projekt: `kingvon-dont-want-to-be-me/` i repoet.
- 2026-12: Pop Smoke - Got It On Me · Rosevinduet (canvas glas-motor, blyindfattet farveglas, 2 lancetter med 25 medaljoner + rosevindue, 53,925 s = 20 takter = hook 1 + vers 1, looper: kameraet stiger én periode op ad vinduet til næste rose, og hook 2 starter lige efter med samme lyd). Brugeren bad om 55 s; 53,9 s er det naturlige loop – tilbød 55 s-version. Projekt: `popsmoke-got-it-on-me/` i repoet.
- 2026-12: Ukendt Kunstner - Uden Dig · Solkopien (canvas cyanotypi-motor, solkopier på et valnøddebord i eftermiddagssol, 16 stationer + rekvisitter, 55,958 s = 19 takter = intro-takt + vers 1 til hookens "uden dig?", looper: kameraet kører én periode ned ad bordet og lander i åbningens portræt; "Hva' sku' jeg gøre uden solskin?" følger lige efter i sangen). Brugeren bad om 55 s; 55,96 s er 19 hele takter. Hans Philip som tonet cyanotypi-portræt (Deezer-foto), note "Send den til den, du ikk' ku' undvære". Projekt: `ukendtkunstner-uden-dig/` i repoet.
- 2026-12: Ndotz - Embrace It · Blik-jackpotten (canvas blik-motor, litograferet blik-spilleautomat med 12 paneler på et hjul, 54,259 s = 26 takter à 2,0869 s = intro-takt + hook + vers til "Only you, and me", looper: hjulet lander på jackpot-plakaten igen, og "Homebody" følger lige efter i sangen). Brugeren bad om 55 s; 54,26 s er 26 hele takter. Ndotz er halvtone-tryk på en blikplakat (Deezer-foto), note "POV: this hook lives in your head". Projekt: `ndotz-embrace-it/` i repoet.
- 2026-12: Ndotz - Embrace It (edit v2) · Voksprintet (canvas stof-motor, afrikansk voksprint, 14 stykker stof + portræt-stof, samme timing og lyd som v1 = 54,259 s, looper: sidste stof kastes ind som portræt-stoffet, farverne vaskes tilbage til voks, og banneret går fra EMBRACE IT tilbage til NDOTZ). Brugeren skrev bare "New style" → tilstanden "ny stil, samme timing". Note "POV: she bad and you like this". Projekt: `ndotz-embrace-it-v2/` i repoet.
- 2026-12: Dave & Tems - Raindance · Det gyldne regnmaleri (canvas maler-motor, olie-impasto, 15 scener, 55,8 s = 33 takter, looper: finalen ender i åbningens cover-himmel; vers 1 + Tems' pre-hook, outro oven på de sidste to linjer). Projekt: `dave-raindance/` i repoet.
- 2026-12-10: D1ma - Offline · Natsejlads (Remotion/SVG, én tagning rundt om en sejlbåd i måneskin, 55 s præcis). Projekt: `d1ma-offline/` i repoet.
- 2026-12: Gilli, Atypisk, Kesi - Kærlighed · Kirkevinduet (Remotion, glasmosaik, én verden + kamera-rejse, 55 s). Projekt: `gilli-kaerlighed/` (repo `oy1111/---`). v2 = samme video med lyrik-videos-dk-finish (bob/weave/drift, drop-shake, ord-slam, exit, støv, løftet sort, SFX, KESI-skilt).
- 2026-12: Mas - Småting · Lang lukketid (Remotion, lang-eksponerings-natfoto gennem en søger, 25 scener, præcis 55 s = vers 1 + hook ×2; Måne-intro udeladt). Projekt: `mas-smaating/`.
- 2026-12: Chrome!, Skomager - Timberlands · Skomagerens Nat (Remotion, malet 2,5D-SVG, 13 scener, 55 s = omkvæd + vers 1). Projekt: `timberlands/` i repo `---`.
- 2026-12: Gilli, Kimbo - Bagmand · Vandmærket (Remotion, pixel-kobberstik, 20 fuldskærms-scener, 55 s). Projekt: `gilli-bagmand/`. Motor gemt som `templates/remotion-gravure/`.
- 2026-12: Lamin - Enzym · AIRBRUSH-TRØJEN (Remotion/SVG, 90'er-airbrush på sort bomuld, 20 scener, 56,3 s; ønsket var 55 s, men sidste linje + outro kræver 56,3). Projekt: `lamin-enzym/` i repoet.
- 2026-12: Benny Jamz, Noah Carter - Outside · Oliemaleriet / Impasto-hjørnet (Remotion + canvas-penselstrøgsmotor, 21 scener, 59 s; bedt om 55 s). Projekt: `outside-benny-jamz/`.
- 2026-12-09: Benny Jamz, Gilli - Chicagenhagen · Graveret Seddel (Remotion + canvas-motor, 55 s, hook → vers 1 → hook). Projekt: `chicagenhagen/` (repo-rod).
- 2026-12: Larry - 16 (v2) · Seddel-gravure i 3D-lag med 6 overgangstyper (portal/flip/curl/strips/stamp/dolly). Composition `LarryV2`.
- 2026-12: Larry - 16 · Seddel-gravure (Remotion, kobberstik-filter, 23 scener, 55 s, fuldskærm). Projekt: `larry-16/`.
