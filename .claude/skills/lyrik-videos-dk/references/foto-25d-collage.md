# FOTO-2.5D collage-historie (gemt 2026-12-20)

Brugerens ønske, kort: **kun realistiske billeder**. Det er rigtige fotos, logoer, produkter og rapperens eget foto eller musikvideo. De er klippet ud og lagt i lag med dybde, kastet skygge, lys og korn over hele videoen.

Det er **ikke fuld 3D**. Næsten alt er flade fotos i 2.5D-lag. Kun enkelte ting er ægte 3D (masken, en pumpe ved tanken).

Videoen fortæller en historie: **hver linje får én bogstavelig, rigtig ting**.
- "Finlandsparken Vejle" giver et foto af stedet.
- "Lidl" giver Lidl-logoet.
- "Nokia" giver en realistisk Nokia, der ligner den rigtige.

**Ny stil hver gang:** hvert edit får et nyt "sæt" (en ny idé til hvor tingene er), men altid med de samme ingredienser.

Kode: `template/foto-25d/` (motor.js, objekter3d.js, index.html, assets/).
Værktøjer: `template/hent_billede.py` (henter billeder) og `template/udklip.py` (fjerner baggrund, også fra musikvideo).
Eksempel: `videoer/eksempel-foto-25d/` ("Hele historien", korktavle, 26,7 s, 40 slag).

## 1. Analyse af referencerne (R3–R6, brugerens uploads 2026-12-20)

R1 og R2 er Jamaika-videoen og profil-scrollen (se `aegte-3d-historie.md`). De nye fire viser, at **hver video har ét gennemgående sæt**, og at sættet skifter fra video til video:

| Ref | Sæt (den bærende idé) | Hvad der sker pr. linje | Finish |
|---|---|---|---|
| **R3** (40,8 s) | Duggede brusedøre af glas. Teksten tørres/skrives i duggen med dryp | Rapperens ansigt ses gennem tørrede striber. Et gitter af øjne. Rykker, lønseddel og kommunebrev. 1000-kr-sedler. Udklip af hænder og fist-bump. Polaroid af en silhuet-gruppe. Varmt solnedgangsfoto af en gade med en gående silhuet. Slutkort | Dug, kondens, blødt modlys, korn |
| **R4** (43 s) | Rapperen og crewet klippet ud af **musikvideoen** med hvid klistermærke-kant. Foran en sløret baggrundsplade og bag en ægte murstensmur i forgrunden (2.5D-sandwich) | Ting dukker op eller står på pinde: ALDI- og LIDL-logoer, casino-chips, en klaptræ-plakat fra en gammel gangsterfilm, flyvende sedler, hvide silhuetter, våben lagt på muren. Baggrunden skifter (blokke, sirener) | Røde nøgleord med hvid kant. Outro med LIKE/FØLG/SKRIV på muren |
| **R5** (51,4 s) | Internet 2012: YouTube-side med rapperen klippet ud | Rigtige fotos af steder (Galgebakken, Aarhus V, Street View fra Nørrebro). Google-autoudfyld. En fodboldspiller med rapperens ansigt. MS Paint, solbriller og guldkæde, savklinge-tandhjul. Windows XP-popups ("Verden går under 21/12/2012"), Danmarkskort, krone, MP3-konverter, kassettebånd, pool, spam-popups | Skærmoptagelse, markør, pixel-skarpt + korn |
| **R6** (25 s) | Mørk flat lay set oppefra (bord om natten) | Gammel knaptelefon og iPhone med egen skærm ("Lillebror") og tomme hylstre. Afrivningskalender. Bil set fra luften om natten med forlygter. Fire mænd i bilen oppefra. Låseskærm 02.47 med "4 → 10 ubesvarede opkald" | Hård topbelysning, dyb skygge, korn, hvid Anton |

**Det fælles (= stilens grammatik):**
- Kun rigtige billeder. Ingen tegnede figurer, og intet flat-design.
- Alt har en **kastet skygge**, og lyset kommer fra én retning.
- **Grain over alt.** Let vignet.
- Kameraet glider eller whipper mellem tingene (parallakse, motion blur).
- Hver ting lander på sit nøgleord (drop, lille hop, shake).
- **Rapperen er med:** et foto (polaroid, lyskasse, skærm) eller udklip fra musikvideoen, gerne med hvid klistermærke-kant.
- Teksten er få ord. Nøgleordet er stort (rødt med hvid kant, eller hvidt Anton), og resten er små hvide ord.
- Et rigtigt brand eller sted bliver vist som det rigtige logo eller foto, aldrig som en tegning.

## 2. Sæt-idéer (vælg et NYT for hvert edit, skriv det i §5 når det er brugt)

| Sæt | Hvordan | Godt til |
|---|---|---|
| **Opslagstavle / efterforskning** (brugt: eksemplet) | Korktavle, polaroids, nåle, tape, **rød snor** fra rapperens foto til hver ting. Til sidst kører kameraet tilbage og viser hele historien | Livshistorie, "fra bunden", opvækst |
| Dugget glas | Tekst skrevet i dug, rapperen bag glasset, fotos klæbet på indersiden | Ensomhed, hovedpine, nat |
| Mur + musikvideo-sandwich | Rapper og crew klippet ud af musikvideoen mellem en sløret baggrund og en mur i forgrunden. Ting popper op | Gruppenumre, "os mod dem" |
| YouTube/internet 2012 | Browser-vindue, popups, autoudfyld, Street View | Nostalgi, "kan du huske" |
| Mørk flat lay oppefra | Telefoner, sedler, nøgler, kalender på et bord. Skift til luftfoto af bil | Natteliv, opkald, "bror" |
| Avisforside / udklip | Rapperen på forsiden, overskrifter, fotos i spalter, kameraet læser ned | "Alle snakker", rygter |
| Busstoppested-plakat | Plakat i lyskasse, regn på glasset, bus kører forbi (motion blur) | By, ventetid, drømme |
| Telefon-skærm | Chat, galleri, opkald, kort med pin, notifikationer stables | Kærlighed, "ring", savn |
| CD-cover / indlægshæfte | Booklet der foldes ud, fotos på hver side, CD'en drejer (lidt 3D) | Album-promo, "gamle dage" |
| Bilens instrumentbræt | Speedometer, bakspejl med foto, vejen udenfor (parallakse), lygter | Kørsel, fart, "på vej" |
| Skuffe / skotøjsæske | Ting lægges i en æske set oppefra: sedler, nøgler, polaroids, kvitteringer | Hemmeligheder, penge |
| **Motorhjelmen om natten** (brugt: Cizzo - 26) | Sort blank bilhjelm oppefra i regn, gadelys glider hen over lakken, tingene lander på hjelmen, kameraet whipper ned ad hjelmen. Slut: forlygte-blink fører tilbage til nummerpladen | Biler, penge, "på vej", nat |

## 3. Ord → rigtigt billede (reglen hver gang)

1. **Steder** (Finlandsparken, Vejle, Gellerup, Nørrebro …): et foto af stedet. Hent det fra Wikimedia Commons eller Openverse (`hent_billede.py "Finlandsparken Vejle"`), eller brug et foto brugeren sender. Vis det som polaroid, print eller skærm, i farvekorrektion som resten.
2. **Brands og butikker** (Lidl, Netto, Aldi, Nike …): det rigtige logo eller produktfoto. Logoer ligger ofte på Commons som SVG (fx `--commons-fil Lidl-Logo.svg`). Brug `kant()` for hvid klistermærke-kant.
3. **Ting** (Nokia, iPhone, nøgler, guldkæde …): et produktfoto klippet fri (`udklip.py --hvid` for foto på hvid bund, ellers AI-udklip). Tilpas det til historien: skift skærmen på telefonen (se `nokia`-koden i index.html), kalenderdato, prisskilt.
4. **Penge:** de illustrerede danske sedler i `aegte-3d/tex.js` (`banknote(1000)` …), aldrig en 1:1-printbar kopi. De falder, vender sig (flip) og lander med skygge.
5. **Rapperen:** brugerens foto (`?foto=`) i polaroid eller lyskasse, eller udklip fra musikvideoen (`udklip.py --video mv.mp4 mappe --fra 12 --til 15`). Frames giver `videoLag()` i motor.js.
6. **Masken / "ingen ser mit ansigt":** vores egen glatte hvide 3D-maske (`objekter3d.js`, `mkMaske({stil:'neutral'})`). Den hænger i elastik på en nål og svinger. Vi kopierer ikke film- eller merch-maskers design.
7. **Våben og stoffer:** følg de faste regler i SKILL.md §3. Ingen våben på rigtige personer, intet blod på folk.
8. **Kendte figurer, film og spil:** lav vores egen version med eget navn, egen form og egne farver. Brug ikke deres plakater, logoer eller figurer.

**Google:** Google Billeder kan ikke nås automatisk herfra (ingen API, ukendt licens, og hosten er blokeret i miljøet). Find billedet på Google, gem det og send det til mig. Så bruger jeg det med `hent_billede.py --fil billede.jpg` (det bliver krediteret som "brugerens fil"). Ellers henter jeg CC- og public domain-billeder fra Commons og Openverse. Commons giver ofte 429: vent og prøv igen. `hent_billede.py` venter selv.

## 4. Kode (template/foto-25d/)

- **motor.js:** lag `{img, x, y, z, w, rot, a, s, loeft, glans, flip, filter, blur}`. Kameraet er `{x, y, zoom, rot, fokus, dof}`. `tegnLag()` tegner kastet skygge (fra `S.lys`), glans der glider, flip og dybdeskarphed.
  - `land()`: drop med hop.
  - `svaev()`: blid bevægelse.
  - `polaroid()`, `kant()`, `tape()`, `naal()`, `beskaer()`.
  - `spot()`: lampe (multiply + skær). `persienne()`: lysstriber. `stoev()`: støv i lyset.
  - Verden-koordinater er 1080-px. `projekter()` skalerer selv med `?scale=`.
- **objekter3d.js:** et lille three.js-lærred med alfa, hvor de få ægte 3D-ting renderes og lægges ind som et lag. Indtil videre er det masken. Siden skal have importmap til `../aegte-3d/lib/three.module.min.js`.
- **index.html (eksemplet):**
  - `TING`: tingene på tavlen, hver med `t` = landetid på nøgleordet.
  - `LINES` med `*nøgleord@tid*`, `SHK`.
  - `CAM`: nøglepunkter `[t, x, y, zoom, rot, ease]`. `TOP` holder tingen i fokus under teksten.
  - Whip med 6 delbilleder (motion blur).
  - `RYD()` rydder tavlen til sidst, så sidste frame = første frame (sømløst loop).
  - Finish: spot + persienne + støv + vignet + `FIN.grain` + tekst + outro + RAPFRADK.
- **Assets:**
  - `assets/` har nokia.png (Commons, public domain, frilagt) og lidl.png (Commons, public domain).
  - tank, bord, netto, ur og betalt er rene renders fra `aegte-3d/index.html?ren=1`. `?ren=1` slår tekst, outro og vandmærke fra, så sættet kan bruges som "fotos".
  - Kreditering står i `assets/KREDITERING.md`.

**Render:**
```
cd template
NODE_PATH=$(npm root -g) node aegte-3d/render3d.mjs stills . foto-25d/index.html UD 1.3 9.2 19.9 --scale .5
NODE_PATH=$(npm root -g) node aegte-3d/render3d.mjs video . foto-25d/index.html ud.mp4 --audio beat.wav --workers 4 --chunk 100
```
Lever med crf 25 (se SKILL.md §1.7), og slet `_frames` bagefter.

## 5. Brugte sæt (så næste edit får et nyt)

| Dato | Sang | Sæt | Note |
|---|---|---|---|
| 2026-12-20 | Eksempel "Hele historien" (egen tekst) | Opslagstavle med rød snor | Nokia med dansk skærm, Lidl-logo, polaroids, rykker, egen 3D-maske, faldende sedler, tilbagetræk |
| 2026-12-20 | Cizzo - 26 (56,8 s, 96 slag à 101 BPM) | Motorhjelmen om natten | Nummerplade "CIZZO 26", krom-nøgleord med lys-streg, nøgle, postkort, telefon (status/opkald), filmstrimmel, lighter der slukkes, TURBO S-emblem, FALSK-seddel, pakke med fragt-label, pose, pas + boardingkort, kalender 2026, spilleautomat 7→0, revisor-regnskab, X-polaroids, seddel-regn, forlygte-blink til loop. Kode: `videoer/cizzo-26/index.html` |

## 6. Faldgruber

- **Når billed-API'erne er lukket (429 på både Commons og Openverse):** byg tingene realistisk i kode (nøgle, telefon, pakke, pas, kalender, dokumenter, sedler fra tex.js) og lad siden tage rigtige fotos automatisk fra `assets/`, hvis de findes (se `videoer/cizzo-26/index.html`: `FOTO`). Bed brugeren sende fotos (Google, musikvideo).
- **YouTube-links** kan ikke hentes herfra. Bed brugeren sende musikvideoen som fil (fx skærmoptagelse), så klipper `udklip.py --video` rapperen ud.
- **Tempo:** librosa kan gætte 4:3 forkert (136 i stedet for 101). Tjek mod linje-afstanden (en rap-linje ≈ én takt) og autokorrelationen i flere BPM-bånd.
- **Ordtider:** sherpa-onnx whisper turbo (int8) giver ingen token-tidsstempler. Brug 1,6 s vinduer med 0,25 s skridt (`fine.py`) til linjestarter og takt-gitteret til at placere ordene.
- **Krom/lys-streg på tekst:** tegn ordet på sit eget lærred, før `source-atop` bruges. Ellers rammer lys-stregen hele billedet (hvide firkanter).

- **Alt for mørkt:** en lampe uden for billedet gør alt til omgivelseslys. Læg spot-centeret i skærmkoordinater (`x .36, y .42, r 1.05, amb ~rgb(74,68,72)`).
- **Teksten dækker tingen:** brug `TOP` (≈250 px), så tingen sidder under midten.
- **Loopet hopper:** ting, der ikke fandtes i frame 0, skal væk inden sidste frame (`RYD`).
- **Skalering:** brug ikke W/H-pixels til verden-positioner. Brug verden-px (1080-basis).
- **En kommentar sluger kode:** når en linje i en minificeret fil får `// kommentar`, bliver resten af linjen også kommentar. Masken forsvandt én gang af den grund. Læg kommentaren på sin egen linje.
- **Commons 429:** `api.php` giver ofte 429 gennem proxyen. `upload.wikimedia.org` med standardbredder (960/1280/1920) virker bedst. `thumb.wikimedia.org` er blokeret, så værktøjet skriver det om.
