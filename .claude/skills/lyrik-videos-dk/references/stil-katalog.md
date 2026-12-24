# Stil-katalog: alle 37 referencer, 21 stilfamilier

Brugerens referencer er V1–V5 og N01–N32 (N28 er en dublet af N15). De er edits fra andre skabere. Vi kopierer **grammatikken**: look, bevægelse, overgange, tekstsystem. Vi kopierer aldrig deres figurer, fotos, watermarks, handles (MusikFraFloor, @404musikdk) eller TikTok-slutskærme.

Hver familie herunder har:
- **Look**: palet, materiale, lys;
- **Tekst**: font, placering, hvordan ord kommer og går;
- **Bevægelse**: kamera, klip-rytme, stop-motion;
- **Signatur**: de scener og overgange, der gør stilen genkendelig;
- **Outro**;
- **Kode**: hvor der er en kørende skabelon i `template/`.

Fælles regler for alle familier står i bunden (§ Fælles grammatik).

---

## Hurtigt valg: hvilken familie passer til sangen?

| Sangens stemning | Familie |
|---|---|
| Gade, hårdt, fortælling, mange billeder | 1 Piktogram, 2 Noir-spotlight, 20 Grime-zine |
| Melankolsk, nat, ensomhed | 7 Navy streg, 8 Natkørsel, 13 Månegade, 5 404-nat |
| Kærlighed, varm, smuk | 6 Grøn ild, 5 404-nat, 18 Varm nat 2,5D |
| Sommer, glad, fest | 4 Filt-collage, 11 Graffiti |
| Nostalgi, "kan du huske" | 17 YouTube 2012, 14 Diskette/landkort, 15 Projektor |
| Penge, hustle, regninger | 19 Dugget glas, 1 Piktogram, 21 Bag muren |
| Hemmeligt, mistænkeligt, "de lytter" | 12 Krypteret chat, 19 Dugget glas |
| Rapperen selv i fokus (har klip/fotos af ham) | 10 VHS-studie, 21 Bag muren, 9 Neon-avatar, 20 Grime-zine |
| UK/drill/grime-lyd | 20 Grime-zine |
| Hele sangen som én bevægelse | 18 Én tagning, 8 Natkørsel, 13 Månegade |

---

## 1 · Piktogram / plakat-noir
**Referencer:** V1, N01, N03, N05, N16, N17 (mørk variant), N19, N22, N24, N29. Det er den vigtigste stil (11 af 37).
- **Look:** fotograferet creme-papir (#e9e1d2) med vignet og korn. Flade sorte silhuetter. Sekundære figurer er grå halftone/stipple, ikke flad grå. Én rød accent (#d4392b). Varianter:
  - N16 skifter baggrund pr. scene (creme / sort / rød / grå);
  - N17 går fra creme til koksgrå midtvejs;
  - N05 inverterer paletten anden gang omkvædet kommer.
- **Tekst:**
  - Anton-versaler øverst. Lange linjer står SMÅ (~70 px) og ophobes op til 3 linjer.
  - Nøgleordet lander STORT (~170 px) på egen linje, i rødt eller sort.
  - Småord ("på", "til", "ligesom") i Playfair italic.
  - Ord smækker ind med en grå skygge-dublet i 1–2 frames. Sunget linje bliver grå, blurrer og glider op.
  - Usungne ord er skjult (N01) eller svagt grå (N16).
- **Bevægelse:**
  - Ny scene hvert 1,3–2 s. Lange "byggende" scener er 3,7–5 s (N24, N29).
  - Objekter på 2'ere (15 fps), kamera-bob på hvert beat.
  - Biler kører ind og stopper med ease-out. Røde streger tegnes på (stroke-on). Figurer popper ind én ad gangen.
- **Signatur:**
  - gennemgående hovedperson (rød kasket);
  - revet split-screen (creme mod sort med rød flænge);
  - profilhoved med talebobler, spiral og dør;
  - barberblad der splitter skærmen sort/hvid (N19);
  - revet papirkant fra toppen som overgang;
  - kalender med røde ringe, ur ved siden af figuren, kort med rød rute;
  - søjlediagram af seddelbundter (N29);
  - fængselscelle → "FREE" i rødt.
- **Outro:** titel med ét rødt bogstav (MO**N**CLER-agtigt), kunstner spatieret, LIKE/FØLG/SKRIV med røde ikoner. N29 vender det om (knapper i midten, titel nederst).
- **Kode:** `piktogram-pro.html` (N24/N21-mål), `stil-kit-2.html` `segPik`, `stil-kit.html` `segPikto` (sko-tramp-wipe).

## 2 · Piktogram noir / spotlight
**Reference:** N21.
- **Look:** sort bund med en diagonal creme lyskegle som scene, gammel film (flimmer, ridser, gate weave) og røg.
- **Figurer:** høje figurer i trenchcoat og hat, med cast shadows.
- **Tekst:** som familie 1. Ord der står over keglens kant er **halvt hvide og halvt sorte**.
- **Signatur:**
  - lys → billygte (morph), og en cabriolet kører ind;
  - mand → røg → cigar;
  - kort folder ud i lyset;
  - speedometer til 250 med fartstriber;
  - rød løber og VIP-dør.
- **Kode:** `piktogram-noir.html`. Brug `FIN.lumMask` til den delte tekst og `FIN.plume` til røg.

## 3 · Mørkt papirklip
**Reference:** N27.
- **Look:** sort/koksgrå karton med korn. Figurerne er lysegrå papirudklip med synlig papirkant og blød skygge. Eneste farve er RØD (hjertet). Midtvejs vender paletten (lyst papir, sorte figurer).
- **Tekst:** lysegrå Anton med mørk skygge, nøgleord rødt. Nye ord fader fra mørk til lys ("blækket tørrer").
- **Signatur:**
  - visuelt rim gennem hele videoen (hjerte → knækket hjerte → krog med hjerte → ? med hjerte som prik);
  - fodspor stemples;
  - søger-rammer `[ ]` omkring en figur;
  - outfit bygges stykke for stykke;
  - papiret splintres omkring hjertet.
- **Kode:** `stile-pro.html` (A1/A2), `stil-kit-2.html` `segDark`. Skill: papirklip-moerk-lyric-stil.

## 4 · Filt/papir-collage sommer
**Reference:** N06.
- **Look:** himmelblåt papir med fibre, gul papirsol der roterer, grønne bakker, hvid bil. Alt er filt/papir med let skygge.
- **Figur:** en papirdukke med led (arme, hoved, mund, øjne).
- **Tekst:** sort Anton, nøgleord rødt med skygge og -3° hældning, småord i italic.
- **Signatur:**
  - bil forfra der hopper på affjedringen;
  - POV med hænder på rattet;
  - solen morfer til en skydeskive;
  - "hvert skridt kommer tættere": figuren vokser mod kameraet.
- **Outro:** titlen inde i solen.
- **Kode:** `stile-pro.html` B, `stil-kit-2.html` `segCollage`. Skill: papir-collage-lyric-stil.

## 5 · 404-nat gradient
**Referencer:** N11 (lilla), N14 (bordeaux/rød).
- **Look:** bløde 3D/gradient-vektorfigurer med store øjne. Nat i lilla eller bordeaux, pink/rød neon, bokeh, regn, månelys og let RGB-split.
- **Tekst:** hvid Anton + anden linje i Playfair italic (grå i N11, rød i N14), altid i samme to-linje-system.
- **Signatur:**
  - dolly ind på en hætte-figur under en lampekegle;
  - rød tråd mellem to vinduer;
  - øjet → pupillen → stjerneby;
  - speedometer med flare + RGB-flash;
  - rødt flip-ur "21:00" som gennemgående motiv;
  - telefonens favoritliste;
  - hjerte der lyser i brystet.
- **Outro:** titel i script/serif-italic + kunstner spatieret.
- **Kode:** `stile-pro.html` C, `stil-kit-2.html` `seg404`. Skill: gradient-nat-lyric-stil.

## 6 · Grøn ild / ånde-glød
**Reference:** N08.
- **Look:** mennesker lavet af mint-grøn ild (#3dffb0 → #0f6b4a) på sort med vådt spejlgulv. Orange lava-revner i huden. Gnister og bloom.
- **Tekst:** hvid med grøn glød i midten/nederst (ikke øverst). Håndskrift til titlen. Kor-ord spredt i højder.
- **Signatur:**
  - tændstik strøges → flammen bliver grøn og vokser til en figur;
  - figuren danser på tændstikken som piedestal;
  - ikoner brænder orange op i ilden.
- **Hook-pille:** "Den her sang handler ikke om en pige" i sort pille øverst.
- **Kode:** `stile-pro.html` D, `stil-kit-2.html` `segFire`. Skill: groen-ild-lyric-stil.

## 7 · Navy streg (nat-streg)
**Referencer:** V5, N13, N23, N26.
- **Look:** creme stregtegning på dyb navy, sorte silhuetter, én koral/rød accent (rose, cigaretglød).
- **Bevægelse:** 0 hårde klip. Scenerne glider over i hinanden, og der fortælles en bogstavelig historie.
- **Varianter:**
  - N23: figur set bagfra, statisk kamera, kun baggrunden skifter, og videoen slutter som den startede;
  - N26: soveværelset set direkte oppefra.
- **Tekst:** hvid Anton, nøgleord med glød, usungne ord grå.
- **Outro:** KONTUR-titel (kun streg) + LIKE/FØLG/SKRIV.
- **Kode:** `stil-kit.html` `segNavy`. Skill: nat-streg-lyric-stil.

## 8 · Natkørsel
**Reference:** N25.
- **Look:** én lang chase-cam bag en sort bil gennem en navy 3D-streg-by. Kun baglygterne er røde.
- **Kamera:**
  - kører ind til bagruden ved intime linjer;
  - laver barrel-roll på "verden på hovedet";
  - stiger op over byen;
  - lander på landevej.
- **Tekst:** hvid Anton med glød. Næste ord står spøgelsesgråt og bliver hvidt, når det synges.
- **Signatur:** skilte-portal over vejen, brændstofmåler der falder, huse hvor vinduerne tænder ét ad gangen, månen der bliver et ur.
- **Kode:** ingen færdig skabelon endnu – byg den i skillet herunder (3D-streg-vej med parallakse, bil bagfra, roll). Skill: natkoersel-lyric-stil.

## 9 · Neon-avatar 3D
**Reference:** N15 (= N28).
- **Look:** en spil-agtig 3D-avatar står fast i midten fra brystet og op (dynejakke, LED-visir med rullende tekst). Kun baggrunden skifter: neon-gade, lasere, pink neon-dør, lilla spot, flyvende sedler.
- **Tekst:** hvid Anton + italic. ÉT nøgleord pr. linje farves neon med glød og fader fra grå til farve.
- **Outro:** navnet i pink neon-kontur.
- **Kode:** ingen færdig skabelon endnu – byg den i skillet herunder (avatar med visir-tekst, skiftende neon-baggrunde). Skill: neon-avatar-lyric-stil.

## 10 · VHS-studie
**Reference:** N02.
- **Intro:** VHS-kassette → CRT-tv + PLAY → kameraet dykker ind i skærmen.
- **Look:** næsten sort studie. Fortælleren er et duotone-udklip (oliven tøj, grå hud) med tynd hvid kant og står i midten hele vejen. Publikum og rekvisitter er hvide streger med tegneserie-øjne.
- **Tekst:** hvert nøgleord i sin BETYDNINGS-farve og -tekstur (sølv, rød, teal, guld, pink).
- **Signatur:** LED-kø-tavle "NÆSTE: 41 → NÆSTE: <navn>", sedler der regner, kage med lys, booking-kort der popper op rundt om ham.
- **Kode:** ingen færdig skabelon endnu – byg den i skillet herunder (kassette → tv → studie med duotone-figur, hvide streg-publikummer, LED-tavle). Skill: vhs-studie-lyric-stil.

## 11 · Graffiti-væg
**Reference:** N09.
- **Look:** grå betonvæg med tags og rør. En spraydåse sprayer hvert ord og hver tegning med overspray-halo og dryp.
- **Figurer:** rapperen som tegneserie-filtreret udklip; klistermærker med tyk hvid kant.
- **Tekst:** hvert nøgleord i SIN spraymaling (rød, gul, blå, pink, isblå), stencil-agtigt, med dryp. Småord hvide.
- **Mellemtitel:** sort kort "ARTIST X ARTIST".
- **Outro:** sprayet på væggen i rød/gul/hvid.
- **Kode:** ingen færdig skabelon endnu – byg den i skillet herunder (betonvæg, spraydåse der følger stregen, dryp, klistermærker). Skill: graffiti-lyric-stil.

## 12 · Krypteret chat
**Reference:** N20.
- **Look:** mørk telefon-chat med én mint-grøn accent (#3df07a). Hængelås-intro med hex-nøgler og "Selvdestruktion slået til".
- **Tekst:** én boble pr. frase, der glider op. Ordene DEKRYPTERES fra tilfældige tegn, og nøgleord får `[ ]`-hjørner.
- **Signatur:** delt lokation med kort og pin, kontaktkort, svar-knapper der trykkes, beskeder der slettes til sidst.
- **Outro:** knapper der fyldes grønt LIKE/FØLG/SKRIV + tekstfeltet skriver "og ønsk det næste nummer".
- **Kode:** ingen færdig skabelon endnu – byg den i skillet herunder. Skill: krypteret-chat-lyric-stil.

## 13 · Månegade
**Reference:** N04.
- **Look:** sort med hvid blækstreg, spray-korn og fotokopi-tekstur. Dyb ét-punkts-perspektiv ned ad en gade mod en kæmpe fuldmåne. Silhuetter med hvid kontur går set bagfra.
- **Intro:** s/h-foto bag revet papir → zoom ud, fotoet er en reklametavle.
- **Tekst:** off-white Anton med eroderet tekstur, nøgleord stort på egen linje, spray-reveal.
- **Overgang:** lodret revet papir.
- **Kode:** ingen færdig skabelon endnu – byg den i skillet herunder (perspektiv-gade, måne, gående silhuet, spray-tekst). Skill: maanegade-lyric-stil.

## 14 · Diskette/cover → sol → verden (+ landkort)
**Referencer:** V5 (start), N07.
- **Look:** coveret på mørk bund med "gamle noder"-bølgelinjer. Disketten åbner, navet bliver sol/måne, og en verden folder sig ud (vores er en 3D pop-up-kanal, aldrig et fladt foto).
- **Landkort:** N07 har et Danmarkskort med rød stiplet rute og pastel-solnedgang.
- **Outro:** KONTUR-titel + diskette.
- **Kode:** `lyrik-showcase.html` `s1` (`floppy`, `hub`, `city()`), `piktogram-noir.html` `denmark()`.

## 15 · Projektor
**Reference:** N10.
- **Look:** projektor i et mørkt rum viser fotos og grafik med støv i keglen.
- **Signatur:** persiennelys, tinte-split (gul/blå), vinyl, knust glas over ansigt, verdenskort.
- **Kode:** `lyrik-showcase.html` `s5` (`projImg`). Fotos efter reglerne i `billeder-og-brands.md`.

## 16 · Rød dør / graphic novel
**Reference:** V3.
- **Signatur:** rødt 3D-hjerte med lås og øje → rapper med mikrofon → hjertet åbner i 3D → korridor af døre. Seddelbundter og tal-skilt.
- **Kode:** `lyrik-showcase.html` `s2`, `s3`, `s7`. Også `stil-kit.html` `segDoor`.

## 17 · Y2K / YouTube 2012
**Reference:** V4.
- **Look:** gammel YouTube-side: klik på play, lyrics i Movie Maker-stil, gule pop-up-skilte med X, MS Paint, Google-autocomplete, note-pillen "Kan du huske, da man så lyrics sådan her?".
- **Kode:** `lyrik-showcase.html` `s4`, `stil-kit.html` `segWeb` (XP-dialog, BSOD).

## 18 · Varm nat 2,5D / én tagning
**Referencer:** V2, N12, N18 (kold variant).
- **Look:** semi-realistisk 2,5D med lys, dis, dybdeskarphed og varm glød på nøgleord.
- **Kamera:** N12 er én kamerabevægelse gennem en illustreret by. N18 er en 2,5D nat-lejlighed (højhus, vindue med knust glas).
- **Signatur:** partikler der danner en form (V2: slik → kranie).
- **Kode:** `stil-kit.html` `segNight`. Skills: en-tagning-lyric-stil, lyric-video-cinematic.

## 19 · Dugget glas (NY, batch 3)
**Reference:** N30.
- **Look:** hele videoen er en dugget brusedør/glasdør: aluminiumsramme, fliser i siderne, lysstrimmel foroven, grå-blå blød tåge med kondens-perler.
- **Tekst = fingerskrift i duggen:**
  - Bogstaverne skrives streg for streg og er KLARE VINDUER ind til rummet bag glasset. Derfor er de mørke, og orange hvor der står en lampe bag ("DIG" lyser orange).
  - Fra bogstavernes bund løber dråber ned med klar stribe efter sig.
  - Gammel tekst dugger langsomt til igen. Der er ingen almindelig tekst-overlay.
- **Reveals:**
  - en hånd tørrer et vandret/diagonalt bånd med revnet kant og afslører s/h-øjne bag glasset;
  - et GITTER af øjne-spalter ("SER DIG");
  - en tørret klat viser et vindue med tremmer.
- **Ting klistret på glasset:** RYKKER-brev, lønseddel, 1000-kr-sedler, et brev fra kommunen der krølles, to knytnæver der støder sammen (LOYALITET) med ringe i glasset, polaroid, håndflade presset mod glasset.
- **Bag glasset:** slørede silhuetter i modlys fra en orange dør; et mørkt panel glider (døren åbner).
- **Bevægelse:** få klip. Overgangen er at duggen lukker sig, og en ny linje skrives. Til sidst bliver duggen hvid.
- **Hook-pille:** mørk afrundet pille midt på ("<rapper>s mest undervurderede sang?").
- **Outro:** titel + LIKE · FØLG · ØNSK NÆSTE SANG skrevet med fingeren.
- **Kode:** `stil-nye.html` del A:
  - `GL`/`fw()`: enkeltstregs-fingerfont med progressiv tegning og drip-punkter;
  - `behindA()`: rummet bag glasset;
  - `clearMask()`: hvor glasset er klart (tekst, dråber, tørrede bånd, spalter, re-dug over tid);
  - `glassComp()`: sløret rum + dug + skarpt rum gennem masken + våd kant;
  - `bill()`, `note()`, `fist()`, `pill()`.

## 20 · Grime-zine / ransom-collage (NY, batch 3)
**Reference:** N31.
- **Look:** fotokopieret fanzine: creme avispapir med toner-snavs og revet kant foroven. S/H halftone-udklip med HVID klistermærkekant og hård skygge. Revne fotofelter med en væg af halftone-spotlights. ÉN accent: neon-lime #d8f22a.
- **Tekst = løsesumsbrev:**
  - Hvert ord er et udklippet label: hvid eller sort boks, condensed versaler, let skæv.
  - Nøgleord har blandede bogstav-fonte (hvert bogstav sin boks og font) eller en lime label.
  - Lime tusch-cirkler og -krusedullerne. Ord kommer ét ad gangen, og gamle labels flimrer til grå.
- **Signatur:**
  - pladespiller der drejer med lime label;
  - balaklava-nærbillede;
  - VS-split med revet diagonal;
  - tremmer der BØJES op på "BARS" og afslører boligblokke;
  - højttaler der pumper med afspærringstape;
  - kassette med ordet streget over i lime;
  - papkasse med pladeselskabsnavn;
  - Maybach-agtig bil i halftone;
  - korridor med silhuetter mod lys;
  - figur revet i to;
  - CRT-tv med titlen.
- **Bevægelse:** hurtige hårde klip (~0,7 s) med xerox-glitch (forskudte vandrette striber, invert-flash) og hård bob.
- **Outro:** artistnavn i ransom-bogstaver + titel på lime label + labels LIKE · FØLG · ØNSK NÆSTE SANG.
- **Kode:** `stil-nye.html` del B:
  - `ZP`: fotokopi-papir;
  - `torn()`, `spotGrid()`;
  - `sticker(fn, kant, skygge, farve, halftone)`: hvid kant + prikraster på hvad som helst;
  - `hoodie()`, `mic()`, `deck()`, `bars()`, `speaker()`, `tape()`, `cassette()`, `scribble()`;
  - `lab()`/`labParts()`: løsesums-labels;
  - `glitch()`.
- **Med rapperens foto + realistisk elefanthue:** `rapper-foto-scene.js` R1 (`rapper-foto.html`, Remotion: `remotion/`). Opskrift i `references/rapper-og-musikvideo.md` §3.

## 21 · Musikvideo bag muren (NY, batch 3)
**Reference:** N32.
- **Look:** rigtige klip fra musikvideoen. Rapperen og crewet er klippet ud med HVID kant og står BAG en murstensmur i forgrunden (nederste tredjedel). Baggrunden er skiftet til sløret himmel/mark, senere en lys bygning.
- **Tekst:** condensed versaler øverst, mørke med lys glød. Nøgleord STORE RØDE med hvid kontur og skygge. Gamle ord bliver grå.
- **Klistermærke-rekvisitter:**
  - kasino-jetoner der flyver og stables på muren;
  - skilte på pinde der stikkes op bag muren (butikker nævnt i teksten);
  - filmklap på pind der klapper;
  - sedler der flyver;
  - papir-silhuetter rundt om rapperen;
  - en pil der flyver;
  - mursten der lægges ét lag ad gangen;
  - rapperen dukker sig bag muren.
- **Outro:** LIKE / FØLG / SKRIV-skilte på pinde rejser sig bag muren + "og ønsk det næste nummer".
- **Med brugerens egne klip:**
  1. `ffmpeg -i klip.mp4 -vf fps=30 frames/%04d.png`.
  2. Fjern baggrunden pr. frame med et segmenteringsværktøj (fx `rembg` eller MediaPipe Selfie Segmentation, hvis det kan installeres), så der er PNG med alfa.
  3. Indlæs som billedsekvens. Tegn dem i `sticker()` (hvid kant via dilate) bag `WALL`.
- **Uden klip:** tegnede crew-figurer (`person()`), som i skabelonen.
- **Kode:** `stil-nye.html` del C:
  - `BG1`/`BG2`: sløret mark/bygning;
  - `WALL`, `brick()`, `NB`: nye mursten der lægges;
  - `person()`, `CREW`, `MAIN` (nik på beatet, mund, arm der peger, duk);
  - `chip()`, `clapper()`, `note()`, `sign()`;
  - `cWord()`: rød nøgleord med hvid kant.
- **Filmisk udgave** (nat-gade med dybdeskarphed, bokeh og modlys, procedural realistisk mur, dolly med parallakse, outro-plakater på muren): `rapper-foto-scene.js` R2 + outro. Opskrift i `references/rapper-og-musikvideo.md` §4.

---

## Fælles grammatik (gælder alle familier)

1. **Én bogstavelig scene pr. linje.** Det, teksten siger, ser man. Brands og steder er de ægte ting, tegnet i stilen.
2. **Tekst:**
   - ord for ord på ordtiden;
   - nøgleordet slammes ind stort med pop og skygge-dublet;
   - sunget tekst bliver grå og går ud;
   - placering i den øverste tredjedel. Undtagelser: grøn ild i midten, dugget glas over hele glasset, chat i bobler.
3. **Finish:** korn hver frame, støv og vignet. Papir-stile har fotograferet papir og papirklip-skygger. Gamle film-stile har flimmer og ridser.
4. **Rytme:**
   - bob på hvert beat og drop-shake på hver landing;
   - INGEN SFX: lyden er kun sangen (brugerens regel);
   - stop-motion på 2'ere for objekter.
5. **Overgange:** mindst halvdelen er morph, match-cut eller stilens egen overgang:
   - revet papir;
   - dug der lukker;
   - xerox-glitch;
   - sko-tramp;
   - lys der bliver til billygte.
6. **Hook-pille** (N08, N30, N32): et spørgsmål i en mørk afrundet pille de første 2–3 s ("Kan du den udenad?"). Skriv vores egen tekst.
7. **Outro:** titel i verdenen → ♥ LIKE "hvis den ramte" · ⊕ FØLG "for mere" · 💬 SKRIV "hvad du synes" + "og ønsk det næste nummer". Rækkerne kommer én ad gangen (~0,25 s mellemrum). Ikoner tegnes med paths. Stilens egen form er OK:
   - skilte på pinde (N32);
   - labels (N31);
   - fingerskrift (N30);
   - grønne knapper (N20);
   - spray (N09).
8. **Aldrig:** watermark/handles/TikTok-logo eller slutskærm fra referencerne, kopierede figurer eller rigtige fotos uden kilde i `KREDITERING.md` (se `rapper-og-musikvideo.md` §2). Våben og stoffer vises kun, når teksten siger det: stiliseret, uden blod på mennesker og aldrig hos en rigtig person (brugeren 2026-12-18).
