# Grebene i referencerne, målt billede for billede

Skrevet 2026-12-23, efter at alle 16 videoer blev set igennem i tætte ark (og 24 øjeblikke billede for billede). Tiderne er sekunder i referencen. Koderne (R2, T1, U1 …) er de samme som i `reference-katalog.md`.

**Sådan bruges filen:** find idéen først (i sangen, se `idebank.md`), og hent så 4-6 greb herfra, der passer til den. Kopiér aldrig en hel video. Byggeklodserne til de fleste greb ligger i `template/ting/` (skilte, sedler, bil, maske, rude, kæde, seddeltæller, papirer).

## 1. Det, der går igen i de 16

1. **Ét billede bærer det hele**, og det kan siges på fem ord: "bagsædet mens byen kører forbi", "en rude med dug", "en YouTube-side fra 2012", "en mur man kigger over".
2. **Ordet og tingen rammer i samme billede.** Siges ALDI, skyder skiltet op på 0,17 s, og det er helt oppe, når ordet er færdigt.
3. **Det, der er landet, bliver liggende.** NØRREBRO-skiltet ligger stadig på siden nedenunder, ALDI står, mens Lidl kommer op, og sedlerne bliver til en bunke. Verden husker det, der er sunget.
4. **Tre til seks ting i hver scene lever for sig selv:** lyset, røgen, sedlerne, kæden, blinkende notifikationer. Personen kan stå helt stille.
5. **Rapperen er et foto i sin egen pose** (udklip, skærm, dias, skilt, projektion). Verden bevæger sig om ham. Hans ansigt og krop bliver ikke ændret.
6. **Teksten er også på tingene:** display, bon, vejskilt, mærkat, dug, tape, kalender.
7. **Slutningen sker i samme verden,** og det sidste billede er det første.

## 2. Målte tal

"Spring" er bratte billedskift. Længden er uden TikToks eget slutkort.

| Video | Længde | Spring (pr. minut, typisk afstand) | Lys 0-1 | Farvemætning | Helt sort / helt hvidt |
|---|---|---|---|---|---|
| U1 Carmon 47 | 28,8 s | 0 | 0,30 | 0,31 | 36 / 5 % |
| R13 Jalousi | 39,8 s | 13 (20/min, 0,8 s) | 0,75 | 0,16 | 2 / 47 % |
| R1 For Livet | 40,1 s | 25 (37/min, 1,2 s) | 0,15 | 0,41 | 72 / 2 % |
| R2 Gadepenge | 43,2 s | 64 (89/min, 0,6 s) | 0,31 | 0,31 | 32 / 10 % |
| R3 Frk. Escobar | 37,8 s | 18 (29/min, 1,7 s) | 0,24 | 0,42 | 43 / 6 % |
| T1 Branco Cypher | 48,2 s | 61 (76/min, 0,7 s) | 0,37 | 0,21 | 29 / 12 % |
| R5 Ukronede Konger | 47,3 s | 20 (25/min, 2,2 s) | 0,63 | 0,28 | 6 / 40 % |
| R6 2 Stepper Company | 25,5 s | 17 (40/min, 1,4 s) | 0,53 | 0,13 | 11 / 29 % |
| R7 Top Boy | 31,1 s | 34 (66/min, 0,8 s) | 0,41 | 0,09 | 13 / 16 % |
| R8 To telefoner | 21,0 s | 2 (6/min, 4,2 s) | 0,19 | 0,38 | 40 / 2 % |
| R9 Knokler hårdt | 40,8 s | 15 (22/min, 1,8 s) | 0,63 | 0,16 | 1 / 17 % |
| R10 Muren | 40,0 s | 24 (36/min, 0,8 s) | 0,47 | 0,23 | 3 / 12 % |
| R11 Holy Moly | 46,8 s | 0 | 0,70 | 0,09 | 9 / 63 % |
| R12 Blændet af Penge | 21,5 s | 0 | 0,29 | 0,20 | 13 / 5 % |
| S4 Højhuset | 13,3 s | 1 (5/min) | 0,21 | 0,34 | 31 / 3 % |
| S6 Never Sober | 65,3 s | 13 (12/min, 3,2 s) | 0,36 | 0,32 | 7 / 7 % |

**Det lærer vi af tallene:**
- **Vælg klipperytmen, før du bygger.** Tre videoer har ingen klip overhovedet (én lang tagning), og to har 75-90 i minuttet. Det midt imellem er sjældent. Lad `vaelg_stil.py` trække kameraet, og hold det hele vejen.
- **Farvemætningen er lav** (0,09-0,42), også i de farverige. Én accentfarve, og resten er gråt, creme, navy eller sort.
- **Enten lys eller mørk.** Halvdelen har over 28 % helt sort, og fem har over 17 % helt hvidt. Ingen er grå i midten.

## 2b. Referencerne mod vores egne (målt 2026-12-24)

15 referencer (sæt W) mod vores 10 seneste videoer, målt på 24 billeder pr. video i 288×512, med teksten på. `python3 stile/look_tjek.py` måler det samme på nye prøvebilleder.

| Mål | Referencerne | Vores 10 seneste | Grænse i look-tjekket |
|---|---|---|---|
| Ro: andel af billedet, der er en ens flade | 0,42 | 0,22 | mindst 0,25 |
| Farve: mætning gange lys | 0,093 | 0,175 | højst 0,17 |
| Detaljer: andel kanter | 0,075 | 0,103 | højst 0,12 |
| Antal tydelige farvefamilier | 1,5 | 2,0 | højst 3 |
| Lys (0-1) | 0,41 | 0,36 | ingen |

- Mest ved siden af var Piñataen: farve 0,34-0,37, fem farvefamilier og kun 0,14-0,17 ro. Den er flot til fest, men den må ikke være normalen.
- **Sådan kommer roen:** vælg én bund (papir, væg, sort, foto) og lad den fylde mindst halvdelen. Lad tingen komme ind, gøre sit og gå ud igen, i stedet for at stable ti ting. Sluk for alt bag teksten.
- **Sådan bliver farven rigtig:** læg hele billedet i én tone, og giv kun ét ord eller én ting accentfarven.

## 2b2. Lys, skygge og korn (målt 2026-12-24, efter "det er ikke den rigtige stil")

`look_tjek.py` måler nu også **lys og skygge**: hvor meget af billedet, der går blødt fra lyst til mørkt, som når en lampe rammer noget rigtigt. Midten af tallene for hver video:

| | Lys og skygge | Under grænsen (0,17) |
|---|---|---|
| De 16 referencer | 0,42 (fra 0,08 til 0,57) | 1 af 16 |
| De seks nye i `template/lys/` | 0,35 (fra 0,26 til 0,43) | 0 af 6 |
| De 12 flade idéer, brugeren sagde nej til | 0,13 | 8 af 12 |

Fire af de flade slap altså igennem. Tallet fanger det værste, men øjnene afgør det: *kunne det være et fotografi eller et klip fra en musikvideo?*

- **Lyset har en retning.** Én varm eller kold lampe fra siden, og en meget svagere i den modsatte farve. Aldrig jævnt lys.
- **Bunden er et rigtigt materiale:** asfalt, sand, vand, metal, træ, papir. Ikke en farve.
- **Kanterne bliver mørkere**, og det lyseste sted er dér, hvor ordet eller tingen er.
- **Kornet er fint og svagt.** Vores første forsøg havde halvanden gang så meget som referencerne.
- **Teksten er med i scenen:** den har en blød skygge på det, den står foran, og en smule struktur. Den er ellers helt ren.

## 2b3. Tre af dem genskabt side om side (2026-12-24 aften, efter "lav PRÆCIS sådan i den stil som videoerne")

Målt i 576x1024 og ganget op til 1080x1920. Hele listen med mål og fælder står i motorernes egne README-filer.

| Reference | Motor | Det, der skal ramme for at ligne |
|---|---|---|
| R2 Gadepenge | `template/lys/projektor/` | kæmpe varm sort-hvidt ansigt på sort, nyt billede og hårdt klip pr. linje, Saira 800 strakt til samme bredde, stråler ned under ordene, linse med lys |
| R7 Top Boy | `template/lys/fotokopi/` | varmt gråt papir med revet sort kant, 45-graders raster på 8,6 px, hvid saksekant, lampevæg, laps i hvid, sort og neongul, lysbånd og revne som overgang |
| R11 Holy Moly | `template/lys/lysbord/` | hvid lysplade, 35 mm-strimler og dias, lup med sort ring der forstørrer 1,5 gange, rød fedtstift, sort Anton med ét rødt ord, zoom ud over hele bordet til sidst |

**Alle 16 er nu genskabt som klip på 10 sekunder** (2026-12-25): farver, skrift, det faste i billedet og skiftene for hver af dem står i `references/de-16.md`, og koden er `template/lys/de16/`.

**Sådan blev de ramt på få forsøg:** (1) fire fulde billeder fra referencen og et tæt ark på 48 billeder af én overgang, (2) mål på kanter, afstande og farver i px, (3) ét prøvebillede lagt *lige under* referencens i samme størrelse, (4) først derefter resten af scenerne.

## 2c. Hvordan de er bygget (talt op 2026-12-24)

Tabellen står i `reference-katalog.md`, sæt X. Kort sagt: 16 referencer bruger ti forskellige former, og ingen af dem er "ét sted, hvor hvert ord bliver til en ting", som 9 af vores 14 seneste var. Lodtrækningen trækker derfor en form, og formen bliver bestemt **før** materialet: en tæller, en søgning og et portræt bliver tre forskellige videoer, også hvis alle tre er papirklip.

## 3. Teksten (ens i næsten alle)

- **Plads:** ordene i y = 13-35 % af højden. Noten (sort label) i y = 64-71 % i de første 2-4 sekunder. Nogle har noten i 15-26 %, når motivet er i bunden.
- **To størrelser:** småord i en lille kursiv serif eller tynd grotesk, og ét kæmpe nøgleord i smal, fed skrift i accentfarven.
- **Næste ord står svagt** (15-25 %) i 0,05-0,1 s, før det synges.
- **Nøgleordet lander:** kommer ind 1,3-1,6 gange for stort og sløret, og falder på plads på ca. 0,1 s. Ingen fjedring bagefter, kun et lille kamera-ryk.
- **Gammel linje væk på 0,1 s** (ton ud, eller glid 3 % op).
- **Bryd teksten på noget i scenen:** delt sort/creme over en lyskant (T1), skåret i strimler ved slaget (S4), foto inde i bogstaverne (R2), skrevet i duggen (R9), brændt af i kanten (R3).
- Bandeord med stjerne, når videoen skal ud på TikTok: F*CKING. Gambling-ord: L*TTO.

## 4. Grebene, ét for ét

Hver linje: hvad der sker → tiderne → hvad det kan bruges til.

### Ting, der dukker op på ordet
- **Skilt på pind (R10):** ALDI skyder op bag muren på 0,17 s (4,33 → 4,50) lige på ordet, Lidl det samme ved 6,0. Pinden giver et lille svaj. Begge bliver stående, til linjen er slut. → butikker, bydele, navne. Kode: `ting/skilte.py: paa_pind()`.
- **Byskilt som klistermærke (R5):** gult skilt NØRREBRO toner ind på 0,1 s på ordet, markøren klikker, en hånd griber skiltet og slipper det på siden nedenunder, skævt og ca. 55 % stort. Dér bliver det. Næste sted får sit eget skilt og et nyt foto af gaden. → alle steder. Kode: `ting/skilte.py: byskilt()`, `gadeskilt()`.
- **Skilt i vejen (U1):** "47" er selve tallet på det grønne vejskilt, bilen kører under. → tal, årstal, postnumre. Kode: `ting/skilte.py: vejskilt()`.
- **Kæden (U1):** falder ned om halsen på 0,1 s, svajer to gange og glimter på slaget. Guldglimtet løber videre gennem bogstaverne. Kode: `ting/kaede.py`.
- **Uret (U1):** synker langsomt gennem turkis vand med bobler, viserne går. Kode: `ting/kaede.py: ur()`.

### Penge
- **Regn i kabinen (U1):** flade sedler drejet i 3D, nogle set helt fra kanten, så de er en streg. Forskellig fart og størrelse, nogle foran personen og nogle bag. Korn og skygge.
- **Stive sedler (R10):** 6-8 stk. falder skråt med skygge og langsom drejning (18,2-20,5).
- **Buer (R12):** 1-3 ad gangen krydser billedet på 0,3-0,5 s i en bue med sløring og lys kant, mens tallene på standeren løber.
- **Lapper der tælles (T1, 28,1-30,8):** en figur står i en svag cirkel. Tre sedler lander hver tiendedel, store, drejet ±30° og med skygge. Et skilt tæller: "1 LAP | 1.000 kr." → 4 → 10 → 24 → 41 → "42 LAPPER | 42.000 kr." Når den sidste lander, zoomes der ud på 0,1 s, så hele bunken ses. Derefter pisk ned i baglommen, hvor de vifter ud på "LOMMEN".
- **Penge der vokser (T1):** stablen ved blokken bliver én etage højere pr. linje, mens cyklen bliver til knallert og så til Mercedes.
- **Øjne i sedlen (R2):** personens øjne ses i felterne på 1000-sedlen.
- **Automaten (vores egen, brugeren 2026-12-23):** Danske Bank, kortet ryger ind på 0,38 s, fire prikker i pinkoden, beløbet bliver gult, og sedlerne kommer ud én ad gangen med 0,11 s imellem. Kode: `ting/automat.py`.
- Kode til det hele: `ting/seddel.py` (seddel der bøjer og flyver, regn, bunke, vifte), `ting/seddeltaeller.py` og `ting/udklip.py` (mønter og hævekort).

### Bilen
- **Mercedes i videoens stil (T1, 24,2-25,7):** døren med skiltet JOBCENTER drejer på 0,17 s, og på bagsiden står stjernen. Bilen (sort, tre toner, hårde højlys) glider ind fra højre på 0,25 s. På "MERCEDES" lander ordet, stjernen tændes, forlygterne blinker med glimt, og der kommer lys på gulvet. 0,2 s senere er vi helt tæt på bildøren, og i ruden ses næste scene, som vi går ind i.
- Kode: `ting/bil.py`: samme bil i 19 materialer med det ægte logo på gitter, hjelm og hjul (Mercedes, BMW, Audi og alle andre mærker). `udklip.ting(c, 'mercedes')` er det rigtige foto, også i 12 stile. `maerker.drej` drejer stjernen i 3D.

### Ruden, vandet og hånden
- **Hånden tørrer (R9):** et skråt bånd tørres på 0,15 s, det skarpe foto kommer frem bag, og der sidder dråber på kanten.
- **Fingerskrift (R9):** hvert bogstav tegnes på 0,05-0,1 s, og bagefter løber der dryp ned fra det.
- **Ringe ved slag (R9, 33,4-35,2):** knytnæven banker på glasset på slagene, og hvert slag sender en våd ring ud på 0,25 s. Svage spor bliver.
- **Hul i duggen som overgang (R9):** et lille klart hul vokser på 0,25 s med ujævn dråbekant, til det fylder alt. Nu står teksten på det klare glas.
- **Vandet stiger (U1):** ruden fyldes med turkis på 0,4 s på "drukner", teksten bliver turkis, uret synker, og vandet løber ud igen.
- Kode: `ting/rude.py` (dug, finger, hånd, dråber, ringe, vandstand).

### Masken
- **Rulles op/ned (R7):** hue-kanten glider ned over ansigtet på 0,25 s (1,77-2,00), øjenslidsen åbner på 0,17 s, og på "ruller" fejer et lysstrøg hen over strikkens V-masker i kolonner på 0,35 s, to gange. Kameraet skubber langsomt ind.
- Masken er tegnet strik oven på fotoet (tydeligt strikket, ikke et ægte billede af en maskeret person). Kode: `ting/maske.py`.

### Papir, mur, persienne, tryk
- **Brænder (R3, 11,3-12,8):** et pas brænder fra højre mod venstre langs en ujævn glødende kant på 0,8 s. Bløde gnister foran. Kode: `ting/papirer.py: braend()`.
- **Rives (R10, 30,7-31,0):** først en stiplet klippelinje, så rives toppen af på ordet, og der er sort papir med hvid revet kant bagved. Kode: `ting/papirer.py: riv()`.
- **Bonen (R6):** kører ud af kasseapparatet på 0,7 s med klokkeslæt, "TAK FOR BESØGET", stregkode og beløb. En rød ring tegnes om klokken.
- **Breve (S6, 2,0-3,1):** inkassobrev, RYKKER og gul P-afgift "510 KR." stiger op bag figuren på 0,6 s og drejer udad. På "FORSVINDER" splintres de én efter én som glas på 0,2-0,3 s.
- **Muren (R10, 23,1-23,95):** sten lægges én pr. 0,1 s i to rækker. De dukker sig bag den på "LAY LOW".
- **Persiennen (R13, 6,8-8,3):** lyse lameller bliver tyndere lige før ordet, lukker på 0,1 s til helt flade på "JALOUSI", står 0,3 s og åbner på 0,17 s.
- **Kalenderen (R8, 2,4-5,1):** bladene 8 → 9 → 10 → 11 → 12 drejer væk hurtigere og hurtigere, og en rød ring tegnes om 12 på 0,15 s på "RAMT".
- **Projektoren (R2):** fotoet er projiceret i bogstaverne på et lagen, der bugter sig. Øjnene kigger ud gennem hullerne. På SOLSKIN bliver lyset gult med persiennestriber, 0,5 s senere er halvdelen blå regn på DÅRLIG.
- **Luppen (R11, 14,9-16,4):** sort ring med bred glaskant. Bordet piskes forbi under luppen på 0,3 s, og en rød fedtstift-ring tegnes om det rigtige billede på 0,2 s på ordet.
- **Skoen (R6, 5,4-6,5):** kommer ovenfra og lander på 0,17 s. Næste scene er skiftet ind, mens skoen dækkede.

### Overgange, der gemmer klippet
1. Døren: noget drejer om en lodret akse på 0,17 s, og bagsiden er næste scene (T1).
2. Ruden/skærmen/bogstavet: næste scene ses lille indeni og vokser til fuld skærm på 0,3 s (T1, R8).
3. Skive bliver til skive: diskettens nav bliver månen på 0,2 s, og resten toner væk på 0,15 s (R1).
4. Benet, hånden eller bilen dækker billedet, og der skiftes bagved (R6).
5. Pisk op eller ned med lodret sløring på 0,15-0,3 s, og noget følger med ned (R1, T1).
6. Rullen: siden rulles op som papir på 0,2 s (R5). Skakbræt-ternene på 0,2 s (R5).
7. Dyk ned i en skærm, bliv sløret, kom ud i en gade set oppefra (R8).
8. Sedlen eller papiret flyver tæt forbi og dækker alt i 2-3 billeder.
9. Duggen tørres (R9), persiennen lukkes og åbnes (R13), lyset slukkes og tændes.
10. Lyskegle, silhuet eller skygge bliver til noget andet i samme form.

**Regel:** aldrig den samme to gange i træk, og mindst seks forskellige i en video med klip.

### Loops, der virker
- Tælleren nulstilles (R12). Duggen kommer tilbage (R9). Siden går tilbage til startbilledet med play-knap (R5). Døren åbner til den dør, det hele startede med (T1). Kameraet zoomer ud over hele bordet og ind igen (R11). Ud ad vinduet igen (S4). Tilbage til coveret (S6).

## 5. Rapperen: sådan er han med

| Rolle | Hvor | Husk |
|---|---|---|
| Udklip der står stille, verden kører forbi | U1, R5, R10 | tynd hvid kant (3 px) eller blød skygge; samme lys som scenen (farv lys og mørke) |
| Portræt trykt på en ting | R12 (skiltet), R2 (sedlen, plakaten), R11 (dias) | sort-hvidt eller to farver, korn |
| Projiceret eller i en skærm | R2, R5, R8 | må gerne være lav opløsning, når skærmen er grunden |
| Bag noget | R9 (dug), R13 (persienne), R7 (tremmer) | han kommer frem på ordet |
| I dele: øjne, hænder, profil | R2, R7, R9 | øjnene er stærkest |
| Slet ikke | R3, T1, S4, S6 | en tegnet figur i stedet |

**Grænserne:** han er tydeligt et billede (udklip, tryk, skærm, projektion) i sin egen pose. Han bliver ikke klippet realistisk ind på et kendt sted eller sammen med folk, han ikke var sammen med. Ansigt, krop og handling ændres ikke. Aldrig våben eller stoffer i hånden på ham. Masker, kroner og kæder er tydeligt tegnet, strikket eller klippet i papir.

**Hvor kommer billederne fra:** `python3 stile/link.py LINK mappe` (tre billeder fra musikvideoen), rapperens covers i høj opløsning (Deezer/iTunes), eller brugerens egne klip. Se `rapper-og-musikvideo.md`.

## 6. Coveret: fire roller (brugeren 2026-12-23, rettet 2026-12-30)

`python3 stile/vaelg_stil.py` trækker rollen. Coveret styrer det hele **ca. hver 6. gang** (brugeren 2026-12-30 med Molo – Udsigt: "så den laver stil fra sang coveret ligesom her"), og resten af gangene ikke.

| Rolle | Sådan |
|---|---|
| **Slet ikke** | Videoen har sin egen verden. Coveret bruges ikke, eller kun til at finde rapperen. |
| **Farverne** | Tag 2-3 farver fra coveret (`link.py` skriver dem), og lad idéen være en helt anden. |
| **Coveret som en ting** | Et billede af coveret er med ét eller to steder: som plade i en jukebox, plakat på muren, notifikation på mobilen, klistermærke på bilen, forside på en avis, dias på lysbordet. Eller kun som første og sidste billede (S6 Never Sober gør præcis det). |
| **Hele stilen** | Coveret bliver til hele verdenen: dets ting er hovedpersonerne, dets bund fylder skærmen, og ordene bliver skrevet i dets eget materiale. Ca. hver 6. video, og aldrig hvis en af de sidste 3 var det. **Opskrift, mål og værktøj: `template/lys/cover/README.md`.** (Ældre eksempler: Den røde tråd, Knoglefolket.) |

Viser coveret en nøgen person, vises det aldrig råt.
