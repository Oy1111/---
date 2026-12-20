# ÆGTE-3D HISTORIE: realistisk 3D + ægte danske ting + rapperens foto

Brugerens ønske (2026-12-20): "Han bruger altid realistiske ting i virkeligheden, så det ikke bare er noget animeret": rigtige danske penge, tankstationen, masken i 3D, regninger der ligner de rigtige, rigtige Lidl- og Netto-logoer, realistiske hænder. Der skal altid være et billede af rapperen. Det skal være 3D og fortælle en historie.

Kode: `template/aegte-3d/` (three.js, kører headless). Eksempel: `videoer/eksempel-aegte-3d/` ("Fuld Tank", 32 s = 48 slag, 90 BPM, med en 3D-maske på pistolen; renderet før masken fik sit eget design. Ny render bruger vores egen hvide maske).
Preview-ark (24 frames fra eksemplet): `references/aegte-3d-preview.jpg`.

## 1. Hvad referencerne gør (analyseret frame for frame)

**R1: "Jamaika – Blændet Af Penge"** (24,5 s, 1080×1920, MusikFraFloor). Hele videoen er én 3D-tankstation om natten:
- **Pumpen er hovedpersonen.** Displayet (KR / LITER / KR/LITER) tæller op gennem HELE sangen: 0,28 → 26,99 → 129,89 → 979,98 kr. Literprisen står fast på 13,79. Slukkede 8-tal-segmenter kan ses bag cifrene.
- **Rapperens rigtige foto** sidder i en stor aluminiumsramme/lyskasse på toppen af pumpen (sort-hvid, NY-kasket, hårdt sidelys). Kameraet kører ind på fotoet og ud igen.
- **Ægte detaljer:**
  - mærkerne "Blyfri 95 (E10)" i grønt og "Diesel B7" i sort;
  - et "SLUK MOTOREN"-skilt;
  - indbetalingskort med "+71<"-kodelinje på hylden under displayet;
  - grøn/hvid stribe på overdækningen og en kiosk med varer i baggrunden.
- **Tekst-bogstavelighed:**
  - "MASKE" og "ANONYMOUS": i referencen hænger en protestmaske i pistolens slange. Vi bruger vores egen glatte hvide 3D-maske.
  - "REGNINGER": en nærbillede-række af indbetalingskort, og ordet står i rød glød.
  - "B*TCH" og "BEDST": 1000-kr-sedler flyver forbi i 3D og drejer.
- **Kamera:**
  - langsomme dolly-ind og -ud;
  - whip-pans med kraftig motion blur ("RULLER OP PÅ TANKEN");
  - ved slutningen kører kameraet helt ud.
- **Tekst:**
  - hvid kondenseret grotesk (Anton-agtig) med blød mørk skygge, øverst (y ≈ 300–560 af 1920);
  - nøgleordet ca. 2,3× større, med gradient hvid → fersken → orange og varm glød (rød glød ved regninger);
  - ordene kommer ét ad gangen.
- **Sang-pille:** "Jamaika / Blændet Af Penge" i en mørk pille ved rammens underkant.
- **Outro:**
  - LIKE "hvis den ramte", FØLG "for mere", SKRIV "hvad du synes" + "og ønsk det næste nummer";
  - displayet nulstilles til 0,00, og så kommer TikTok-endekortet.

**R2: profil-scroll (60 s)** viser samme skabers andre edits. Fællesnævneren er udklippede **rigtige fotos** og **rigtige ting**:
- "DC ft. Jamaika – Jer":
  - rigtige fotos af crewet, klippet ud med hvid klistermærke-kant, foran en mark;
  - murstensvæg forneden og casino-jetoner der regner ned ("CASINO");
  - ALDI-logoet på en pind ("STICK UP PÅ ALDI") og LIDL-logoet ("ELLER BARE PÅ LIDL");
  - et rigtigt klaptræ: "Carlito's Way / De Palma / 1993";
  - hvide silhuetter ved "ALBINO".
- "Knokler Hård – Hovedpine":
  - dugget glas med håndskrevet tekst, og et ansigtsfoto, der kommer frem, hvor duggen tørres af;
  - vanddråber ved "kold sved", et gitter af øjne ved "ser dig";
  - en RYKKER på "2.947,50 kr." ved "regninger", en LØNSEDDEL og 1000-kr-sedler ved "arbejder hvidt eller sort";
  - en knytnæve ved "fuck autoritet", en polaroid af tre brødre og bokse "MIG → MÅL".
- "SiftySive": Nokia "Arbejde" og iPhone "Lillebror" ringer, og patroner flyver.
- Kendte scener: "Tag dine 2 steppers" (rød cirkel, tre silhuetter), YouTube-2012-siden og Branco-hjertelåsen (V3/V4).

**Grammatik vi tager** (aldrig deres figurer, handles eller watermark):
1. Én realistisk 3D-verden pr. del af sangen, et sted fra historien (tankstation, køkken, opgang, bil), med rigtigt lys, skygger og dybdeskarphed.
2. Rapperens **rigtige foto** er altid i billedet et sted: lyskasse, plakat, ramme på væggen, skærm. Brugeren sender fotoet. Uden foto bruges en anonym silhuet i modlys som pladsholder.
3. **Et tal der tæller med sangen** (pumpe-display, kasseapparat, taxameter, kontoudtog), så der sker noget hele tiden.
4. **Ægte danske ting som rekvisitter, når teksten nævner dem:**
   - sedler (50/100/200/500/1000) og mønter (5-krone med hul);
   - indbetalingskort ("+71<"), rykker (rykkergebyr 100,00 kr.), lønseddel (AM-bidrag 8 %, A-skat, ATP);
   - Netto, Lidl, Aldi, Rema; Blyfri 95 E10 og Diesel B7.
5. **Hænder:** realistiske hænder holder, tæller og lægger ting.
6. Overgange: whip-pan med ægte motion blur, kameraet følger noget der falder, eller et match-cut.

## 2. Ord → ægte ting (opslagstabel)

| Tekst | Vis |
|---|---|
| penge, lapper, kroner, tusind | 3D-sedler i rigtige farver (1000 rød/Storebæltsbro, 500 blå, 200 grøn, 50 lilla) der flagrer ned og lander i en bunke; tal tæller op |
| regninger, rykker, gæld, inkasso | indbetalingskort FI-71 og RYKKER-brev med rødt hoved, der falder ned på bordet på slaget; "BETALT"-stempel når de betales |
| arbejde, løn, hvidt/sort | lønseddel med rigtige linjer (timeløn, AM-bidrag, A-skat, Til udbetaling) |
| Netto, Lidl, Aldi, Rema, Føtex | det rigtige butiksskilt der tænder (lysstofrørs-flimmer) på ordet |
| tank, tankstation, benzin | pumpe med tællende display, Blyfri 95 E10 / Diesel B7, prispylon |
| klokken X | vægur der viser præcis det klokkeslæt; sekundviseren tikker |
| maske, anonym, ansigt, ingen ved hvem | Vores egen hvide 3D-maske (`maske.js`, `mkMaske()`, standard `stil:'neutral'`): hænger i elastikken over standerens pistol, svinger på ordet og drejer sig mod kameraet på nøgleordet. Kameraet whipper ned til den og følger den (`aimMaske`). Kold hvid/blå glød på ordet (farve `b`). |
| mor, familie | mors hænder på køkkenbordet, krus, briller, regninger |
| tæller, krone, mønt | POV-hånd med håndfladen op, mønter der lander én ad gangen på ordene |

## 3. Koden (template/aegte-3d/)

- `index.html`: tidslinjen. `LINES` er tekst med `*nøgleord*` og `ord@tid`; `r` som farve giver rød glød. `CAM`-keys består af tid, position, mål eller {yaw,pitch}, fov, blænde, easing og fokus. Desuden `SHK` (rystelser), `pumpState(t)`, `updWorld(t)` og `poseHands(t)`.
  - 2D-laget lægger tekst, sang-pille, outro, RAPFRADK-vandmærke, bloom, vignet og korn ovenpå.
  - Kontrakt: `renderAt(t)` (async), `TOTAL`, `window.ready`, `?scale=`.
  - `?foto=assets/rapper.jpg` sætter rapperens foto i lyskassen (det bliver sort-hvidt med kontrast).
- `world.js`: tankstation, Netto + Lidl over vejen og køkken (KX=60) i samme scene.
  - Fast antal lys hele vejen (ingen shader-genkompilering).
  - `mkPump`, `mkCoin`, `mkHand(src, højre, skin, F, N)` og bøjede papir-planer.
- `maske.js`: vores egen glatte hvide maske bygget i kode (flade kinder, lige mund, mandeløjne), ingen glTF.
  - Fladen er et gitter, der følger omridset (`hw(y)`). Dybden (`depth(x,y)`) er en kuglekalot plus former: pande, brynbuer, øjenhuler, næse, høje smilekinder, smilefure, mund og hage.
  - Malingen tegnes i canvas i maskens egne koordinater (meter): hvid blank plastik med clearcoat, lyserøde kinder, sorte bryn, overskæg der krøller op, smalt fipskæg.
  - Øjnene er rigtige huller (alphaMap) med sort net bagved. Kanten er rullet (tube), og elastikken går op over en krog.
  - `mkMaske()` giver `{pivot, mask}`. `pivot` har origo i krogen: sæt den på krogen, og drej den for sving og twist.
  - `maske-preview.html` viser masken alene forfra, 3/4 og i profil (`stills … aegte-3d/maske-preview.html … 0 1 2 3 4`).
- `tex.js`: canvas-teksturer i høj opløsning.
  - `banknote(v)`: guilloche, rosetter, bro, foliestribe med metal-kort, serienumre, fold.
  - `indbetalingskort`, `rykker({n})`, `loenseddel`, `stempel`.
  - `nettoSign` (scottie + "netto"), `lidlSign`, `prisSkilt` (LED-cifre).
  - `butik` (supermarked i perspektiv bag glas), `pumpDisplay` (7-segment med slukkede 8-taller).
  - `trae`, `beton`, `asfalt`, `tapet`, `urskive`, `portraet`, `moentBump`.
  - `tex-preview.html` viser alle teksturer på ét ark.
- Assets:
  - `night.exr` og `city.exr`: CC0 HDR fra npm `@pmndrs/assets`;
  - `haand-*.glb`: MIT, npm `@webxr-input-profiles/assets`;
  - three r170 (MIT) ligger i `lib/`.

**Sæt et nyt afsnit ind midt i en færdig tidslinje** (sådan kom maske-afsnittet ind i eksemplet):
- Skriv det gamle i den oprindelige tid (`OT`), og flyt alt efter indsættelsen `MD` frem med `flyt(t)` (LINES, SHK, CAM).
- Verdenen får `oT(t)`, som står stille under det nye afsnit. Så skal pumpe, butikker og køkken ikke skrives om.
- `MD` skal være et helt antal slag (8 = 2 takter), og beatet forlænges tilsvarende (`NB` og `BREAKS` i `beat.py`).

**Ny sang i stilen:**
1. Kopiér mappen.
2. Skriv `LINES` efter ordtiderne.
3. Vælg steder fra teksten og byg dem i `world.js` med de samme byggeklodser.
4. Sæt `CAM`-keys: ét skud pr. linje, og whip mellem steder.
5. Lad tælleren følge historien.
6. Sæt rapperens foto på med `?foto=`.

## 4. Render

```bash
cd .claude/skills/lyrik-videos-dk/template
NODE_PATH=$(npm root -g) node aegte-3d/render3d.mjs stills . aegte-3d/index.html /tmp/…/st 0.5 5.2 9.6 --scale .5
NODE_PATH=$(npm root -g) node aegte-3d/render3d.mjs video  . aegte-3d/index.html /tmp/…/ud.mp4 --audio beat.wav --workers 3 --chunk 100
```

- `render3d.mjs` serverer siden over http (ES-moduler virker ikke fra file://). WebGL kører i SwiftShader.
- Den starter en frisk browser pr. bid og kan genoptages: kør den igen, så laves kun de manglende frames.
- Tid: ~2–3 s pr. frame i 1080×1920, ~7 s på whip-frames med 8 delbilleder. 800 frames med 3 workers tager ~15 min.
- Stills i scale ,5 tager under 1 s, så kritik-loopet er hurtigt.

## 5. Fælder vi faldt i (læs før du bygger)

- **Overbelysning:**
  - Glasplader (MeshPhysical, roughness ,05) foran displays og fotos fanger lyskilden og gør dem hvide. Brug ingen glasplade over noget selvlysende.
  - Fotoet i lyskassen skal være `MeshBasicMaterial` med farven `#b8b8b8`.
  - Eksponering ,82, RectAreaLight 2,2, spot 38.
  - Butiksvinduer: emissive ,4 (ikke 1).
- **Bloom:** brug tærskel-filteret `brightness(.62) contrast(4)` på et ¼-lag, ellers gløder alt.
- **Hånd-modellen** peger langs −Y i hvile-pose (ikke −Z). `mkHand` finder finger-retning, håndflade og tommel ud fra knoglerne og drejer hånden derefter.
  - Bøj fingre om aksen F×N i hver knogles eget rum.
  - Mors hænder: F=(0,0,1), N=(0,−1,0), håndleddet 2,8 cm over bordpladen.
- **Plane-geometri står lodret.** Sedler og papir skal have `rotation.x=-π/2`. Ellers ligner de sorte bånd, når man ser dem oppefra.
- **Grupper har lokale koordinater.** Stempler, der kopierer en papirgruppes position, må ikke trække KX fra.
- **Teksturer strækkes:** et 16×2,9 m vindue med en 2:1-tekstur skal have `repeat.x ≈ 2,75`.
- **Metal:** mønter med metalness 1 bliver sorte i en mørk nat-HDR. Brug metalness ,6, roughness ,38 og envMapIntensity 2,2.
- **Billedsøgning:** Openverse og Wikimedia er blokeret af netværket i dette miljø. Alle ægte ting tegnes derfor i `tex.js`. Rigtige fotos kommer fra brugeren.
- **Kamera tæt på en genstand:** sigt over genstanden (mål-y ≈ 1,95 ved displayet), så teksten øverst ikke dækker cifrene.
- **Pladsholder:** sang-pillen skjules, når den ville lande i tekstzonen (`py < 720`).
- **Masken:**
  - Kant-afrulningen i `depth()` skal bruge samme mindste-bredde som gitteret (`.0012`), ellers trækkes top- og bundkanten meterlangt bagud og tegner et stort rektangel.
  - Uden sort net bag øjnene ser man den lyse baggrund gennem hullerne, så det ligner hvide øjne.
  - Masken hænger foran krogen, så den flytter sig sidelæns, når den drejer. Lad kameraet sigte på maskens rigtige position (`aimMaske`), ellers glider den ud af billedet.
  - Skyggeacne (striber) på den blanke flade: `shadow.normalBias=.004` på spotlyset.
- **BokehPass (dybdeskarphed) virker** i ren three.js headless (i modsætning til `@react-three/postprocessing` i Remotion).
  - `focus` er afstanden i meter, `aperture` ,0006–,012, `maxblur` ,0075.
  - Sæt fokus på genstanden med key-parameteren `fd` (POV-hånd: ,4).

## 6. Rettigheder og grænser

- **Sedler:** vores egen tegning i de rigtige farver og motiver, altid i 3D, i perspektiv og i bevægelse. Aldrig en flad, printbar 1:1-kopi, og eksportér aldrig `banknote()` som et fladt billede til brugeren.
- **Masken:** vores egen hvide maske med eget design. Vi kopierer ikke film- eller merch-maskers design (fx den fra "V for Vendetta"), heller ikke med små ændringer. Vis den kun, når teksten handler om maske, at være anonym eller at skjule ansigtet. Den sættes aldrig på en rigtig person.
- **Logoer:** egne vektor-genskabelser af butiksskiltene (Netto: gul + sort skotsk terrier + "netto"; Lidl: blå firkant, gul cirkel med rød kant, LIDL med rød prik over i'et). Vis dem kun, når teksten nævner butikken. Intet "sponsoreret".
- **Firmanavne på dokumenter** er opdigtede ("Vand & Varme A/S", "Rengøring Øst ApS"), aldrig rigtige firmaer på en rykker.
- **Rapperens foto:** kun brugerens egne filer eller fotos, brugeren har ret til. Rigtige personer placeres ikke i en kriminel scene. Våben og piller vises, når teksten siger det (brugerens regel fra 2026-12-18): stiliseret, uden blod på mennesker, og aldrig i hånden på en rigtig kunstner.
