# Stil-bibliotek

Alle stile, der er lavet til lyrik-videoerne, med navn, mappe og opskrift. Hver video får en **helt ny idé** (brugerens ønske 2026-12-19 og 2026-12-23). Idéen kommer fra sangens titel og tekst, og **`python3 stile/vaelg_stil.py`** trækker, hvad billederne laves af (rapperens video/fotos, ægte ting, ægte sted, håndværk, skærm eller 3D): ca. 92 % nyt, ca. 8 % en gammel stil igen, 3D kun ca. hver 20. video (og mindst 8 videoer imellem) og aldrig samme kilde to gange i træk. Vil du genbruge en stil, så skriv bare fx **"brug stilen Telefonen på den her sang"**.

Sådan genbruges en stil:
1. Kopiér stilens mappe til en ny mappe (uden mp4-filen).
2. Lav nye ordtider til den nye sang (`timing-tools/` → `timing.js`, se `.claude/skills/lyrik-videos-dk/template/timing/README.md`).
3. Behold motoren (`index.html`, `fin.js`), rekvisitterne (`props.js` m.fl.) og stilens regler; skriv kun scenerne om, så de passer til den nye tekst (én bogstavelig scene pr. linje).
4. Regler, der altid gælder: sømløst loop, vandmærke i midten (RAPFRADK på danske sange, MUSICFRAMES på engelske), kun sangens egen lyd, LIKE / FØLG / SKRIV-outro.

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
| **Karaokemånen** | En karaokevideo fra 90'erne, hvor månen er den hoppende bold: den lander på hvert ord, præcis når det synges, og ordet farves fra venstre. Bag teksten kører rigtige farvefilm fra 1937–1961, valgt så de spiller ordet (øje, lomme, bowling, linedanser, nøglehul, avis). Alle klip har samme skiferblå måneskin med filmkorn. Slutkortet er karaoke-menuen med score | D1ma – Moonlight | `moonlight/` | §AR | ![](preview/karaokemaanen.jpg) |
| **Den røde tråd** | Coveret er blevet levende: værelset, manden bagfra og planten er klippet ud af det mørkeblå cover, og ca. 30 nye ting er tegnet i samme hvide streg med ujævn trykkant. Den eneste farve er vinen, som løber fra scene til scene og fylder manden, planten, flaskerne og bogstaverne. Hver linje har sin egen vittighed tegnet på tingene (FEJL 3:16, IKKE DRIKKEVAND, HOKUS POKUS, dage uden rødvin). Til sidst vender hele værelset på hovedet, og det er loopet. Mørkeblå, hvid og vinrød; Londrina Solid | Ukendt Kunstner – Jesu Blod | `jesu-blod/` | §AQ | ![](preview/den-roede-traad.jpg) |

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
| **Neon-avatar** | Neon-avatar-stil | Branco – Ingen Introduktion – 4x4 | `branco-4x4/` (+ skill `skills/neon-avatar-lyric-stil/`) |
| **Ægte 3D-gade** | Ægte 3D med egen karakter, 3D-gade og sæt-stykker | Branco – 4x4 (3D) | `branco-3d/` |

Flere grundstile (piktogram, papirklip, filt-collage, 404-nat, grøn ild, navy streg, VHS, graffiti, chat, månegade m.fl.) står i stil-kortet i `.claude/skills/lyrik-videos-dk/SKILL.md` §2.

## Brugt på andre grene (tælles med som gamle stile)

Lavet i andre sessioner og fra brugerens anden konto. Samlet fra commits 2026-12-23.

| Stil | Medie | Sang | Gren |
|---|---|---|---|
| **Gips & Guld** | 3D (Blender): hvid gipsby, sorte lerfigurer, guld | King Von – From The Hood | `gracious-babbage-r0its7` |
| **Dugget rude (vinterstue)** | fotos gennem duggen | Gilli, Amina – Winter Season | `eloquent-babbage-mnpwax` |
| **Ægte-3D historie** | 3D (three.js) | Fuld Tank (eksempel) | `magical-ride-at3g2o` |
| **FOTO-2.5D collage-historie** | fotocollage på opslagstavle | Hele historien (eksempel) | `magical-ride-at3g2o` |
| **Voksprintet** | tekstil/voksprint | Ndotz – Embrace It | `zen-tesla-f4j2ii` |
| **Det gyldne regnmaleri** | maleri | Dave & Tems – Raindance | `zen-tesla-f4j2ii` |
| **Poolen** | badebogstaver og badedyr i en pool | Nik & Jay | `cool-allen-vh9yns` |
| **Engangskameraet** | engangskamera | Nik & Jay | `cool-allen-vh9yns` |
| **Forruden** | bilens forrude | S1 – Bin Laden | `cool-allen-vh9yns` |
| **Skakbrættet** | skakspil | S1 – Bin Laden | `cool-allen-vh9yns` |
| **Skærmtid** | telefonskærm | Noah Carter – winwin | `cool-allen-vh9yns` |
| **Neongaden** | våd natgade med neonskilte | Noah Carter – winwin | `cool-allen-vh9yns` |
| **404-nat-gradient** | gradient-nat | Carmon – Præsident | `cool-allen-vh9yns` |
| **Filt-collage** | filt | Jakob Theander – Sommer | `cool-allen-vh9yns` |
| **Kridt på coverets væg** | kridt | Ukendt Kunstner – Begyndelsen | `cool-allen-vh9yns` |
| **Levende oliemaleri** | maleri med mund-sync | Gilli – Baiana | `cool-allen-vh9yns` |
| **3D-gården** | 3D | ZK, Sivas – Drama | `cool-allen-vh9yns` |
| **Den levende seddel** | gravering af pengeseddel | NorthSideBenji – Left Hollywood | `zen-tesla-f4j2ii` |
| **Natkridt** | kridt på våd asfalt | King Von – Don't Want to Be Me | `zen-tesla-f4j2ii` |
| **Rosevinduet** | farvet glas | Pop Smoke – Got It On Me | `zen-tesla-f4j2ii` |
| **Solkopien** | cyanotypi | Ukendt Kunstner – Uden Dig | `zen-tesla-f4j2ii` |
| **Blik-jackpotten** | trykt blik | Ndotz – Embrace It | `zen-tesla-f4j2ii` |
| **Natsejlads** | 2,5D-vektor på havet | D1ma – Offline | `brave-thompson-xc76ci` |
| **Kirkevinduet** | glasmosaik | Gilli, Atypisk, Kesi – Kærlighed | `wonderful-einstein-u49yw4` |
| **Lang lukketid** | natfoto med lysstriber | Mas – Småting | `hej-5fvhcl` |
| **Skomagerens Nat** | malet 2,5D | Chrome!, Skomager – Timberlands | `hej-c3ai47` |
| **Vandmærket** | kobberstik | Gilli, Kimbo – Bagmand | `elegant-newton-m22s50` |
| **Airbrush-trøjen** | airbrush på stof | Lamin – Enzym | `clever-dijkstra-ton5xm` |
| **Impasto-hjørnet** | oliemaleri | Benny Jamz, Noah Carter – Outside | `focused-galileo-0psnqc` |
| **Graveret Seddel** | gravering | Benny Jamz, Gilli – Chicagenhagen | `inspiring-clarke-rmbrr6` |
| **Seddel-gravure** | gravering | Larry – 16 | `hej-9e7wjn` |
| **Jackpot-casino (Monaco-guld)** | fløjl og guldfolie | Jimilian, Fouli – Monte Carlo | `hej-2hxtmo` |
| **Papirteatret** | papirklip | D1ma – Vågn op | se `stil-register.md` |

## Seneste medier

Står i `historik.json`. Lodtrækningen bruger den til at undgå gentagelser.
