# Stil-bibliotek

Alle stile, der er lavet til lyrik-videoerne: 112 i alt. **Brugeren kan sige navnet på en af dem, så bliver den brugt** (brugeren 2026-12-24). Kilden er `kartotek.json`; tabellerne her er til at kigge i.

| Vil du … | så kør (fra repoets rod) |
|---|---|
| trække udseende og opbygning til en ny video | `python3 stile/vaelg_stil.py "Kunstner - Titel"` |
| se idéerne til 62 rigtige sange (12 af dem med billede og nummer) | `python3 stile/vaelg_stil.py --ideer`, `12-nye-ideer.jpg` |
| se de 12 i bevægelse (24 s) | `python3 template/ide/klip12.py video ud.mp4 lyd.wav` i skillets mappe (se `template/ide/README.md`) |
| bruge en af **de 16** ("brug nummer 3", "stil 9", "brug Duggen", "som Top Boy") | `python3 stile/vaelg_stil.py --brug "nummer 3"`, billede: `de-16.jpg` |
| bruge en af de tolv stile med rigtigt lys ("lys stil 3", "brug TV-muren") | `python3 stile/vaelg_stil.py --brug "lys stil 3"` |
| finde en af brugerens egne sange på en anden gren | `python3 stile/hent_sang.py "navn" mappe` |
| bruge en af de 12 idéer (sig "idé 3", for rene numre er stilene) | `python3 stile/vaelg_stil.py --brug "idé 3"` |
| se, om en idé ligner noget, vi har lavet | `python3 stile/vaelg_stil.py --ide "tingen stedet grebet"` |
| hente en gemt stil frem ("brug Piñataen", "den med ænderne", "3D") | `python3 stile/vaelg_stil.py --brug "NAVN"` |
| se hele listen, delt op efter udseende | `python3 stile/vaelg_stil.py --liste` |
| se dem alle med billeder og navn | `Stil-katalog.pdf`, `de-16.jpg`, `seks-nye-stile.jpg`, `seks-stile-7-12.jpg`, `otte-flade.jpg` og `3d-stilene.jpg` (lav dem om med `python3 stile/katalog.py`, når en stil er kommet til) |
| tjekke prøvebilleder, før resten bygges | `python3 stile/look_tjek.py a.png b.png c.png` |
| lave filen, brugeren kan gemme på sin konto ("Save plugin") | `python3 stile/konto_fil.py mappe`, og send `mappe/lyrik-videos-dk.plugin` |
| gemme en færdig video i historikken | `python3 stile/vaelg_stil.py --gem "Sang" "Stil" medie-id udseende cover-rolle form` |

**Hver video får en ny idé OG et nyt udseende** (brugeren 2026-12-19, 12-23, 12-24 og 12-25: aldrig en gammel stil af sig selv). **Stilen er rigtige billeder og rigtigt lys** (2026-12-24 kl. 09.48: "det er ikke den rigtige stil" om de flade idéer). Lodtrækningen giver derfor oftest rapperens rigtige foto eller rigtige ting under ét lys, sjældnere film, papir, skærm og streg, og næsten aldrig ren plakat. Den siger også, om rapperen er hovedbilledet, en ting i scenen eller slet ikke med, og ca. hver 6. gang må én ting være lavet i Blender. Samme udseende kommer aldrig igen i de næste to videoer, en gammel stil kommer igen ca. hver 13. gang, og **en hel video i 3D bliver aldrig trukket**. Den kommer kun, når brugeren siger det. Siden kl. 09.04 trækkes også **formen**, altså hvordan videoen er bygget (portræt, billedserie, fortælling, tæller, afsløring …), for 9 af 14 videoer var bygget ens.

Sådan genbruges en stil:
1. Kopiér stilens mappe til en ny mappe (uden mp4-filen). Ligger den i `arkiv/`, så står det i `HERFRA.md`, hvilken gren film og sang ligger på.
2. Lav nye ordtider til den nye sang (`timing-tools/` → `timing.js`, se `.claude/skills/lyrik-videos-dk/template/timing/README.md`).
3. Behold motoren, rekvisitterne og stilens regler. Skriv scenerne om ud fra en **ny idé fra den nye sang** (én bogstavelig scene pr. linje). Samme stil er ikke samme video.
4. Regler, der altid gælder: sømløst loop, vandmærke i midten (RAPFRADK på danske sange, MUSICFRAMES på engelske), kun sangens egen lyd, ægte mærker, LIKE / FØLG / SKRIV-outro.

## De 16: ét klip efter hver af brugerens referencer (nyeste, begynd her)

![](de-16.jpg)

Lavet 2026-12-25, efter "du skal lave alle de 16 ikke kun 3" og "kun sådan 10 sec klip af alle de 16". Alle er sendt. Koden er `template/lys/de16/`, opskriften §BA, og farver, faste ting og skift står i `references/de-16.md`.

| Nr. | Navn | Efter | Sang | Preview |
|---|---|---|---|---|
| 1 | **Plakaten** | 2 Steppers | Michael Williams – Stepper | ![](preview/plakaten.jpg) |
| 2 | **Neonbyen** | den maskerede figur | S1 – Halloween | ![](preview/neonbyen.jpg) |
| 3 | **Duggen** | Knokler hårdt | Gilli – Tidligt op | ![](preview/duggen.jpg) |
| 4 | **Tanken** | Blændet af Penge | Nik & Jay – Hot | ![](preview/tanken.jpg) |
| 5 | **YouTube 2012** | Ukronede Konger | TopGunn – Nik & Jay | ![](preview/youtube-2012.jpg) |
| 6 | **Billedbogen** | Branco Cypher | ZK – Drama i gården | ![](preview/billedbogen.jpg) |
| 7 | **Muren** | Jer | Benny Jamz – Outside | ![](preview/muren.jpg) |
| 8 | **Projektoren** | Gadepenge | Lamin – 100 % | ![](preview/projektoren-klip.jpg) |
| 9 | **Persiennen** | Jalousi | BEKO – Fængselsbrev | ![](preview/persiennen.jpg) |
| 10 | **Lysbordet** | Holy Moly | Branco – Ingen introduktion | ![](preview/lysbordet-klip.jpg) |
| 11 | **Navy streg** | For Livet | Merro8 – Love Over Money | ![](preview/navy-streg.jpg) |
| 12 | **To telefoner** | De kan få 10 gange | D1ma – Offline | ![](preview/to-telefoner.jpg) |
| 13 | **Natlejligheden** | Højhuset | Larry – 16 | ![](preview/natlejligheden.jpg) |
| 14 | **Revet fotokopi** | Top Boy | Node – Pull Up | ![](preview/revet-fotokopi-klip.jpg) |
| 15 | **Grøn ild** | Frk. Escobar | Lamin – Enzym | ![](preview/groen-ild.jpg) |
| 16 | **Bagruden** | Carmon 47 | Jamaika – Sugo | ![](preview/bagruden.jpg) |

## Tre af dem som hele videoer

Lavet 2026-12-24 om aftenen, efter "NEJ LAV PRÆCIS SÅEN I DEN STIL SOM VIDEOERNE". Hele videoer, sendt til brugeren. Siger de "den som Top Boy" eller "brug lysbordet": `python3 stile/vaelg_stil.py --brug "lysbordet"`. Opskrift: §AZ. Mål og fælder: README i hver mappe.

| Navn | Efter | Udseende | Kode | Preview |
|---|---|---|---|---|
| **Projektoren** (Lamin – 100 %) | Gadepenge (R2) | rapperens ansigt kæmpestort på en sort væg, nyt billede pr. linje, stråler ned under ordene | `template/lys/projektor/` | ![](preview/projektoren.jpg) |
| **Revet fotokopi** (Node – Pull Up) | Top Boy (R7) | saks og raster på revet papir, neongule laps | `template/lys/fotokopi/` | ![](preview/revet-fotokopi.jpg) |
| **Lysbordet** (Branco – Ingen introduktion) | Holy Moly (R11) | en lup kører hen over filmstrimler og dias, og en rød fedtstift markerer ordet | `template/lys/lysbord/` | ![](preview/lysbordet.jpg) |

## Tolv stile med rigtige billeder og rigtigt lys (den rigtige stil)

Lavet 2026-12-24, efter at brugeren sagde nej til de flade idéer, og sendt som to klip på 36 sekunder (1-6 kl. 13, 7-12 om aftenen). De er prøvet som korte scener og klar til hele videoer. **Koden er `template/lys/`** (begynd i README dér), og opskrifterne er §AV (1-6) og §AY (7-12). Rene numre fra 1 til 12 er dem.

| Nr. | Navn | Udseende | Lyset | Preview |
|---|---|---|---|---|
| 1 | **Mørkekammeret** | rapperens foto i fremkalderen, negativ bliver til positiv | rødt, og et hvidt spot | ![](preview/moerkekammeret.jpg) |
| 2 | **Køleskabet** | varerne på hylderne fortæller linjen, coveret er en magnet på døren | køleskabets eget kolde lys | ![](preview/koeleskabet.jpg) |
| 3 | **TV-muren** | syv gamle fjernsyn, der til sidst viser ét ansigt | kun skærmene | ![](preview/tvmuren.jpg) |
| 4 | **Vandpytten** | våd asfalt, hvor huse, måne og vinduer kun ses som spejling | måne, telefon og ét vindue | ![](preview/vandpytten.jpg) |
| 5 | **Sandet** | polaroids og boardingkort i sandet, et flys skygge | lav sol gennem palmer | ![](preview/sandet.jpg) |
| 6 | **Søgelyset** | ting og ord, der flyder og synker i sort hav | én lyskegle | ![](preview/soegelyset.jpg) |
| 7 | **Fotoautomaten** | strimler med rapperens billeder falder ned i en stålfront, og en rød tæller følger tallene | varm lampe på stål og blitz på slaget | ![](preview/fotoautomaten.jpg) |
| 8 | **Overheaden** | teksten bliver skrevet på en planche i et mørkt klasselokale, og hånden er en skygge | projektorens firkant på væggen | ![](preview/overheaden.jpg) |
| 9 | **Vaskemærket** | mærket i trøjen helt tæt på, og en nål syr nøgleordet | skråt lys hen over stof | ![](preview/vaskemaerket.jpg) |
| 10 | **Forstærkeren** | visere, der følger lyden, en stor knap og ægte mærker i knapperne | varmt gult lys indefra | ![](preview/forstaerkeren.jpg) |
| 11 | **Skrivemaskinen** | den samme sætning linje efter linje, til typearmene sidder fast | bordlampe på papir | ![](preview/skrivemaskinen.jpg) |
| 12 | **Dråbebrevet** | dråber forstørrer ordene i et brev og bliver til en sø | sol gennem et vindue med sprosser | ![](preview/draabebrevet.jpg) |

## Otte flade stilarter, der ligger klar

**Brug dem kun, når brugeren nævner dem, eller når lodtrækningen giver det udseende, og giv dem lys, skygge og korn** (rettet 2026-12-24 kl. 09.48). Prøvet i et klip på 20 sekunder af Rica, som brugeren fik 2026-12-24, men ikke brugt i en hel video endnu. Brugeren kan sige navnet eller "flad stil 3", og lodtrækningen kan trække dem. Kode, materiale og fælder: `../template/look/README.md`. Listen er `klar.json`. Er en af dem blevet til en hel video, så får den sin egen række i `kartotek.json` som alle andre stile.

1 Blækfilm · 2 Dørspion · 3 Kæmpeprikker · 4 Én farve · 5 Afgangstavle · 6 Telenovela · 7 Fotokopi · 8 Kontaktark

![](preview/otte-flade.jpg)

## 3D-stilene (kun når brugeren siger det)

Neonlys-film · Vaskekælderen · Andedammen · Bordet sejler · Piñataen · Gips & Guld · Modellervoks · 3D-gården · Skakbrættet · Ægte 3D-gade · Fuld Tank. Alle 11 kan bygges fra det, der ligger i repoet (prøvet 2026-12-24). Kode, opsætning, render-tid og fælder står i skillet `.claude/skills/3d-lyric-stil/SKILL.md`. Neonlys-film, Vaskekælderen, Andedammen, Bordet sejler, Piñataen og Modellervoks står også i tabellen herunder.

## Canvas-stile (december 2026)

| Navn | Udseende | Sang | Mappe | Opskrift | Preview |
|---|---|---|---|---|---|
| **Lyskeglen** | Sort-hvid papir med ét rødt, gammel film, én lyskegle der glider fra scene til scene, morph-overgange | Ukendt Kunstner – For Livet | `for-livet/` | §N + §O + skabelonen `piktogram-noir.html` | ![](preview/lyskeglen.jpg) |
| **Vinter-noir** | Mørkeblå nat, sne, ét rødt; pausen inde i en snekugle; kalender der bladrer | 5ifty5ive x S1 – December | `december/` | §P | ![](preview/vinter-noir.jpg) |
| **Snegaden (én tagning)** | Ét kamera gennem én snevejrs-gade bygget som en ring, rødt halstørklæde; bogstavelige våben og en 2,5D-Mercedes | 5ifty5ive x S1 – December (én tagning) | `december-tagning/` | §Q, §R, §S | ![](preview/snegaden.jpg) |
| **Dukkehuset** | Tværsnit af et hus i én tagning, rum for rum | Ukendt Kunstner – Hun sagde | `hun-sagde/` | §T | ![](preview/dukkehuset.jpg) |
| **Rød dør** | Graphic novel i grå, sort og creme med ét rødt: hjerte-lås, døre, match-cuts | Ukendt Kunstner – Hun sagde (Rød dør) | `hun-sagde-roed-doer/` | §U | ![](preview/roed-doer.jpg) |
| **Telefonen** | Hele historien på hans telefon i hånden: chat, kamera, noter, kalender | Ukendt Kunstner – Hun sagde (Telefonen) | `hun-sagde-telefon/` | §V | ![](preview/telefonen.jpg) |
| **Blå time** | Papirklip i blåt og guld: himmel, limousine, planeter, København → Bellevue | Kesi, Hans Philip – Blå himmel | `blaa-himmel/` | §W | ![](preview/blaa-time.jpg) |
| **Blitz** | Engangskamera til en fest: hårdt blitzlys, skarp skygge, røde øjne, orange datostempel, filmrullen spoles frem mellem billederne | Artigeardit, Lamin – Hvor fuck er min drink | `min-drink/` | §X | ![](preview/blitz.jpg) |
| **Overvågning** | Politiets kameraer: grønlig sort-hvid CCTV, termisk helikopter og bagagerum, bodycam, skærmvæg med 9 feeds; røde sporingsrammer der låser på det, han rapper om; pixel-zoom, støj og spol-tilbage som overgange | Cezar, Jamaika – HerEllerHabez | `her-eller-habez/` | §Y | ![](preview/overvaagning.jpg) |
| **Napoli-plakat** | Hver linje er en gammel italiensk plakat klistret på en solblegt mur i Napoli: flade serigrafi-farver, halvtone-skygger, papir og klister-rynker, 2,5D-lag; teksten er trykt på plakaten; overgange: plakaten rives af, kameraet kører langs muren, ny plakat klistres over, zoom-match | Cizzo – Turbo S | `turbo-s/` | §Z | ![](preview/napoli-plakat.jpg) |
| **Asfalt-kridt** | Farvet gadekridt på asfalt set lige oppefra: hver linje tegnes frem streg for streg (kridtet koger på 2'ere), teksten skrives med kridt; rigtige ting i 2,5D med skygge (kridt der tegner, sten, mønter, perler, svamp, blade); overgange: kameraet kører op ad gaden, en svamp tørrer af, regnvand skyller væk, zoom-match | Ukendt Kunstner – Overleve | `overleve/` | §Æ | ![](preview/asfalt-kridt.jpg) |
| **Stjernebillede** | Et gammelt stjerneatlas om natten, set liggende på ryggen i græsset: hver linje bliver et stjernebillede, der popper frem og forbindes, med en guld-gravering (kobberstik) af den bogstavelige ting og et latinsk atlas-navn; himlen med Mælkevej drejer om en pol under billedet; overgange: himlen drejer med stjernespor, stjernerne morpher, zoom ind i en stjerne, stjerneskud visker over | Ukendt Kunstner – Stjernekigger | `stjernekigger/` | §Ø | ![](preview/stjernebillede.jpg) |
| **Tegneserie** | Et pop-art tegneseriehæfte på gulnet avispapir: hver linje er en rude med rasterprikker (Ben-Day), tyk sort tusch der koger, forskudte farveplader og silhuet-figurer i hættetrøje med kantlys; teksten står i gule fortællebokse der vokser med ordene; lydord (BRRR!, KRAK!, BANG!, RIIIP!); overgange: ruderne glider som en side, zoom gennem et vindue, burst, og bladet vendes – til sidst vendes det tilbage til side 1 | Sleiman, Gilli – Alt Eller Intet | `alt-eller-intet/` | §AA | ![](preview/tegneserie.jpg) |
| **Tatovering** | Sort-grå tatoverings-realisme på brun hud med porer: kameraet kører tæt op ad ryggen, kroppen vender, og ned over bryst og mave. Hver linje er en tatovering, der laves foran dig: lilla stencil, en maskine i sort nitrilhandske trækker stregerne, skyggen fyldes, huden bliver rød, og tatoveringen bliver levende (vinger vokser, røg, hjertet slår). Teksten står som stencil-bogstaver, der bliver til blæk. En køkkenrulle tørrer af til loopet | Sleiman, Gilli – Alt Eller Intet (Tatovering) | `alt-eller-intet-tatovering/` | §AB | ![](preview/tatovering.jpg) |
| **Røntgen** | Levende røntgenbilleder (gennemlysning) på mørk blå film: knogler, metal og glas lyser op, blødt væv er en svag tåge. Hver linje er sin egen røntgen-scene (kranie med tæller, kirurgbakke med blod, briks, vækkeur, krone der revner, drink med pille, boksehandsker, toilet, telefon og Dropbox-kasse, scene med blitz …), og en radiolog skriver noter med rød tusch. Skift med scannerlinje, film-skift på lyskassen, blitz og signal-glitch; patientkort med rapperens eget foto; regnbue-"trip" | Mowgli – CPH Platform Freestyle | `cph-platform/` | §AC | ![](preview/roentgen.jpg) |
| **Arkade** | 16-bit pixel-platformspil på en gammel CRT-skærm: rapperen er spilfiguren i en sidescroller gennem København om natten (Nyhavn-huse, tårne med snoet spir, metro under gaden med "CPH PLATFORM"-skilte). Hver linje er en bane-zone (klinik, operationsstue, psykolog, soveværelse, platform med krone, rådhustårn, lab, bar, kiosk, pladebutik, urmager, kamp-arena med graffiti, WC, scene, backstage) eller en spilskærm (kampskærm med livsbjælker og K.O., VS-skærm med rapperens foto som pixel-portræt, opdatering, hitliste, arkadeskab, gem spil, inventar fuldt, GAME OVER). Teksten står i en RPG-dialogboks, HUD med hjerter, point (+100/+500 på nøgleord) og ur. Overgange: panorering, blitz, diagonal wipe, ternet opløsning, mosaik, zoom ud til arkadeskabet, glitch. Loop: GAME OVER pixelerer over i første billede. | Mowgli – CPH Platform Freestyle (ny stil) | `cph-platform-arkade/` | §AD | ![](preview/arkade.jpg) |
| **All-in** | Spillekort og jetoner på et grønt casino-filtbord under en varm lampe. Hele videoen er ét kamera, der kører rundt om bordet i én stor cirkel (16 zoner), og hver linje er sin egen kort-scene: dækket hvor Q♥ flipper ud med HEY-bobler, korthus der vælter, champagne og flybilletter med RIO-stempel, jetoner der bliver til pandekager, K♥ og Q♥ under lagenet med cigar, tukaner over en spredt kortrække med vendebølge, instant-kamera med blitz, hendes hånd der tager hans royal flush, riffle og kort-fjeder, roulette, K♥ der rives over, all-in og kongens krone kløvet af en kastet J♠. Tekst i Playfair Display 900 med guldfolie på nøgleord og rødt med guldkant på røde ord. Outro som jetonskilte, der skrabes væk med croupierens rive. Loop: alt skrabes af bordet på "ingenting", kortene flyver tilbage i dækket, og kameraet har kørt én hel omgang. | Ukendt Kunstner – Alting/ingenting | `alting-ingenting/` | §AE | ![](preview/all-in.jpg) |
| **Postkort** | En rejse på et gammelt foldet verdenskort (ægte kystlinjer fra Natural Earth, falsede folder, gradnet, kompasrose). Hver linje er et ÆGTE foto (Open Images, CC BY 2.0), der lander som postkort med frimærke og poststempel på det rigtige sted: Nyhavn, Kastrup, Rio, Chicago, Havana, Amazonas, LA, New York. En rød stiplet rute med et fly binder byerne sammen, kameraet flyver mellem dem, og "steder" er en montage over hele kortet. Teksten skrives med rød/navy tusch på malertape. Postkort river, vender til en blank bagside på "ingenting", og Danmark lyser op i guld på "kongerige". Outro som bagsiden af et postkort. Loop: vinden blæser alle kort af, ruten trækkes tilbage, og kameraet lander på det tomme kort over København. | Ukendt Kunstner – Alting/ingenting | `alting-ingenting-postkort/` | §AF | ![](preview/postkort.jpg) |
| **Løsesum** | Ægte fotos (Open Images, CC BY 2.0) klippet UD med hvid sakse-kant og skygge, der lander på en grøn skæremåtte set ovenfra (cm-gitter, vinkellinjer, knivridser). Teksten er en løsesumsbesked: nøgleord i bogstaver klippet ud af blade i 15 skrifter og 8 papirfarver. Rød tusch tegner cirkler, pile og "HER!" oven på fotoene. Tegnede danske sedler regner, papkasse i 2,5D, tavle med kridt, korssting-broderi, EFTERLYST-plakat. Loop: en saks klipper babyen ud af en bladside i starten; til sidst glider en ny bladside og saksen tilbage på plads. | Ukendt Kunstner – Spor 6 | `spor-6/` | §AG | ![](preview/loesesum.jpg) |
| **Pitch-deck** | Hele videoen er en investorpræsentation: hvide dias (radius 36, blød skygge) på en mørk navy scene med bokeh, deck-header med logo, sidetal og grøn fremdriftsbjælke. Diasene skifter med 3D-overgange tegnet med perspektiv-strimler (terning, vend, skub, magic-move-zoom). Tekstlinjen er diasets overskrift i Inter 800: hele linjen står svagt som forhåndsvisning, og ordene bliver mørke med grøn/rød highlighter, når de synges. Animerede grafer, søjler, tællere, speedometer, tjeklister og røde stempler; ægte fotos klippet fri med blød skygge; brugerens egne danske sedler og mønter regner og stables. Loop: sidste dias drejer som en terning tilbage til forsiden. | Gilli – Ung Entreprenør | `ung-entreprenoer/` | §AH | ![](preview/pitch-deck.jpg) |
| **Dugget rude** | Alt tegnes med en finger i duggen på en bilrude om natten: teksten skrives i håndskrift, og hver linje får en bogstavelig fingertegning (aftryk af håndflade, knytnæve og læber, flipbog-animation hvert slag, dryp der løber ned). Det klare glas viser byens bokeh-lys bagved; røde nøgleord lyser, fordi et rødt lys står lige bag ordet udenfor. Bag ruden: brugerens 1000-krone og 2-krone klæber til glasset, drengene i refleksveste lyser op i billygterne, og varmen tørrer ruden nedefra. Loop: alt dugger til igen, og kameraet svinger tilbage til den blanke rude fra frame 0. | Icekiid – Cypher | `icekiid-cypher/` | §AI | ![](preview/dugget-rude.jpg) |
| **Modellervoks** | Claymation: alt er formet i ler og animeret stop-motion på 2'ere (15 billeder/s) på et lille bord foran en petrol væg med trykkede ler-prikker. Hver figur har blød kant-skygge (lys fra øverst til venstre), fingeraftryk og værktøjsspor i overfladen, slagskygge på væggen og kontaktskygge på bordet, og den "boiler" (flytter sig en anelse mellem hvert billede). Teksten er rullede ler-bogstaver (Fredoka 700 med tykkelse), der popper op med squash-stretch og bliver mast flade. Hver linje er en ler-scene: klumpen der bliver et fjollet hoved, trædukke med næse der vokser, Cocio-flaske med vinger, 1000-kroners bundter med krone og lottokugler, drenge med lydord, sandsæk og POW, sandslot, studenterhue, hår i brand og pil i plet, kannibal-monster med kniv og gaffel, sampler med pads, pokal, morse-perler, søjlediagram og 2-krone der ruller, STOP-hånd, beskidt mund, fugl der tweeter, mursten. Overgange: ting bliver mast flade og nye popper op, kameraet glider langs væggen. Loop: alt bliver mast, og lerklumpen fra frame 0 ligger der igen. | Icekiid – Cypher (ny stil) | `icekiid-cypher-ler/` | §AJ | ![](preview/modellervoks.jpg) |
| **Neonlys-film** | En fotorealistisk 3D-kortfilm i én tagning, renderet i Blender (Cycles): en våd københavnsk brokvarter-gade om natten med mursten, karnapper, gadelygter, tildækkede biler og ægte spejling i pytterne. Alt er duotone, og farven skifter med teksten: cover-rød/lilla → ild → guld → blodrød → kold blå → grøn skov → pink fest → rød. Helten er vores egen figur; vennen fra 1988-polaroiden står under en lygte, vinker og bliver trukket væk. Teksten er Anton + Playfair og gør det, ordet siger (brænder, falder, fyldes ¼–½–hel, spejles, er usynlig som stolen). Loop: han går hjem, kigger på polaroiden, og vennen er tilbage i billedet | Ukendt Kunstner – Langt væk | `langt-vaek/` | §AK | ![](preview/neonlys-film.jpg) |
| **Vaskekælderen** | Ægte ting i en vaskekælder om natten, som fotos: tromlen er verden (en jordklode drejer i vaskemaskinen), displayet tæller ned til i morgen, og når tromlen vender, bliver det morgen. Teksten står også på tingene: trøjer, programvælger, mobil, vaskemærke, dørtelefon, vaskepulver, foldet stak. Kold grøn-blå nat → varm sand-morgen med ét orange | Dangho, Doller – Vender i Morgen | `vender-i-morgen/` | §AL | ![](preview/vaskekaelderen.jpg) |
| **Alt er kort** | Samlekort på sort is, set lige oppefra som et foto. Alt i sangen er et *kort*, der smækkes ned på slaget: pakken, 1/1-kortet i cracked ice-folie, kvartetkort, synskort, holdkort, STOP-kort, boardingkort, vejrkort, betalingskort, frø-kort, rødt kort og landkort. Rapperen er sort-hvide udklip fra egne covers. Sort-hvid + isblå; kun det røde kort, hjertet og den grønne Ford har en anden farve. Pakken sluger alle kortene til sidst, og så starter den forfra | Benny Jamz – Kold Sport | `kold-sport/` | §AN | ![](preview/alt-er-kort.jpg) |
| **Andedammen** | En å i en skov om natten, malet med lys i lang lukketid (sepia som coveret, varmt lys, andegult). Et *stream* er en strøm, og en and siger *rap*: chatten er lysende badeænder, og streameren er anden med LED-headset. Hver linje tegnes i luften over vandet (kortnål, palæ, målsnor, springvand, røntgen, stjernebilledet Anden), og både lys og ord spejler sig i åen. Ægte 360°-skovfoto, badeand som udklip fra 96 vinkler | Sondergaard – Chat Freestyle | `chat-freestyle/` | §AO | ![](preview/andedammen.jpg) |
| **Løvblæseren** | *Blæst* er også vind: en løvblæser blæser efterårsblade væk, og under dem ligger alt det, de rapper om. Kameraet kigger lige ned mod jorden hele vejen, og kun jorden skifter (fortov, have, vej om natten, rist, fodboldbane, brosten, rød løber, Skagen, hinkerude, park). Ordene er slidt vejmaling, spray, kridt og bonprint, som bliver blæst fri på ordet. Ægte fotos af blade og belægning, ting som udklip; efterårsgult og orange mod grå jord, én orange løvblæser | Ukendt Kunstner – Lige nu | `lige-nu/` | §AP | ![](preview/loevblaeseren.jpg) |
| **Bordet sejler** | Et værtshusbord er et skib på havet om natten, set lige oppefra. En lampe svinger, bordet gynger i takt, og alt, sangen nævner, glider hen over pladen: dartpile, skeer, 1000-kr.-sedler, Mercedes-nøglen, Tuborg-tændstikker, Jack Daniel's, Coca-Cola, Tanqueray, Capri-Sun, en myg, en journal. Ordene er skåret i træet på forhånd og bliver fyldt med øl, vin, gin, juice eller sne, når de synges; på havet er de skrevet i skum. På "Mand over bord" ryger rapperen (papirklip) ud over kanten og får en redningskrans. Alfa Slab One, varmt lampelys og kold nat | Ukendt Kunstner – Mand over bord | `mand-over-bord/` | §AT | ![](preview/bordet-sejler.jpg) |
| **Piñataen** | Alt, sangen nævner, er en piñata af crepepapir, der hænger i en snor i en malet gård og bliver slået i stykker i takt med trommen: en enke-edderkop med krone, Google Maps-nålen, telefonen, WhatsApp-boblen, en Mercedes, en papegøje, en chili med solbriller, et salsaglas, en ø der bliver spist, et lam, en champagneflaske. Ordene er skåret i farvede papirflag, og bogstaverne falder ud, præcis når de bliver sunget. Ud kommer konfetti, slik med de ægte mærker og danske sedler. Rapperne er papirklip på hvert sit flag. Dag i vers 1, solnedgang i omkvædet, aften i vers 2. Filmen begynder inde i piñataen og ender med at køre ind i et hul i hjertet | Gilli, Kesi, Sivas – Rica | `rica/` | §AU | ![](preview/pinataen.jpg) |
| **Knoglefolket** | Coveret er blevet levende: knoglemanden med de tunge øjenlåg og en hun med coverets krøllede hår er kærester i måneskin, tegnet med hvid blyant på sort papir. Coverets to halvmåner er parenteser, der åbner sig om hvert ord og lukker til en måne, når der er stille. Fordi de kan skilles ad, spiller de hver linje helt bogstaveligt: hovedet under armen, låg på kraniet, armen der bliver i hendes hånd, månen bag masken. LIKE, FØLG og SKRIV er tre gravsten, der skyder op på slagene | D1ma – Moonlight (coverversionen) | `moonlight-cover/` | §AS | ![](preview/knoglefolket.jpg) |
| **Karaokemånen** | En karaokevideo fra 90'erne, hvor månen er den hoppende bold: den lander på hvert ord, præcis når det synges, og ordet farves fra venstre. Bag teksten kører rigtige farvefilm fra 1937–1961, valgt så de spiller ordet (øje, lomme, bowling, linedanser, nøglehul, avis). Alle klip har samme skiferblå måneskin med filmkorn. Slutkortet er karaoke-menuen med score | D1ma – Moonlight | `moonlight/` | §AR | ![](preview/karaokemaanen.jpg) |
| **Den røde tråd** | Coveret er blevet levende: værelset, manden bagfra og planten er klippet ud af det mørkeblå cover, og ca. 30 nye ting er tegnet i samme hvide streg med ujævn trykkant. Den eneste farve er vinen, som løber fra scene til scene og fylder manden, planten, flaskerne og bogstaverne. Hver linje har sin egen vittighed tegnet på tingene (FEJL 3:16, IKKE DRIKKEVAND, HOKUS POKUS, dage uden rødvin). Til sidst vender hele værelset på hovedet, og det er loopet. Mørkeblå, hvid og vinrød; Londrina Solid | Ukendt Kunstner – Jesu Blod | `jesu-blod/` | §AQ | ![](preview/den-roede-traad.jpg) |
| **Skyggehånden** | *Tag min hånd*: hele filmen er skyggerne af to hænder på en væg i solen. Lyset viser, hvor vi er (vindue, persienne, fly, kirke, vand, tremmer), og hænderne spiller hver linje: griber hinanden, bliver til en fugl, rider på bølger, bøjer tremmer, snakker, går. Skyggerne rører ved rigtige ting: iPhone, Rolex, stikkontakt, kalender, guldring, plaster. Teksten er sort maling på væggen med ét ord i coverets lyserøde. Overgangene sker i selve lyset. Kronen er den eneste ting fra Blender | Benny Jamz, Gilli, Kesi – Hajde | `hajde/` | §AW | ![](preview/skyggehaanden.jpg) |
| **Opslaget** | ABG = *anybody can get it*: et opslag med 17 strimler på en mur om natten, som alle kan rive af. Ét kamera, ingen klip, og alt sker med papir: det vendes, brænder, krølles, glider, får huller, rives af, klistres til og blæses væk. Rapperen er fotokopier, som der bliver tegnet på med tusch. Kold mur, varm gadelampe, neongul og ren Anton. Strimlerne tæller de 17, og til sidst er opslaget fyldt op igen | Quando Rondo – ABG | `abg/` | §AX | ![](preview/opslaget.jpg) |
| **Magneten** | *Come my way*: en rød magnet på et sort bord, og alt kommer dens vej. 170.000 jernspåner samler sig til Vc Barres foto, en Mercedes, et æsel, en galakse, Muybridges hest og titlen, og imellem ligger de rigtige ting: håndjern, Hennessy-etiket, AMG i krom, stopskilt, rød stilet, Rolex, danske sedler og mønter. To ens poler er *ingen besties*, og D1ma er *made in stars*. Feltlinjerne er ægte, og hvert ord skubber spånerne væk, når det lander. Én lampe, gråt og sort med rød som den eneste farve; magneten er den eneste ting fra Blender | D1ma, Vc Barre – Come my Way | `come-my-way/` | §BB | ![](preview/magneten.jpg) |
| **Indlæser** | *Og vi venter*: hele videoen er en bilannonce på en skærm i mørket, og billedet loader ulideligt langsomt. Skærmen er filmet så tæt på, at man ser hver pixel (rød, grøn og blå stribe), med fingeraftryk og støv på glasset og ét kamera uden klip. Hvert omkvæd giver finere klodser, til man ser, at det er en BMW og så en Mercedes, og så er den SOLGT. I versene popper vinduer op på ordet: en opsparing, der ikke rammer millen, *pose.zip*, det rigtige kort over Vestre Fængsel med tremmer, en søgning på *far*, der giver 404, tyve fejlvinduer på *modgang*, en lighter spejlet i glasset. Hjulet, der drejer, har Mercedes-stjernen og BMW-mærket i midten. Sort, gråt og ravgult som et blinklys; Anton | Volkan – Bimmer Eller Benza | `bimmer-eller-benza/` | §BC | ![](preview/indlaeser.jpg) |
| **23 Kilo** | *Overseas*: en åben aluminiumskuffert på check-in-vægten, set lige oppefra, og alt i sangen bliver kastet ned i den præcis på ordet. Displayet tæller fra 0.0 til 23.0 KG. Lyset skifter for hver linje (hal, dæmpet, blåt blink, sol, lygte), låget smækker, og kufferten kører gennem røntgen og ud på bagagebåndet. Ægte ting og mærker: Richard Mille, Rolex, Jeep, Maersk, Off-White og seks bilnøgler. Ren Anton trykt på foret i mørk petroleum | D-Block Europe, Central Cee – Overseas | `template/lys/kuffert/` | §BD | ![](preview/23-kilo.jpg) |
| **Pauseskærmen** | *Undervurderet*: en film på DVD til 10,- som ingen har lejet. Hver linje er et rigtigt filmklip eller foto, farvet om fra mørk navy til creme, og det store ord står bagved personen. DVD-afspilleren udfører linjen: NÆSTE, FORTSÆT, SPROG, LYDSTYRKE, ZOOM, ×8, HANDLING IKKE MULIG, KAPITELVALG og stjerner, der går fra én til fem. Det ægte DVD-logo hopper hele vejen, rammer næsten hjørnet midtvejs og rammer det præcis lige før loopet. Gult og rødt er de eneste farver | Willev – Undervuderet | `template/lys/dvd/` | §BE | ![](preview/pauseskaermen.jpg) |
| **Pilotbriller** | *Pilot* = pilotbriller. Alt er sløret og ligger i røg, og kun gennem de to glas er verden skarp. Hver linje er et par: to flyvinduer, to Rolex-ure, to horisonter fra cockpittet, to papegøjer, to fælge. Ordene er uskarpe, til de bliver sunget. Brillen er regnet i 3D med rigtigt genskin; resten er rigtige klip, fotos, covers og ægte ting | Benny Jamz – Pilot | `template/lys/briller/` | §BF | ![](preview/pilotbriller.jpg) |
| **Uendeligt zoom** | *Stor mand*: kameraet trækker sig ud hele vejen, og hvert billede viser sig at være en lille ting i det næste: kortet over Jylland er etiketten på en plade, pladen sidder i et ur, uret er et klistermærke på en dollar, dollaren sidder i en brødrister, og sådan videre, til man ser, at det hele sidder på én stor mand over Aarhus. Han står selv som et lille billede på kortet i begyndelsen. Rigtige fotos trykt i to farver, blå kuglepen og gul, med trykkeriets prikker på papir; tegnede mænd med kuglepen; Anton, der bliver fyldt ud på ordet. Ingen klip | Tobias Rahim, Andreas Odbjerg – Stor Mand | `template/lys/zoom/` | §BG | ![](preview/uendeligt-zoom.jpg) |
| **Guldfiskeposen** | *Klar som en plastikpose*: en guldfisk i en gennemsigtig pose vand, vundet i Tivoli. Posen er hjertet. Den hænger i én snor hele vejen, uden klip, og alt andet skifter omkring den på ordet: kat, haj, tusindvis af grå fisk, et hoved i profil med posen som hjerne, et kromkranie med fisken fast i øjet, en finger der banker, en lighter der ikke kan brænde den, en Mercedes. På *hjerte* bliver posen til et hjerte og slår rødt på hvert *boom*, på *gå* knækker snoren, og på *fast* sidder den fast i superlim. Prismærket kommenterer hver linje (1, 2, TRO, KLAR, 128 BPM, MIN). Vandet bryder lyset som en rigtig linse. Navy, koral og lidt grønt; ren Anton i creme | Emil Stabil – Boom Boom Boom | `template/lys/pose/` | §BH | ![](preview/guldfiskeposen.jpg) |
| **Ekstratoget** | *Ekstra* = ekstratog. Ét kamera kører langs et endeløst nattog uden klip: vogne af mørkeblåt stål og messing under gadelamper, sne i luften, og i hvert vindue et rigtigt filmklip bag gardiner og en bordlampe. Linjen sker på toget: rullegardin ("Forstyr ikke"), øjne der bliver til katteøjne, Mærsk-containere hvor porten ruller op til danske sedler, dobbeltdækker fuld af munde, Rejsekort-stander med grøn OK, fire røde signaler på *nej nej nej nej*, station med skiltet MIN EGEN BY, gul køreplan på *en plan*, og toget som ring om månen. Kold navy med ét varmt lys; ren Anton i creme og lampegult | Kesi – Ekstra | `template/lys/tog/` | §BI | ![](preview/ekstratoget.jpg) |
| **Vejrudsigten** | *Vi venter på solskin.* Rapperen er vejrvært, trykt på papir og klippet ud med saks, foran hele København som vejrkort: 148.771 rigtige huse med skygger efter solens stilling, glimt i havnen og fotograferede skyer over tagene. Kameraet rejser i ét stræk, og hver linje er et sted med sit eget vejr: hedefri, lyn, syndflod i gaderne, solopgang fra Øresund, termometer der måler år, regn af 1000-kr.-sedler, koldfront af politi, natteby med ur, ti sole i elefanthue, hundrede små flag med 9°, og syv dagskilte på syv *na*, der vender til sol ét ad gangen. Støvede plakatfarver, solgul som eneste stærke farve; ren Anton i creme og solgul | ZK – Solskin | `template/lys/vejr/` | §BJ | ![](preview/vejrudsigten.jpg) |

Opskrifterne ligger i `.claude/skills/lyrik-videos-dk/references/scene-opskrifter.md`.

## Ældre stile (november 2026, Remotion/React)

Videoerne ligger ikke i repoet, men koden gør. De bygges med `npx remotion render` i mappen (se `.claude/skills/lyrik-videos-dk/SKILL.md` §5b).

| Navn | Udseende | Sang | Mappe |
|---|---|---|---|
| **Zira-film** | Filmisk lyrik-video med præcis ord-sync | Zira – Jovina, Zira – Tunge følelser | `videoer/zira-jovina/` (med video), `videoer/zira-tunge-foelelser/` |
| **Natby med fotos** | Natby, Strøget, G-klasse, tegnede (cel-shadede) figurer | Node – Pull Up | `node-pull-up/` |
| **Vektor-hverdag** | Vektor-figurer, skole, klasseværelse, boligblok, egne tekst-stile pr. linje | Gigis – Gertrud | `gigis-gertrud/` |
| **Varm nattegade** | Én tagning gennem en detaljeret nattegade, bil-cockpit, café-bord, film-look | Lamin – 100% | `lamin-100/` |
| **Stuen om natten** | Én tagning gennem en stue om natten | Will – Sætter Sig Fast | `will-saetter-sig-fast/` |
| **Neon-avatar** | Neon-avatar-stil | Branco – Ingen Introduktion – 4x4 | `branco-4x4/` (+ skill `.claude/skills/neon-avatar-lyric-stil/`) |
| **Ægte 3D-gade** | Ægte 3D med egen karakter, 3D-gade og sæt-stykker | Branco – 4x4 (3D) | `branco-3d/` |

Flere grundstile (piktogram, papirklip, filt-collage, 404-nat, grøn ild, navy streg, VHS, graffiti, chat, månegade m.fl.) står i stil-kortet i `.claude/skills/lyrik-videos-dk/SKILL.md` §2.

## Fra andre grene og brugerens anden konto (koden ligger nu i `arkiv/`)

Hentet ind 2026-12-24, så de kan bruges herfra. Færdige film, sange og lyd er ikke kopieret; grenen står i tabellen. Fuld Tank ligger i `template/aegte-3d/`, Gips & Guld i skillet `gips-og-guld-lyric-stil`, og Papirteatret er en opskrift i `.claude/skills/lyric-video-ultimate/references/stil-register.md`.

| Stil | Udseende | Kort fortalt | Sang | Mappe | Gren | Preview |
|---|---|---|---|---|---|---|
| **3D-gården** | 3D | Boligblokke i skumring som en by i 3D: kameraet flyver mellem dem med politilys, helikopter og vinduer, der tændes | ZK, Sivas – Drama | `stile/arkiv/3d-gaarden/` | `cool-allen-vh9yns` | ![](preview/3d-gaarden.jpg) |
| **Skakbrættet** | 3D | Et skakparti på sort marmor under én spot. Rapperen er den sorte konge, og hver linje er et træk | S1 – Bin Laden | `stile/arkiv/skakbraettet/` | `cool-allen-vh9yns` | ![](preview/skakbraettet.jpg) |
| **Levende oliemaleri** | rapperens foto | Rapperens musikvideo malet om til et levende oliemaleri, hvor munden følger teksten | Gilli – Baiana | `stile/arkiv/levende-oliemaleri/` | `cool-allen-vh9yns` | ![](preview/levende-oliemaleri.jpg) |
| **Winwin-papirklip** | rapperens foto | Sort papir med afrevne sort-hvide fotostrimler og én rød farve | Noah Carter – winwin | `stile/arkiv/winwin-papirklip/` | `cool-allen-vh9yns` | ![](preview/winwin-papirklip.jpg) |
| **Forruden** | flad grafik | Hele sangen set gennem forruden på en bil | S1 – Bin Laden | `stile/arkiv/forruden/` | `cool-allen-vh9yns` | ![](preview/forruden.jpg) |
| **404-nat-gradient** | flad grafik | Bløde natscener med farveovergange, hætte-figur bagfra, måne og regn | Carmon – Præsident | `stile/arkiv/gradient-nat-404/` | `cool-allen-vh9yns` | ![](preview/gradient-nat-404.jpg) |
| **Engangskameraet** | flad grafik | Fest i solen fotograferet med et engangskamera, billede efter billede | TopGunn – Nik & Jay | `stile/arkiv/engangskameraet/` | `cool-allen-vh9yns` | ![](preview/engangskameraet.jpg) |
| **Poolen** | flad grafik | En pool set oppefra med badedyr og ord som badebogstaver | TopGunn – Nik & Jay | `stile/arkiv/poolen/` | `cool-allen-vh9yns` | ![](preview/poolen.jpg) |
| **Hjem fra fabrikken** | flad grafik | Creme papir, sorte silhuetter og én blå farve: arbejdsdagen som piktogrammer | Andreas Odbjerg – Hjem fra fabrikken | `stile/arkiv/hjem-fra-fabrikken/` | `cool-allen-vh9yns` | ![](preview/hjem-fra-fabrikken.jpg) |
| **Natsejlads** | flad grafik | En båd på havet om natten i flade lag | D1ma – Offline | `stile/arkiv/natsejlads/` | `brave-thompson-xc76ci` |  |
| **Skomagerens Nat** | flad grafik | En skomagers værksted og by om natten, malet i lag | Chrome!, Skomager – Timberlands | `stile/arkiv/skomagerens-nat/` | `hej-c3ai47` |  |
| **Natkridt** | streg | Hvidt kridt på våd asfalt om natten | King Von – Don't Want to Be Me | `stile/arkiv/natkridt/` | `zen-tesla-f4j2ii` | ![](preview/natkridt.jpg) |
| **Kridt på coverets væg** | streg | Coverets egen væg, hvor historien bliver tegnet med kridt | Ukendt Kunstner – Begyndelsen | `stile/arkiv/kridt-paa-coveret/` | `cool-allen-vh9yns` | ![](preview/kridt-paa-coveret.jpg) |
| **Den levende seddel** | tryk og papir | Alt er graveret som på en pengeseddel, og stregerne lever | NorthSideBenji – Left Hollywood | `stile/arkiv/den-levende-seddel/` | `zen-tesla-f4j2ii` | ![](preview/den-levende-seddel.jpg) |
| **Graveret Seddel** | tryk og papir | Pengeseddel-gravering med rapperen som portræt | Benny Jamz, Gilli – Chicagenhagen | `stile/arkiv/graveret-seddel/` | `inspiring-clarke-rmbrr6` | ![](preview/graveret-seddel.jpg) |
| **Seddel-gravure** | tryk og papir | Kobberstik i én farve på tonet seddelpapir med guldfolie og UV-lys | Larry – 16 | `stile/arkiv/seddel-gravure/` | `hej-9e7wjn` | ![](preview/seddel-gravure.jpg) |
| **Vandmærket** | tryk og papir | Kobberstik, hvor motivet først ses som vandmærke, når lyset kommer | Gilli, Kimbo – Bagmand | `stile/arkiv/vandmaerket/` | `elegant-newton-m22s50` |  |
| **Solkopien** | tryk og papir | Cyanotypi: hvide aftryk på blåt papir, som solen fremkalder | Ukendt Kunstner – Uden Dig | `stile/arkiv/solkopien/` | `zen-tesla-f4j2ii` | ![](preview/solkopien.jpg) |
| **Voksprintet** | tryk og papir | Afrikansk voksprint på stof: mønstret bliver til tingene i sangen | Ndotz – Embrace It | `stile/arkiv/voksprintet/` | `zen-tesla-f4j2ii` | ![](preview/voksprintet.jpg) |
| **Blik-jackpotten** | tryk og papir | Trykt blik som gammelt legetøj (gambling-ord censureres) | Ndotz – Embrace It | `stile/arkiv/blik-jackpotten/` | `zen-tesla-f4j2ii` | ![](preview/blik-jackpotten.jpg) |
| **Filt-collage** | tryk og papir | Lys sommer klippet i filt og papir med dukkefigurer på tur | Jakob Theander – Sommer | `stile/arkiv/filt-collage/` | `cool-allen-vh9yns` | ![](preview/filt-collage.jpg) |
| **Rosevinduet** | tryk og papir | Et stort rundt kirkevindue i farvet glas, der drejer | Pop Smoke – Got It On Me | `stile/arkiv/rosevinduet/` | `zen-tesla-f4j2ii` | ![](preview/rosevinduet.jpg) |
| **Kirkevinduet** | tryk og papir | Glasmosaik, hvor hver rude er en linje, og lyset vandrer igennem | Gilli, Atypisk, Kesi – Kærlighed | `stile/arkiv/kirkevinduet/` | `wonderful-einstein-u49yw4` | ![](preview/kirkevinduet.jpg) |
| **Airbrush-trøjen** | tryk og papir | Airbrush på en t-shirt: farven bliver sprøjtet på stoffet | Lamin – Enzym | `stile/arkiv/airbrush-troejen/` | `clever-dijkstra-ton5xm` |  |
| **Impasto-hjørnet** | tryk og papir | Tyk oliemaling med tydelige penselstrøg på et gadehjørne | Benny Jamz, Noah Carter – Outside | `stile/arkiv/impasto-hjoernet/` | `focused-galileo-0psnqc` |  |
| **Monaco-guld** | tryk og papir | Grøn filt, guldfolie og spillekort med rapperne. Brug kun version 2 uden gambling, TikTok afviste den første | Jimilian, Fouli – Monte Carlo | `stile/arkiv/monaco-guld/` | `hej-2hxtmo` |  |
| **Skærmtid** | skærm | Telefonens skærmtid, notifikationer og apps fortæller sangen | Noah Carter – winwin | `stile/arkiv/skaermtid/` | `cool-allen-vh9yns` | ![](preview/skaermtid.jpg) |
| **Neongaden** | lys på sort | En våd gade om natten, hvor ordene er neonskilte | Noah Carter – winwin | `stile/arkiv/neongaden/` | `cool-allen-vh9yns` | ![](preview/neongaden.jpg) |
| **Det gyldne regnmaleri** | lys på sort | Guld og regn på mørk bund, malet i lys | Dave, Tems – Raindance | `stile/arkiv/det-gyldne-regnmaleri/` | `zen-tesla-f4j2ii` | ![](preview/det-gyldne-regnmaleri.jpg) |
| **Lang lukketid** | lys på sort | Natfoto med lysstriber: ord og ting er malet af baglygter | Mas – Småting | `stile/arkiv/lang-lukketid/` | `hej-5fvhcl` |  |
| **Dugget rude (vinterstue)** | foto af en ting | Fotos bag en dugget rude i en varm stue om vinteren | Gilli, Amina – Winter Season | `stile/arkiv/dugget-vinterstue/` | `eloquent-babbage-mnpwax` | ![](preview/dugget-vinterstue.jpg) |
| **Motorhjelmen** | foto af en ting | Alt spejler sig i lakken på en motorhjelm | Cizzo – 26 | `stile/arkiv/motorhjelmen/` | `magical-ride-at3g2o` | ![](preview/motorhjelmen.jpg) |
| **Fotocollage på opslagstavle** | foto af en ting | Udklippede fotos på en opslagstavle med rød snor, og kameraet flyver mellem lagene | eksempel (Hele historien) | `stile/arkiv/fotocollage-opslagstavle/` | `magical-ride-at3g2o` | ![](preview/fotocollage-opslagstavle.jpg) |

## Stile, der er deres eget skill

De ligger i `.claude/skills/` og er grundstile uden en bestemt sang.

| Stil | Udseende | Kort fortalt | Skill |
|---|---|---|---|
| **VHS-studie** | rapperens foto | Et næsten sort studie på et VHS-bånd med rapperen som udklip i to farver i midten | `vhs-studie-lyric-stil` |
| **Piktogram** | flad grafik | Creme papir, flade sorte silhuetter og ét rødt. Et nyt enkelt billede for hver linje | `piktogram-lyric-stil` |
| **Natkørsel** | flad grafik | Kameraet følger en sort bil gennem en navy streg-by om natten | `natkoersel-lyric-stil` |
| **Én tagning** | flad grafik | Ét kamera gennem en detaljeret illustreret by uden klip | `en-tagning-lyric-stil` |
| **Nat-streg** | streg | Creme streg på dyb navy med sorte silhuetter og én koral farve | `nat-streg-lyric-stil` |
| **Månegaden** | streg | Hvid streg på sort: en silhuet går ned ad en dyb gade under en kæmpe måne | `maanegade-lyric-stil` |
| **Graffiti** | streg | En betonmur, hvor spraydåsen maler hvert ord og hver tegning | `graffiti-lyric-stil` |
| **Mørkt papirklip** | tryk og papir | Sort karton, lysegrå bogstaver og filt i grå, blågrå og ét rødt | `papirklip-moerk-lyric-stil` |
| **Krypteret chat** | skærm | En mørk, grøn, krypteret chat, der låses op ord for ord | `krypteret-chat-lyric-stil` |
| **Grøn ild (tegnet)** | lys på sort | Figurer af grøn flamme i en næsten sort verden | `groen-ild-lyric-stil` |

## Seneste medier

Står i `historik.json` med udseendet (`ud`) for hver video. Lodtrækningen bruger den til at undgå gentagelser.
