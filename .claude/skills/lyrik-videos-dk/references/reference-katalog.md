# Reference-katalog: hvilken video viser hvad

Brugerens 34 referencer: V1–V5 og N01–N29 (N28 = N15). Fulde noter og kontaktark ligger i repoet under `traening/referencer/` (`NOTER.md`, `ark/`). De er alle edits fra andre skabere: kopiér aldrig deres figurer, watermark eller handles (MusikFraFloor, @404musikdk). Brug kun grammatikken.

## Scene-typer → reference → vores opskrift

| Scene-type | Reference (tid) | Hvad der sker i referencen | Vores kode |
|---|---|---|---|
| Lyskegle som scene | N21 | Sort bund, diagonal creme lyskegle; tre høje figurer i trenchcoat og hat går i lyset med skygger | `piktogram-noir.html` `sAB` |
| Lys → billygte | N21 | Keglen glider/klapper ned og bliver forlygtens kegle; rød cabriolet kører ind | `sAB` (morph af keglens hjørner) |
| Bold rulles ind og sparkes | N21 | Fabrik med skorstene (røde ringe, røg); bold ruller, spiller sparker | `sC`, `ballC`, `player` |
| Mand → røg → cigar | N21 | Klo-skyggemand bliver grå og kornet, opløses i røg; røgen kommer fra en cigaret i et askebæger | `sDE` (`smokeFill`, `FIN.plume`, morph) |
| Kort folder ud i lyset | N21 | Lyset åbner sig, Italien-kort i rødt vokser | `sDE` + `denmark()` |
| Speedometer 250 | N21 | Speedometer vokser, nål til 250, fart-streger | `sF`, `speedo()` |
| Delt sort/hvid tekst | N21 | Ord der står over keglens kant er halvt hvidt og halvt sort | `FIN.lumMask` + `textPass` |
| Hjerte-lås med øje | V3 (start) | Rødt 3D-ekstruderet hjerte med plade, skruer og nøglehul; øje kigger ud | `lyrik-showcase.html` `heartLock` |
| Rapper med mikrofon | V3 | Zoom ud: rapper i ternet jakke, baglæns kasket, solbriller, mikrofon; skygge på murstensbue; hjertet på brystet | `s2`, `rapper`, `wall`, `silShadow` |
| Hjertet åbner i 3D → døre | V3 | Zoom ind i hjertet, det drejer og åbner; koncentriske hjerter → korridor af røde/grå/creme døre der åbner sig | `heartLock({open,morph})`, `s3` |
| Billedramme / lampe-portal | V3 | Billedramme med lampekegle som portal til næste scene | (ikke bygget endnu: brug `light()` + ramme) |
| Sedler, bundter, tal-skilt | V3 | Illustrerede 1000-kr-sedler, stakke, skilt "38 LAPPER 38.000 kr." | `s7`, `note`, `bundle` |
| YouTube 2012 | V4 | Side med afspiller, note-pille "Kan du huske, da man så lyrics sådan her?", gule pop-up-skilte med X, MS Paint, Google autocomplete, Street View, udklippede fotos | `s4`, `player`, `ytWord` (+ `stil-kit.html` til XP/BSOD) |
| Diskette → sol/måne → by | V5, N07 | Cover/diskette på mørk bund med ætsede bølgelinjer; skodden glider, navet bliver hvid måne/sol; realistisk ætset København (kanal, vindue, roser) eller figur på tag | `s1`, `floppy`, `hub`, `city()` (3D pop-up-kanal), `ENG` |
| Projektor med fotos | N10 | Projektor i mørkt rum viser rigtige fotos og grafik; tinte-split; vinyl, knust glas | `s5`, `projImg` |
| Landkort med rute | N07 | Danmarkskort med rød stiplet rute (Lolland → Skagen) | `denmark()` + stiplet path med `setLineDash` |
| Partikler → form | V2 | Slik strømmer ud og lægger sig som et kranie | `stil-kit.html` `candies[]` (stil-overgange) |
| Sko-tramp-wipe | V1 | Kæmpe sneaker træder ned, shake + støv, skub ind i det sorte | `stil-kit.html` `segPikto` |

## Overordnede mål (målt)

- 576×1024, 30 fps. Ny scene hvert 1,3–2,5 s i piktogram-stilene. Lange tagninger i streg- og nat-stilene.
- Tekst i den øverste zone (y 8–35 %). Småord i italic serif, nøgleord i Anton (rødt eller stilens accent).
- Finish-tal pr. video: `traening/referencer/finish_scan.txt` (sort-niveau, korn, vignet, kant-skarphed).

## Sæt R: 13 referencer om variation (sendt 2026-12-21, to gange, og igen 2026-12-23)

Brugerens pointe: hver edit har sin EGEN idé og sit eget medie. Nogle bruger ægte fotos eller rapperen fra musikvideoen, andre er helt tegnede, og penge kan være én seddel i 3D tegnet i stilens udtryk. Kopiér ikke en reference; lav en ny idé i samme ånd. (Referencerne har kontoens eget vandmærke og TikTok-slutkort; de kopieres aldrig.)

| # | Sang (fra videoen) | Idé / verden | Medie | Rapper vist? | Penge / ting |
|---|---|---|---|---|---|
| R1 | Ukendt Kunstner – For Livet | Mørk navy streg-by i stik, diskette som start/slut, gult vindue, røde roser, gul telefon | Tegnet streg + ét foto i vinduet | Ja, foto i et vindue | Telefon, lyskegle |
| R2 | Mellemfingamuzik ft. Gilli – Gadepenge | Projektor/lyskegle på sort med glødende kondenseret tekst | Sort-hvide fotos i lyskeglen, halvtone | Ja, mange fotos | 1000-kr-seddel med et ansigt i, sparegris-silhuet |
| R3 | (Frøken Escobar) | Grøn ild/røg-ånder: personer lavet af grøn flamme, gnister, spejling | Glød/partikler | Som flamme-figurer | Dankort i 3D ("FRK ESCOBAR") |
| R4 | (Ti år gammel / Hjertet) | Fladt illustreret billedbog i sort/creme/rød, dreng i stribet trøje, døre, Mercedes-stjerne | 2D-illustration, ingen fotos | Ja, tegnet | Seddelbundt tegnet |
| R5 | Ukendt Kunstner ft. Gio – Ukronede Konger | YouTube 2012 med pop-ups, WordArt, MS Paint | Skærmbillede-collage + udklippet rapper | Ja, udklip | Pop-up-vinduer |
| R6 | BigX – 2 Steppers | Japansk plakat: creme, sort, rød cirkel, silhuetter | 2D/2,5D flad grafik | Som silhuetter | Kvittering, kasseapparat, iPhone |
| R7 | Wesmo – Top Boy | Sort-hvid xerox/halvtone-collage, neongule mærkater, løsesumsbogstaver | Fotocollage med hvid kant | Ja, udklip | Pladespiller, kassettebånd |
| R8 | 5ifty5ive – BigBro 2 telefoner | Mørkt bord set ovenfra: to telefoner (Nokia + iPhone), patronhylstre, bil ovenfra | Realistisk 3D | Nej | Låseskærm med notifikationer |
| R9 | (Gilli – undervurderet sang) | Dugget brusevæg: rapperens ansigt kigger frem gennem tørrede striber, håndskrift i duggen, dryp | Foto bag glas + tegnet tekst | Ja, bag glasset | Ægte sedler, lønseddel |
| R10 | DC ft. Jamsika – Hele blokken | Musikvideo-frames klippet ud foran en murstensmur | Udklippede video-frames (bevægelse) | Ja, filmet | ALDI/LIDL-skilte, våben-udklip |
| R11 | J-Mix ft. Hakeem – Holy Moly | Hvid bund med filmstrimmel og rund linse/lup, der viser musikvideoen; ting i linsen | Video-frames i linse + udklip | Ja, filmet | Kobe-trøje, basketball, Eiffeltårn |
| R12 | Jamaika – Blandet af penge | Tankstander, hvor kr/liter-displayet tæller op; rapperens s/h-foto som skilt | Realistisk 3D + foto | Ja, foto | Sedler flyver, kvitteringer, Guy Fawkes-maske |
| R13 | ICEKIID – Jalousi (sendt 2026-12-23) | Persienner: lys og skygge på en væg og en vindueskarm, en iPhone hvor klokken går fra 18.47 til 18.49; ordspil på "jalousi" | Fotorealistisk rum og ting | Nej | iPhone |

Fællestræk: én stærk verden pr. sang, kondenseret fed tekst (eller en stil-egen skrift: håndskrift, løsesum), ord-slam på beatet, CTA LIKE/FØLG/SKRIV i stilens eget udtryk.

**Målt 2026-12-23:** note-label de første 3-4 s (evt. med kunstner og titel i lille skrift under), tekst i smal fed grotesk, creme på mørkt eller sort på lyst, hele linjen kommer ord for ord med det næste ord svagt synligt, én accentfarve til nøgleordet, langsomt kamera i samme rum og hårde skift på slaget. Outro: LIKE "hvis den ramte", FØLG "for mere", SKRIV "hvad du synes" og "ønsk det næste nummer", altid som ting i samme verden.

## Sæt S: 16 referencer (sendt 2026-12-23 kl. 09:29 UTC)

Brugerens ord: "Du skulle ikke lave 3D hele tiden, du skal lave en ny og god og kreativ idé for hver gang". Fem er gengangere fra sæt R (R5, R8, R10, R12, R13). De nye:

| # | Sang (fra videoen) | Idéen i én sætning | Billederne er lavet af | Små "rigtige" tekster og vittigheder |
|---|---|---|---|---|
| S1 | BigX (nat) | En kæde af ting, hvor hver ting åbner til den næste | illustreret, kornet nat | Louis Vuitton → Eiffeltårnet → roulette → dør med tre silhuetter → håndjern → "11 ÅR" → polaroid → vifte af 1000-kr. "PARA" |
| S2 | MAS – U-Vending | Rapperen står stille i midten, og verden vender omkring ham | ét halvtone-udklip af rapperen på sort + hvide streger | seddeltæller, bonprinter "BESTILLING #16", dækspor der laver en U-vending |
| S3 | Baby (seng) | En seng set oppefra deles i to og driver fra hinanden | navy streg | – |
| S4 | BigX (højhus) | Et højhus om natten, hvor vinduerne fortæller | illustration | tællestreger, "Ingen signal", BINDEGAL skåret i skiver |
| S5 | Certi – MHMM | Skilte og piktogrammer | creme, sort og ét rødt | – |
| S6 | D1MA – Never Sober | Samme figur, byen bag ham skifter | tegnet avatar + neonby | – |
| S7 | 5ifty5ive – Paris | Alt sker på et cafébord | fotoagtige ting set oppefra | regningen er teksten, kranie af Smarties, Benzema 9 |
| S8 | Ukendt Kunstner – Hele Dagen | En dags ting på række | navy streg + udklip | diskette, Cillit Bang, lagkage af sedler, kort Lolland → Skagen |
| S9 | BigX – 60's | 1960'erne som papirklip | gamle fotos og papir | Lincoln, barberblad, stempel "1957" |
| S10 | (rødt hjerte) | Alt er mørkt papir undtagen ét hjerte | mørkt papirklip | – |
| S11 | Ukendt Kunstner – Mand over bord | Kameraet går under bordet og ned i havet | navy streg | – |

## Sæt T: 14 referencer (sendt 2026-12-23 kl. 09:43 UTC)

Brugerens ord: "Kun nogen få gange at 3D skal være der … så der 3D kun nogen gange, men ikke mange gange." Gengangere: R1 (For Livet), R2 (Gadepenge), R3 (Frk. Escobar), R4, R5, R6 (2 Stepper Company), R7 (Top Boy), R9 (Gilli – Knokler Hårdt), R10 (Jer). De nye:

| # | Sang (fra videoen) | Idéen i én sætning | Billederne er lavet af | Små "rigtige" tekster og vittigheder |
|---|---|---|---|---|
| T1 | Branco – Cypher #3.5 | Et rødt hjerte med nøglehul er døren til alt | graphic novel, ét rødt | S-tog, "42 lapper" |
| T2 | Danjoo x Lil Hawaii | En spraydåse maler hele teksten på en betonvæg | foto af væg + spray | – |
| T3 | Ukendt Kunstner – Feelings | En gade i blæk under en kæmpe fuldmåne | sort-hvid blæk | – |
| T4 | Madeline Jade – Alright | Sommer klippet i papir og filt | papir og filt | hvid Mercedes |
| T5 | (natkørsel) | Vi kører bag en sort bil hele vejen, og teksten står på vejen | navy streg | – |
| T6 | Dahaa – Klik | Skilte og piktogrammer | creme, sort og ét rødt | – |

## Sæt U: 16 referencer (sendt 2026-12-23 kl. 17:29 dansk tid)

Brugerens ord: "Kan du se, han bruger f.eks. musikvideoer eller billeder af rapperen, det er også sådan, du skal gøre … du gør det fint nok godt nu … hvis han sagde Lidl, så kommer der et Lidl-skilt op, eller Netto … hele tiden nye stile og nye idéer … behold som du gør nu, men tilføj noget mere." Femten er gengangere: R1 (For Livet), R2 (Gadepenge), R3 (Frk. Escobar), R5 (YouTube 2012), R6 (2 Steppers), R7 (Top Boy), R8 (2 telefoner), R9 (Gilli bag glasset), R10 (DC: muren), R11 (lup på lysbord), R12 (benzinstander), R13 (Jalousi), S4 (højhuset), S7 (Paris), T1 (Branco: hjertet og dørene). Den nye:

| # | Sang (fra videoen) | Idéen i én sætning | Billederne er lavet af | Små "rigtige" tekster og vittigheder |
|---|---|---|---|---|
| U1 | Carmon – 47 ("Den her er til dig RemonGhide") | Rapperen sidder stille på bagsædet, og alt i teksten sker i bagruden bag ham | udklippet foto af rapperen + tegnet, levende bagrude | vejskilt "47", guldkæde og Rolex dingler ned foran ruden, ruden løber fuld af vand på "drukner", bilen kører ned i p-kælderen på "bunden", lilla 500-sedler blæser gennem kabinen, seddeltælleren tæller til 47, banner på broen |

**Det, brugeren selv peger på:**

1. **Rapperen er med**, som foto, udklip eller filmet (R2, R5, R7, R9, R10, R11, R12, U1). Kun ansigtet eller øjnene er nok: en stribe gennem duggen, en firkant i lommen, et portræt over benzinstanderen.
2. **Ordet kommer op som tingen selv, på ordet:** ALDI- og Lidl-skilt på pinde bag muren (R10), 1000-kr-sedler der regner (R2, R9, R10), gult gadeskilt NØRREBRO, GALGEBAKKEN og AARHUS V over et gadefoto (R5), sort Mercedes tegnet i stilens egne farver (T1), Maybach (R7), tommy gun på muren (R10).
3. **En fysisk hændelse er selve effekten:** hånden tørrer duggen af, og ansigtet kommer frem (R9), masken strikkes op over ansigtet række for række (R7), muren bygges sten for sten (R10), kæden på cyklen driver rundt om hovedet (R5).
4. **Materialerne er vidt forskellige:** papirklip, xerox med tape, dugget glas, lysbord, persienne-skygge, streg, neonild, hjemmeside. Aldrig samme to gange.
5. **Kvitteringer, breve og skærme** bærer små rigtige tekster (rykker, lønseddel, "Ingen signal", "4 ubesvarede opkald").

## Sæt V: 16 referencer (sendt 2026-12-23 kl. 19:23 dansk tid), set billede for billede

Alle 16 er gengangere, og derfor blev de denne gang målt i stedet for bare set: U1, R13, R1, R2, R3, T1 (= R4), R5, R6, R7, R8, R9, R10, R11, R12, S4 og S6. **Tallene og grebene med tider står i `reference-teknik.md`.** Når brugeren sender de samme videoer igen, er det, fordi videoerne skal ligne dem mere, ikke fordi de skal beskrives igen.

Brugerens ord: "… der er f.eks. paper cut, der er f.eks. sådan realistisk stil, noget der er sådan lidt træ-agtigt … det der med glasruden … en rigtig hånd … YouTube-video … hvis han siger Nørrebro, så kommer der Nørrebro … den der ruller sådan en maske op på ham, det ser bare godt ud … Mercedes … i den stil, men hele tiden nye stile og nye idéer … du skal ikke hele tiden bruge coveret … men jo, du må godt bruge coveret i videoen, du må godt sætte et billede af coveret."

| Det, brugeren peger på | Reference | Greb i `reference-teknik.md` | Kode |
|---|---|---|---|
| Lidl- og Netto-skilte på ordet | R10 | skilt på pind | `template/ting/skilte.py` |
| Nørrebro, når det siges | R5 | byskilt som klistermærke | `template/ting/skilte.py` |
| danske penge, der ligner rigtige i 3D | U1, R10, R12, T1 | regn, stive sedler, buer, lapper der tælles | `template/ting/seddel.py`, `seddeltaeller.py` |
| Mercedes i videoens stil | T1 | bilen glider ind, stjernen tændes | `template/ting/bil.py` |
| glasruden og den rigtige hånd | R9 | hånden tørrer, fingerskrift, ringe ved slag | `template/ting/rude.py` |
| masken, der rulles | R7 | rulles ned, øjnene åbner, lysstrøg i strikken | `template/ting/maske.py` |
| papirklip, træ, realistisk | T1, R6, R10 | overgange, der gemmer klippet | `template/ting/bil.py` har materialerne |
| YouTube-siden | R5 | skilte der klikkes, rul, kommentarer | `lyrik-showcase.html` s4 |
| rapperen fra musikvideoen | R2, R5, R7, R9, R10, R11, R12, U1 | §5 "Rapperen: sådan er han med" | `rapper-og-musikvideo.md` |
| coveret kun nogle gange | S6 | §6 "Coveret: fire roller" | `stile/vaelg_stil.py` |

## Sæt W: 15 referencer og 1 billede (sendt 2026-12-24 kl. 07:59 dansk tid)

Brugerens ord: "Du skal huske altid at lave en ny stil og ny idé for hver edit. Jeg føler lige nu, du laver bare 3D hele tiden … du skal lave sådan forskellige type nye idéer og stil ligesom de her." Alle 15 er gengangere. Billedet er kanalens story om Carmon – 47 (U1). Denne gang blev de lagt ved siden af vores egne 10 seneste videoer og målt (tallene står i `reference-teknik.md` §2b).

**Læg mærke til kolonnen "Ser ud som": 15 videoer, 15 forskellige udseender, og kun tre ligner 3D.** Sådan skal rækken af vores egne videoer også se ud.

| # | Video | Ser ud som | Udseende i lodtrækningen |
|---|---|---|---|
| 1 | R13 Jalousi | skygger fra persienner på en varm, tom væg | lys |
| 2 | R1 For Livet | creme streg på navyblå med gult og rødt | streg |
| 3 | R2 Gadepenge | kæmpe sort-hvide fotos i lyset fra en projektor | rapper-foto |
| 4 | R3 Frk. Escobar | grøn ild på sort | lys |
| 5 | T1/R4 Branco Cypher | flad tegneserie i creme, sort og rød | flad-grafik |
| 6 | R5 Ukronede Konger | YouTube-siden fra 2012 med fotos klistret på | skaerm |
| 7 | R6 2 Stepper Company | sorte piktogrammer på creme | flad-grafik |
| 8 | R7 Top Boy | xerox-collage med tape og neongule mærkater | tryk-papir |
| 9 | R8 To telefoner | to telefoner på et mørkt bord | 3D |
| 10 | R9 Knokler hårdt | et foto bag dugget glas | foto-ting |
| 11 | R10 Muren | en udklippet gruppe bag en murstensmur | rapper-foto |
| 12 | R12 Blændet af Penge | en benzinstander om natten | 3D |
| 13 | R11 Holy Moly | dias og filmstrimler på et hvidt lysbord med lup | rapper-foto |
| 14 | S6 Never Sober | en tegnet figur med neonby bagved | flad-grafik |
| 15 | S4 Højhuset | et tegnet højhus om natten | flad-grafik |

**Det, de gør, og som vores seneste videoer ikke gjorde:**
1. **Ét stærkt billede.** En til tre ting ad gangen og en rolig bund. I snit er godt 40 % af billedet én ens flade.
2. **Næsten ingen farve.** Sort, hvid eller creme og én accentfarve (i snit 1,5 farvefamilie pr. billede).
3. **Rapperens rigtige foto fylder meget** i 7 af 15, og det er sort-hvidt eller i én tone.
4. **Teksten er stor og alene** i øverste tredjedel. Der ligger ikke ting bag den.
5. **Fladt eller fotografisk.** Dybden kommer af lag, skygger og bevægelse, ikke af blanke, runde ting i et rum.

## Sæt X: 16 referencer (sendt 2026-12-24 kl. 09:04 dansk tid)

Brugerens ord: "Så for hver ny edit, så laver du en ny stil og ny idé ligesom de her videoer i går, sådan nogle her: helt nye idéer og ny stil." Alle 16 er gengangere. Denne gang blev de lagt op efter, **hvordan de er bygget**, ved siden af vores egne 14 seneste.

| Form | Referencerne (16) | Vores 14 seneste |
|---|---|---|
| portræt: én person fylder billedet hele vejen | U1 Carmon 47, R10 Muren, S6 Never Sober | 0 |
| billedserie: et nyt stort billede pr. linje, intet fast sted | R2 Gadepenge, R6 2 Steppers, R7 Top Boy | 1 |
| fortælling: scener med begyndelse og slutning | R1 For Livet, T1/R4 Branco Cypher, S4 Højhuset | 4 |
| skærm i brug | R5 Ukronede Konger | 0 |
| næsten ingenting: tom flade, lys og tekst | R13 Jalousi | 0 |
| forvandling: én form bliver til den næste | R3 Frk. Escobar | 0 |
| afsløring: billedet er dækket og kommer frem | R9 Knokler hårdt | 0 |
| søgning: noget bliver ledt efter | R11 Holy Moly | 0 |
| tæller: et tal eller en mængde vokser | R12 Blændet af Penge | 0 |
| tæt på tingen: én ting, som man bruger | R8 To telefoner | 0 |
| **ét sted, hvor hvert ord bliver til en ting** | **0** | **9** |

Skriften er ren og stor i 13 af de 16 (hos os ca. 6 af 14): materialet ligger i billedet, ikke i bogstaverne.

## Det, referencerne har til fælles (brug det som tjekliste for hver ny idé)

1. **Kun ganske få er 3D hele vejen**, og det laver vi kun, når brugeren siger det. Men lys, skygger og én Blender-ting hører til stilen (rettet kl. 09.48, se sæt Y). Resten er foto-udklip, tryk, streg, papir, blæk, spray, skærme eller ægte ting fotograferet oppefra.
2. **Idéen kan siges i én sætning**, og den kommer fra titlen eller hovedordet.
3. **Ét fast element går igennem hele videoen**: en ting, et sted, et materiale eller et udklip af rapperen.
4. **Hver linje får sit eget konkrete billede**, tit en lille vittighed, og næsten altid en ting med en lille "rigtig" tekst på (regning, bon, mærkat, skilt, display, kort).
5. **Fladt eller fotografisk med korn og lys**, sort/hvid eller creme og én accentfarve.
6. **Teksten står i de øverste 8–30 %**: lille linje og ét kæmpe nøgleord.
7. **Skift er match-cuts eller fysiske hændelser** (noget lander, rives, vendes, foldes), ikke bløde overblændinger.
8. **Slutkortet er en ting i samme verden:** LIKE "hvis den ramte" · FØLG "for mere" · SKRIV "hvad du synes" + "og ønsk det næste nummer".

## Sæt Y: hvordan de 16 er lavet, billede for billede (brugeren 2026-12-24 kl. 09.48, samme 16 som sæt X)

**Sendt igen samme dag kl. 18.46** med ordene "kan du lave sådan nogen her som alle de her videoer". Alle 16 er set igennem og er de samme. Svaret blev nummer 7-12 (§AY).

Brugeren om de 12 flade idéer: "det er ikke den rigtige stil … det ligner ikke det samme". Derfor er alle 16 set igen, 24 billeder pr. video og et stort billede af hver.

| Video | Hvad den er lavet af |
|---|---|
| Carmon 47 | farvefoto af rapperen klippet fri, stort i midten, foran bagruden på en bil. Alt sker i ruden: dråber, vand med Rolex, sedler, p-kælder, seddeltæller. Fotoet bliver mørkere, når ruden gør |
| Jalousi | en væg med persienneskygger og en telefon i vindueskarmen. Lyset er hovedpersonen. Sort tekst og ét grønt ord |
| For Livet | navy streg-by, metallisk diskette, duotone-foto af rapperen i et gult vindue, roser |
| Gadepenge (Gilli) | projektorstråle på sort. Rigtige fotos og klip kastes op, en 1000-kr.-seddel ligger over ansigtet |
| Frk. Escobar | tændstik fra Blender, hoved med lava-revner, kvinde af grøn ild, spejling i gulvet, dankort |
| Branco Cypher | illustration i sort, creme og rød med papirkorn, døre og ægte 1000-kr.-sedler |
| Ukronede Konger | YouTube 2012 med udklip og billeder fra videoen |
| 2 Steppers | creme plakat, silhuetter, rød cirkel, en lampe og lange skygger |
| Top Boy | halvtone og fotokopi, neongul, revet papir, rigtigt foto |
| To telefoner | mørkeblåt bord oppefra med Nokia, iPhone og hylstre, bil og gade oppefra med lyspletter |
| Knokler hårdt | dugget spejl, som en hånd tørrer af, og rapperen bag duggen |
| Muren | klip af rapperen med hvid kant, sløret bund, murstensfoto, Aldi-skilt, klaptræ, sedler |
| Holy Moly | lysbord, filmstrimler med billeder fra videoen, lup, dias, rød fedtstift |
| Blændet af Penge | benzinstander med sort-hvidt foto i reklamen, tæller, girokort, maske, sedler |
| Højhuset | blok om natten, lampe med kornet lys, røg, altan, politibiler oppefra, revnet rude |
| Never Sober | 3D-figur i en neonby. Den eneste, der er 3D hele vejen |

**Det, de har til fælles, og som de flade idéer manglede:**
1. **Et rigtigt foto eller en rigtig ting i hvert billede.** Rapperen er med som foto i 9 af 16.
2. **Ét lys, der har en retning.** Skyggerne falder samme vej, kanten af billedet er mørk, og lyset flytter sig eller blinker med musikken.
3. **Fint korn i de lyse flader**, støv i lyskeglen og en blød glød om det lyseste.
4. **Dybde:** noget helt tæt på er sløret, og kameraet glider lidt.
5. **Teksten er ren:** Anton i creme, hvid eller sort. En lille linje på 95-135 px og ét nøgleord på ca. 225 px, mellem 13 og 31 % nede. Ordene tændes ét ad gangen, næste ord står svagt gråt, og den forrige linje falmer. Hvert bogstav står en anelse skævt.
6. **Skift som et kamera:** whip-pan med sløring, lyset slukkes, eller noget kører tæt forbi.

## Sæt Z: coveret bliver hele verdenen (brugeren 2026-12-30)

| Video | Idéen i én sætning | Hvad den er lavet af | Det, vi tager |
|---|---|---|---|
| Molo, Benny Jamz – Udsigt (28 s) | coverets turkise hav, træbåd og jetskier er hele videoen, og kølvandet skriver ordene | havet oppefra fra coveret, fritlagte både, rigtige havfotos fra nye vinkler i samme farve, skum som skrift og logoer, ét rødt mærke | bund, ting, materiale og farver fra coveret; båden er I'et i UDSIGT; ny scene hvert 1,0-1,8 s; skum som overgang; begynder og slutter i coveret |

Brugeren: "add også såen så den laver stil fra sang coveret ligesom her. Men det gør den allerede, men se den her video, add også det til hukommelsen". Set billede for billede og målt i `template/lys/cover/README.md`. I de 14 videoer før den var coveret ikke hele verdenen en eneste gang, så lodtrækningen er sat op fra hver 11. til hver 6. video.

## Sæt Æ: musikvideo og AI-video sammen (brugeren 2026-12-31 lige efter midnat)

| Video | Idéen i én sætning | Hvad den er lavet af | Det, vi tager |
|---|---|---|---|
| JOSVA, Omar – Oke (35,5 s) | én fyr set bagfra foran et kæmpe publikum, og lyset spiller sangen | ét AI-lignende billede i tre lag: person, publikum, lys. #FREEREMONGHIDE på trøjen | ét billede bærer 35 sekunder; kameraet kører ud og ind; lyset går helt ud på "ensomheden"; Anton i creme lige over hovedet |
| Ski Euro x ORIO – Mocro Maniacs (33,9 s) | én rød tråd trækker alle ned og binder scenerne sammen | rapperens rigtige foto først, så papirklip i sort, creme og rød | tråden er hejs, løvesnor, klatretov, fiskesnøre om 1000-kr.-sedlen og til sidst faldet; "vi løver" er løver |
| Molo, Benny Jamz – Udsigt (28,0 s) | coverets hav er hele verdenen | se sæt Z | samme video som før, sendt igen som eksempel på AI-klip |
| L.O.C. – Frk. Escobar (41,8 s) | hun er grøn ild, og han er kul, der brænder op | AI- eller 3D-lignende figurer, spejlgulv, glød | samme video som i sæt X, sendt igen som eksempel på AI-klip |
| Wesmo – Top Boy (31,1 s) | fotokopi af rapperen, der får masken på | rigtigt foto i halvtone, neongul | samme video som N31, sendt igen som eksempel på et foto af rapperen |

Hvad der ser ud til at være AI, og hvad der er rigtigt: `ai-video.md` §5.

## Sæt Ø: hver video er sin egen verden, og nogle er papirklip (brugeren 2026-12-31 om formiddagen)

Brugeren: "Vi enig om du laver for hver video såen forskellige nye ideer og såen ligesom har nogen er papercut og andre er noget helt andet forstår du". Sekunderne er uden TikToks slutkort. *Skift* er store spring i billedet pr. minut. I Mocro Maniacs er en del af dem store bevægelser og ikke klip.

| Video | Idéen i én sætning | Hvad den er lavet af | Målt | Det, vi tager |
|---|---|---|---|---|
| Ski Euro x ORIO – Mocro Maniacs (29,4 s) | én rød snor trækker alle ned og binder scenerne sammen | **papirklip** i sort, creme og grå. Rapperens foto med hvid klippekant de første to sekunder | lys 0,41, farve 0,05, 165 skift | bunden skifter mellem sort og creme fra scene til scene. Snoren er bloddråbe, hejs, hængelås, spiral i øjet, fiskesnøre om sedlen, snørebånd og fald |
| Molo, Benny Jamz – Udsigt (27,4 s) | coverets hav er hele verdenen | se sæt Z | lys 0,41, farve 0,25, 103 skift | sendt for tredje gang. Den eneste af de fem med en stærk farve i hele billedet |
| Izzy ft. Danni – RamDenMil (30,4 s) | boligblokken i Avedøre er en spilleautomat, og hjulene stopper ét ad gangen, til der står 1.000.000 | **papirklip**: blokken er klippet i creme og grå, de to rappere er rigtige fotos i raster foran, og sedlerne er ægte | lys 0,43, farve 0,06, 36 skift, 27 % af billederne står helt stille | én bygning hele vejen, og kameraet kører ind på hjulene og ud igen. Nederste 36 % er sort karton med teksten, og en tynd rød streg skiller. Vinduerne bliver røde, når millionen er der, og skuffen fyldes. *Kage* er en lagkage af seddelbundter |
| JOSVA, Omar – Oke (34,9 s) | én mand set bagfra foran et kæmpe publikum | ét billede i lag, se sæt Æ | lys 0,18, farve 0,09, 0 skift | ingen klip i 35 sekunder: kameraet og lyset gør det hele |
| QLF – Hvadsaa (44,4 s) | de to rappere står på en mørk scene, og hver ting i teksten bliver sat foran dem | rapperne **skåret fri af deres egen musikvideo**, tåge, lamper bagved og et blankt gulv, der spejler dem | lys 0,20, farve 0,11, 0 hårde skift | én rigtig ting pr. linje forrest: flasken, rosen, diamanten, seddelrullen. Alt er blåt, til omkvædet skifter lys og nøgleord til lilla |

**Papirklip, sådan er det lavet (set i fuld størrelse):**
- **Farverne (målt):** sort (24,22,20), creme (230-238,225-233,215-225), mørkere creme (200,194,185), to grå (163,159,151) og (120,113,108) og én rød (176,41,38). Sort fylder omkring 70 % i Mocro Maniacs' mørke scener. Den røde er dyb og ikke knaldrød.
- **Snittet:** alt er klippet med få, lange, lige snit. Et O er en kant med 12-16 sider og ikke en cirkel. Kanterne er skæve, men skarpe.
- **Tykkelsen:** hver form har en smal grå kant forneden og til højre, 4-5 px på de store bogstaver. Den gør, at det ligner karton.
- **Skyggen:** tæt og blød ned mod højre, kort under bogstaver og længere under de store lag. På sort bund ses den næsten ikke, så dér er det tykkelsen, der bærer.
- **Bogstaverne:** bred, fed skrift (Archivo Black-agtig) i Mocro Maniacs og smal (Anton-agtig) i RamDenMil. De er klippet ud ét for ét, står lidt skævt og har hver sin lidt varme eller kolde hvide.
- **Papiret:** næsten glat, med svagt korn. I RamDenMil er kornet og pletterne tydeligere.
- **Bevægelsen (målt):** Mocro Maniacs er for det meste glat, med et ophold på et eller to billeder nu og da. RamDenMil går i hak på 2-3 billeder omkring halvdelen af tiden. Ting klappes op, skydes ind og drejer om et punkt.
- **Det ægte i papiret:** foto af rapperen, 1000-kr.-sedlen og bynavnet. De er trykt og klippet ud ligesom resten.

**Den korte tekst i starten** er i ingen af de fem en POV. Den siger noget, man husker eller mærker: "Stadig Avedøres nationalsang", "Dengang alle råbte jetski", "Afrotrap sommeren 2016", "Rammer anderledes klokken 3 om natten", "De hiver dig altid ned igen". Skift mellem den slags og POV.

**Det, de fem viser sammen:** 165 skift i minuttet i den ene og ingen klip i den anden. Tempo, sted og materiale er nyt hver gang, og kun skriften i øverste tredjedel og den ene stærke farve går igen.
