# Rigtige billeder og rigtigt lys: motoren til den rigtige stil

Lavet 2026-12-24, fordi brugeren skrev om de flade idéer: "det er ikke den rigtige stil … det ligner ikke det samme", og bad om stile som i referencerne: rapperens fotos og musikvideo, rigtige ting, og nogle gange én ting fra Blender. **Begynd her, når en ny video skal bygges.** Motoren giver lampe, skygger, korn, mørke kanter og den rene skrift, så billedet ligner noget, der er filmet. Idéen skal stadig være ny og komme fra sangen.

![](../../stile/seks-nye-stile.jpg)

![](../../stile/seks-stile-7-12.jpg)

Brugeren har fået dem som to klip på 36 s med numre: 1-6 (`eksempel/`) kl. 13 og 7-12 (`eksempel2/`) om aftenen. Siger de "lys stil 3" eller "brug TV-muren": `python3 stile/vaelg_stil.py --brug "lys stil 3"`. (Rene numre fra 1 til 16 er de 16 klip, for det ark er nyest.)

**Nyest: alle 16 referencer som klip på 10 sekunder** (2026-12-25): `de16/`, med ét fælles værktøj (`f16.py`) og én fil pr. stil. Se `references/de-16.md`. Den korteste vej til et nyt klip er at kopiere det af dem, der ligner mest.

**Tre hele videoer, der er bygget præcis efter brugerens referencer** (2026-12-24 aften): `projektor/` (Gadepenge → Lamin), `fotokopi/` (Top Boy → Node) og `lysbord/` (Holy Moly → Branco). Peger brugeren på en af deres egne videoer, så begynd dér. Hver har en README med målene i px. Prøvebilleder, render og levering: `vaerktoej/ark.sh`, `stor.sh`, `byg.sh`, `lever.sh`.

| Nr. | Navn | Sang | Idéen | Det rigtige i billedet | Blender |
|---|---|---|---|---|---|
| 1 | **Mørkekammeret** | Ukendt Kunstner – Jesu Blod | "Vende min sjæl på vrangen": fotoet ligger i fremkalderen som negativ, og på *vrangen* bliver det vendt. På *scenen* tændes det hvide lys som et spot | pressefotoet, en bakke, metalbord, væske med bølger | nej |
| 2 | **Køleskabet** | Benny Jamz – Kold Sport | Holdsport = elleve kolde Faxe Kondi som holdfoto, med anfører og rygnumre. Rim på *kold*, isen springer på *topform*, B-holdet ligger bulet på hylden under, og bolden stopper døren på *stop'* | dåsernes ægte logo, coveret som magnetfoto, huskesedlen, dug og rim | hylden og dåserne: fire stillbilleder |
| 3 | **TV-muren** | Sondergaard – Chat Freestyle | Hele Danmark ser med: chatten ruller på gamle fjernsyn, tælleren løber, og på *mig* bliver de syv skærme til hans ansigt | fotos og covers af ham, bykort, sne og striber | fjernsynene: ét stillbillede og ét lag lys pr. skærm |
| 4 | **Vandpytten** | D1ma – Moonlight | Alt ses som spejling i våd asfalt. Månen danser på slaget, telefonen *ringer*, så der kommer ringe i vandet, og et vindue tændes på *derhjemm'* | asfalt, en gade om natten, månen, coveret på en iPhone | nej |
| 5 | **Sandet** | Gilli, Kesi, Sivas – Rica | Et flys skygge suser over stranden på *fart på*, og et boardingkort lander for hver by | sand, palmeskygger, polaroids af de tre, Avianca og Aeromexico | nej |
| 6 | **Søgelyset** | Ukendt Kunstner – Mand over bord | Sort hav om natten, og en lyskegle leder. *Sorger* flyder og synker, og redningskransen lander på *bord* | havet (rigtige bølger), kransen, linen | kransen og huen: 63 billeder |
| 7 | **Fotoautomaten** | Branco – Ingen introduktion | "Fire brødre" er de fire billeder på strimlen, og fire strimler giver 4x4. Tælleren følger tallene, og "15 hurtig' skud" er blitzen | børstet stål, fotos og covers af ham, messinghylstre | nej |
| 8 | **Overheaden** | Gigis – Gertrud | Klasselokalet om vinteren: *02* bliver skrevet tre gange, og Gertruds tusch retter det til *10*. På *må ikk'* er hendes finger en skygge i lyset | mur, planche, støv, nakker, skyggehånd fra `skygge/` | hånden |
| 9 | **Vaskemærket** | Lamin – 100 % | Hvad er du lavet af? Stoffet bølger på *føles*, og nålen syr *100 %* med rød tråd, mens han siger det | stof, vævet mærke, broderi, nål | nej |
| 10 | **Forstærkeren** | Node – Pull Up | *Skrug op* er volumenknappen, et hak for hver gang, til den står på 11. *Designer* tænder Dior, Gucci, D&G og Prada. Viserne følger sangens lyd | metal, drejet knap, viserinstrumenter | nej |
| 11 | **Skrivemaskinen** | Will – Sætter Sig Fast | *De samme spørgsmål*: "hvad gemmer du?" linje efter linje. På *sætter sig fast* rammer bogstaverne samme sted, og typearmene filtrer sig sammen | papir, blæk, farvebånd, 42 typearme | nej |
| 12 | **Dråbebrevet** | Zira – Jovina | *Græde en sø*: dråberne falder på brevet, forstørrer ordene og bliver til en sø. På *dø* er blækket væk | papir i vinduessol, vand der bryder lyset | nej |

**Syvende sted, hele videoen:** `skygge/` er sollys på en væg med hænder, hoveder, palmer, vinduer, persienner og ting, som skyggerne kan røre ved (Skyggehånden, Hajde, §AW). Se `skygge/README.md` og `skygge/oversigt.jpg`.

**Ottende sted, hele videoen:** `opslag/` er papir på en mur om natten: ark, der smækkes op, vendes, brænder, krølles, får huller og blæser væk, og strimler, der rives af (Opslaget, ABG, §AX). Se `opslag/README.md`.

**Niende sted, hele videoen:** `magnet/` er 170.000 jernspåner på et sort bord med en rød magnet: fotos, biler, dyr og ord samler sig af spåner, og rigtige ting ligger ovenpå (Magneten, Come my Way, §BB). Der ligger også ting klippet fri til alle stile: håndjern, kromkranie, stopskilt, stilet, redningskrans, galakse, æsel og en galopperende hest. Se `magnet/README.md` og `magnet/oversigt.jpg`.

**Tiende sted, hele videoen:** `skaerm/` er en skærm filmet tæt på: rigtige LCD-pixels, dybdesløring, fingeraftryk og støv på glasset, bevægelsessløring og et kamera, der kører hen over en side med vinduer, knapper, mus, kort og et billede, der loader i klodser (Indlæser, Volkan, §BC). Se `skaerm/README.md`.

**Ellevte sted, hele videoen:** `kuffert/` er en verden set lige oppefra, hvor rigtige ting falder ned på ordet: aluminiumskuffert med låg i ni vinkler, vægt med display, røntgenmaskine, toilet med hvirvel, bagagebånd og palmeskygger (23 Kilo, Overseas, §BD). Fotostudiet i Blender ligger i `kuffert/st/`. Se `kuffert/README.md`.

**Tolvte sted, hele videoen:** `dvd/` er rigtige filmklip, der skifter for hver linje, og en DVD-afspiller ovenpå: fælles farve fra navy til creme, ord bagved personen i levende film, menuer, lydstyrke, zoom, spolestriber, ridset skive og DVD-logoet, der hopper (Pauseskærmen, Undervuderet, §BE). Den viser også, hvor man henter klip med fri licens. Se `dvd/README.md`.

**Trettende sted, hele videoen:** `briller/` er en verden, der kun er skarp gennem to brilleglas: guldbrille med rigtigt genskin, glas med forstørrelse, farvekant og dug, ægte skiveformet uskarphed, røg fra rigtige klip og et kameraspor, der følger brillen (Pilotbriller, Pilot, §BF). Samme trick kan bruges med lup, kikkert, kamera eller nøglehul. Se `briller/README.md`.

**Fjortende sted, hele videoen:** `zoom/` er ét kamera, der trækker sig ud hele vejen, så hvert billede bliver til en lille ting i det næste, og et trykkeri, der gør alle fotos til to farver blæk på papir: blå kuglepen og gul (Uendeligt zoom, Stor Mand, §BG). Der ligger også kuglepensstreg, skravering og en lille tegnet mand med led. Se `zoom/README.md`.

**Femtende sted, hele videoen:** `pose/` er én gennemsigtig ting med vand, der bryder lyset som en rigtig linse: pose og hjerte med folder, vandspejl, dug, tryk og buler, en rigtig guldfisk der svømmer, ting der synker i vandet, og et prismærke der kommenterer linjen (Guldfiskeposen, Boom Boom Boom, §BH). Samme regnestykke kan bruges til glas, flaske, snekugle og isterning. Se `pose/README.md`.

**Sekstende sted, hele videoen:** `tog/` er ét kamera, der kører langs et nattog uden klip: vogne af rigtigt stål og messing under gadelamper, der kører forbi, filmklip med ægte dybde bag hver rude, gardiner og lamper, lysende tavler, sne i rummet, station, signaler, tunnel og et tog, der bøjer sig til en ring om månen (Ekstratoget, Ekstra, §BI). Kan også bære bus, metro, facade eller butiksgade. Se `tog/README.md`.

**Syttende sted, hele videoen:** `vejr/` er hele København set oppefra med 148.771 rigtige huse, der kaster skygge efter solens stilling: sol, regn, oversvømmelse, solopgang, nat med gadelys og gråvejr. Ovenpå ligger emaljeskilte, fotograferede skyer, danske mønter og sedler, og rapperen som papudklip (Vejrudsigten, Solskin, §BJ). Kan også bære en jagt, en bestemt bydel, et bus- eller taxakort og en anden by. Se `vejr/README.md`.

**Attende sted, hele videoen:** `klippet/` er sort-hvide papirfotos, der fylder hele skærmen, og en saks, der klipper personer og ting ud på ordet. Gennem hullet ses et foto i farver, som ligger et stykke bagved, med rigtig skygge fra papirkanten. Stykket falder ud mod os, og hele billedet kan smides, rives, klippes over og vendes om til Fujifilms bagside (Klippet ud, Er Her, §BK). Kan også bære gruppefotos, familiealbum, breakup og før/nu.

**Nittende sted, hele videoen:** `fyr/` er fyrværkeri i mørke over våd asfalt og vand: gnister med rigtig fart, tyngde og luftmodstand, som lyser rigtige fotos op i deres egen farve, og et spejlbillede af det hele. Figurer af gnister (stjerne, hjerte, tommelfinger, spørgsmålstegn), kometer, fontæner, lunte, vandringe, røg som overgang og 24 færdige ting (Batteriet, Stjerneskud, §BL). Kan også bære lyn, bål, koncert, stadion og en by, der bliver oplyst i glimt. Se `fyr/README.md`.

**Tyvende sted, hele videoen:** `graes/` er en rigtig plæne set lige oppefra, lavet strå for strå og klar som færdige plader. Man kan farve, male, trampe, vande og lyse på den: fotos gror frem i gult og grønt græs, tekst er stribemaling, der er fodspor, hjulspor, lange skygger, ting i græsset, lamper og et helt døgn i syv slags lys (Plænen, Kongens Have, §BM). Plænen har ingen ende, så kameraet kan køre videre i alle retninger. Kan også bære fodbold, festival, sommer, kirkegård, villavej og alt, der handler om at være væk. Se `graes/README.md`.

**Enogtyvende sted, hele videoen:** `fedtstift/` er rigtige sort-hvide fotos, hvor én gul fedtstift tegner det, der mangler. Strøgene er voksede og levende, bliver tegnet i den rækkefølge en pen ville tage dem, kan følge omridset af et rigtigt foto og løbe væk igen. Der er 2,5D-kamera, lyslæk, filmstrimmel, Danske Bank på mobilen og færdige strøg til jet, yacht, Mercedes, Rolex og 1000-kr.-sedlen (Gul streg, Tjep, §BN). Kan også bære savn (den, der mangler, er tegnet ind), barndom, planer, løgne og alt, der er "næsten". Se `fedtstift/README.md`.

**Toogtyvende sted, hele videoen:** `ledning/` er ét langt hvidt høretelefonkabel på rigtigt denim, set lige oppefra, der på ordet strammer sig til det, der bliver sunget: pære, flamme, hjerte, g-nøgle, løve, hus, bil, guitar. Der er broderi tråd for tråd, film, der bliver syet eller bleget ned i stoffet, en diskokugle med ægte spejlinger, en iPod med levende skærm og en rejse uden klip, der ender, hvor den begyndte (Ledningen, Music All Over Her Body, §BO). Kan også bære telefonopkald (spiralledning), strikketøj og garn, snørebånd, opladere, lænker og alt, der binder to sammen. Se `ledning/README.md`.

**Treogtyvende sted, hele videoen:** `hotel/` er en hotelfacade om natten med 6400 vinduer, der hver er en billedprik og tæt på et rigtigt værelse. Rapperens foto, en motorvej, en sol eller et ord tænder vindue for vindue på slaget. Der er tagskilt, HOTEL-skilt, gade med våd asfalt og biler, himmel fra dag til nat, et banner der ruller ned, og et kamera, der flyver fra fortovet til taget uden klip (Hotelfacaden, Shen Mao, §BP). Kan også bære ensomhed (ét vindue er tændt), naboer, blokken, fest og 'alle kigger på mig'.

**Fireogtyvende sted, hele videoen:** `udenfor/` er en verden set gennem en telefon. Først er storyen hele skærmen, og så trækker kameraet sig ud, til man ser hånden, telefonen og hvordan billedet er lavet: flyvinduet er et toiletbræt, stranden er en plakat. Der er varmt lys i storyen og koldt lys udenfor, og kun rødt beholder farven. Storyens knapper, afstemning, musikmærke, beskeder og "Set af 3" er med (Uden for billedet, Napoli, §BQ). Kan også bære løgne, facade, savn ("se, hvor glad jeg er"), berømmelse, rejser og alt, der ser anderledes ud end det er. Se `udenfor/README.md`.

**Femogtyvende sted, hele videoen:** `uro/` er ét ur i ægte metal, lavet uden Blender: dele med højde, børstning og blanke kanter, der bliver lyst op af lamper og en spejlet softboks. Skiven er rapperens foto, viserne har skilte og gør, hvad linjen siger, og der er tæller, billedrude, glas med revner og fingeraftryk, en låge i brystet og et helt værk nedenunder med tandhjul, uro, medaljon, klokke og gangreserve. Kameraet går fra hele uret til nærbilleder og ned gennem hullet uden klip (Uroen, Vis dit hjerte, §BR). Kan også bære ventetid, alder, løfter, luksusure, "for sent", hemmeligheder og alt, der skal passe sammen. Se `uro/README.md`.

**Seksogtyvende sted, hele videoen:** `loegn/` er en løgnedetektor set lige oppefra. Maskinen er den ene Blender-ting, renderet én gang pr. lampe, så lyset kan skifte uden en ny render. På papiret ligger rigtige fotos, rigtige ting og blæk, der bliver skrevet på ordet, og siderne rykker op på slaget. Der er stempel, blindtryk i strejflys, huller med lys bag, en dør man kører ind gennem, og papir, der bliver flået af (Løgnedetektoren, I Know, §BS). Kan også bære jalousi, forhør, hemmeligheder, hjertebanken, jordskælv og alt, der kan måles. Lyspladerne ligger klar, så Blender er ikke nødvendig. Se `loegn/README.md`.

**Coveret som sted (2026-12-30):** `cover/` tager tingene ud af sangens cover, laver coverets bund til en hel 9:16-flade og skriver ord og mærker i coverets eget materiale. Bygget efter brugerens reference Molo – Udsigt og prøvet på det cover. Se `cover/README.md`.

**Tiende sted, hele videoen:** `rundt/` er runde ting i skarp sol lige oppefra, der ruller, vender og hældes over i hinanden (En omgang til, Søndagsbarn, §BT). 37 ting ligger færdige i to slags lys: Rolex, Canon-linse, stråhat, parasol, Cadillac-fælg, vinglas, Moët, pandekager, Roomba, Jacuzzi, badeand, ring, vækkeur, diskokugle, buket m.m. Se `rundt/README.md`.

**Syvogtyvende sted, hele videoen:** (KUN når brugeren siger navnet, brugeren 2026-12-31) `oplysning/` er ægte oplysningsfilm fra 1950'erne i 9:16: et 4:3-klip fra Internet Archive bliver gjort skarpt og løber ud i overbelyst hvidt, så teksten har ro, og én rød Dymo-mærkat er den eneste farve (Oplysningsfilmen, Hverdagsting, §BU). Der er 25 overgange i film (billedet hopper i porten, filmen brænder, negativ, ind i pupillen), nedtællingscirkel med ugedag, garantibevis, der rives over, og et værktøj til at finde, hente og opskalere gamle film. Se `oplysning/README.md`.

**Otteogtyvende sted, hele videoen:** `chauffoer/` er en bil om natten set fra bagsædet: AI-plader, hvor ruder, spejle og skærme er skåret ud, med video bagved, og lys i to farver, der slår på slagene (Uden chauffør, Hverdagsting, §BV). Motoren kan bruges til ethvert sted med ruder eller skærme: tog, fly, butik, værelse, elevator. Se `chauffoer/README.md`.

**Niogtyvende sted, hele videoen:** `elevator/` er tre fotografiske elevatorer (slidt, stål, guld), hvor dørene går op og i på ordet med video, foto eller et andet billede bag, så lyset falder ind i kabinen. Der er LED-display med kurve og tal, knappanel med ringe, der tænder, etager, der suser forbi åbne døre, prislapper, penge, der vælter ud, overvågningsskærm og frit fald (Elevatoren, AMG, §BW). Pladerne ligger færdige, og alt med to døre kan bruge samme motor: tog, garage, pengeskab, varevogn, saloon. Se `elevator/README.md`.

**Tredivte sted, hele videoen:** `taendstik/` er tændstikker, ild og røg i makro: en tændstik langs enhver kurve (den kan danse, blive til et hjerte eller sno sig om en anden), flammer, der selv er lampen, røg, der skriver ord, og et felt af 13.000 svovlhoveder, der viser et foto (Tændstikkerne, Vi varme, §BX). Flammen, røgen og gnisterne kan lægges ind i alle andre stile. Se `taendstik/README.md` og `taendstik/start.py`.

**Enogtredivte sted, hele videoen:** `spar_es/` er to ark papir, et sort oven på et hvidt, hvor alt, der krydser stregen, skifter farve (Spar es, Bandolero, §BY). Passer til alle covers og idéer med to halvdele. Her er også: foto trykt på papir, guld- og platinplader, bundter af tusindlapper, en rullende fodbold, der bliver til en mønt, papir der brænder væk, ild af et foto, og en vifte af filmens egne billeder. Se `spar_es/README.md` og `spar_es/start.py`.

**Toogtredivte sted, hele videoen:** `vejmand/` er ægte danske vejskilte i ægte lys og en lille mand med led, der bor på dem (Vejmanden, Hele dagen, §BZ). Metalplader med refleksfolie, der kaster forlygter tilbage, buler, snavs, stolpe og undertavle. Et enkelt skilt kan lægges ind i alle andre stile, når teksten siger *stop*, *tog*, *hjem*, *vej* eller en by. Se `vejmand/README.md` og `vejmand/start.py`.

**Fireogtredivte sted, hele videoen:** `moentkikkert/` er en kikkert med ansigt og et glas, som hele verden bliver set igennem (Møntkikkerten, Udsigt, §CA). Rund blænde med fordrejning, farvekant, støv og fnug, dobbeltsyn og et metalblad, der falder ned. `linse()` kan lægges foran alt i de andre stile, når teksten siger *se*, *langt væk* eller *spotter*. Se `moentkikkert/README.md` og `moentkikkert/start.py`.

**Femogtredivte sted, hele videoen:** `papir/` er **papirklip med rigtigt lys** (Det orange ark, Orange Freestyle, §CB): hver form får en højde over bordet, og lampen regner selv skyggerne ud. Bogstaver klippet med få snit, papirfolk med led, ting der klapper op, løse ark i vind, dag og nat, og et panorama, der er en ring. **Begynd her, når lodtrækningen giver papirklip.** Se `papir/README.md` og `papir/start.py`.

**Seksogtredivte sted, hele videoen:** `flipbog/` er **rigtig film og fotos tegnet om med blyant** på koldt papir, og et varmt lys, der kun kommer ind gennem huller i siden (Flipbogen, Losses, §CC). `blyant()` gør ethvert klip til en tegning, der lever, `Side()` skærer hullet og lader lyset løbe ud på papiret, og `blad()` vender siden. Der er 12 slags sideskift. **Begynd her, når lodtrækningen giver streg.** Se `flipbog/README.md` og `flipbog/start.py`.

**Syvogtredivte sted, hele videoen:** `modlys/` er **alt som ren lysstyrke med coverets egne farver til sidst** (Modlyset, Entré, §CD): publikum og hænder i silhuet foran ét scenelys i røg, ord, der tænder som lamper med stråler, rapperen på en LED-væg, og 14 overgange lavet af lys, røg og hænder. **Begynd her, når coveret har ét stærkt lys, eller når sangen er en koncert, en nat eller en fest.** `ordlys()` og `forbered.py` (optagelse → silhuet) kan bruges i andre stile. Se `modlys/README.md` og `modlys/start.py`.

**Otteogtredivte sted, hele videoen:** `nordvaeg/` er **stof, der er syet og pustet op i kode, som et landskab** (Nordvæggen, North Face, §CE): dunjakke med rigtige folder, sne i folderne, smeltevand, lynlås med tænder, ægte broderet logo og en film kastet op på stoffet. **Begynd her, når sangen handler om tøj, kulde, varme eller om at komme op.** `skriv()` (ord af sne eller trykket ned i den), `projekt()` (musikvideo på stof) og `klods.Fig` (figur med skygge, kantlys og snekappe) kan bruges i andre stile. Se `nordvaeg/README.md`.

**Niogtredivte sted, hele videoen:** `maanetryk/` er **rigtige gamle træsnit skilt ad i plader og trykt igen på washi-papir** (Månetrykket, Feelings, §CF): fem farver med hver sin forskydning, våd farve der tørrer, en varm lampe bag papiret, skrift der skifter farve i månens kant, og den udskårne træblok i rigtigt lys. **Begynd her, når sangen handler om natten, månen, havet, kærlighed eller noget gammelt.** `overgang.py` (krølle, rive, vende, gnide, vandkant) virker på alle færdige billeder, og `Blok` laver ethvert motiv til en udskåret træblok. Se `maanetryk/README.md`.

**Fyrretyvende sted, hele videoen:** `synsbedrag/` er **23 rigtige synsbedrag i foto, kode og lidt Blender** (Synsbedraget, Bedrag, §CG). **Begynd her, når sangen handler om løgn, sandhed, facade, blik eller om ikke at være, hvad man ligner**, og når en rapper kun findes som ét foto i profil. Kan bruges hver for sig: `drejet()` (vase eller søjle drejet af enhver kurve, også et ansigts profil), `mobil()` (ting på snore, der kun er en figur fra én vinkel), `s_bedrag` (ord, der kun findes i bevægelse), `prikker()` (farveprøve), `stik()` (talende stikkontakt), `klods.py` (én klods, tre bogstaver) og `overgang.py` (iris, fliser, søjler, tåge, blink, hvirvel).

**Enogfyrretyvende sted, hele videoen:** `dashcam/` er **rigtige film af veje om natten, gjort sort-hvide med ét rødt og lagt på samme forsvindingspunkt**, så skilte, broer, tog, lastbiler og folk kan stilles på vejen i meter (Dashcam'et, Liv$til, §CH). **Begynd her, når sangen handler om bil, gade, fart, flugt, år, der går, eller om at blive ved.** Kan bruges hver for sig: `plade()` (et skilt i meter med sporing), `Klaebet` (en seddel, der klasker på ruden og bliver tørret af), `visker()` (skifter scene), `dinfart`, `portal`, `lystavle`, `byskilt`, `forbud`, `reklame` (i `ting.py`), hjelmen med spejling og stjerne, og `hud()` (dato, ur og fart). Se `dashcam/README.md`.

**Toogfyrretyvende sted, hele videoen:** `bjaelke/` er **papirklip, hvor én sort form bøjer sig om til det næste, linjen siger**, og hvor to ansigter kan deles på midten og byttes rundt (Bjælken, TopGunn – Dejlig, §CI). **Begynd her, når sangen handler om to, der ligner hinanden, om en bestemt type, eller har ord, der skal censureres.** Kan bruges hver for sig: `morf()` (en form bliver til en anden), `censur()` og `_cens()` (bjælken lægger sig selv over de rigtige bogstaver), `Portraet` (et ansigt i 20 lag papir), `pf()` (rapperen i raster, stillet efter øjnene), skole, afgangsbevis, stilet, Louis Vuitton-taske, bageplade med boller, kærestebrev, narrehue, telefon med ubesvarede opkald og saks (i `sc1.py` og `sc2.py`), og skift, hvor næste ark skubber sig ind, eller saksen klipper det over (`film.STED`). Se `bjaelke/README.md`.

**Treogfyrretyvende sted, hele videoen:** `silke/` er **rigtigt stof i bevægelse og en scene med tryllenumre** (Silkeklædet, Kidd – Buongiorno, §CJ). **Begynd her, når noget i sangen forsvinder, bliver skjult eller afsløret, eller når coveret har én farveflade, der kan blive til stof.** Kan bruges hver for sig: `fej()` (silken som overgang i alle stile), `sim()` med kugler og kasser (et klæde over hvad som helst, der så falder sammen), `duo()` (alle fotos i coverets to farver, mens den tredje overlever), `net()` og `torus()` (blankt metal: ringe, bægre, fjeder), `oeje()` (glasøjne, der kigger og blinker), `tekstbaand()` (ord på et silkebånd), `ur()` (lommeur på en rigtig tid), `cykel()` med hjul, der ruller, og `damp()` (i `sc2.py`). Se `silke/README.md`.

**Fireogfyrretyvende sted, hele videoen:** `vippekort/` er **ét billede med to sider, der skifter, når kortet vippes** (Vippekortet, Jonathan – Fake det, §CK). **Begynd her, når hver linje har to sider: løgn og sandhed, før og nu, det pæne og det rigtige.** Kan bruges hver for sig: `Kort([A, B], dybde)` med `fase()` (vip på et ord, virker med alle fotos), `linje()` (skrift, der er trykt i kortet og skifter farve med siden), `oejne()` (to fotos af samme person lagt præcis oven på hinanden), `vaeg.py` (25 kort, der vipper som en bølge og skriver ord på tværs), og overgangene i `film.py` (vend om på bagsiden, kast væk, dyk fra rund ting til rund ting, smæk oveni, lameller, bid). Se `vippekort/README.md`.

## I gang

```bash
cd .claude/skills/lyrik-videos-dk
python3 template/lys/hent.py mappe tex:asphalt_02:4k                      # materialet, kun første gang
LYS_ROD=mappe python3 template/lys/eksempel/start.py foto.jpg ud.png      # et foto på asfalt under en lampe, med skrift. Kopiér den, og byg videre
```

| Trin | Kode | Det gør den |
|---|---|---|
| Materialet | `M = Mat('asphalt_02', 1.6)` | farve, normaler, ruhed og højde fra et ægte materiale |
| Lyset | `L = flade(M, [Lampe(x, y, højde, farve, styrke, rækkevidde), …])` | fladen set lige oppefra. Styrke 1-1,5 er nok |
| Skyggen | `L *= (skygge_af(a, 5, 8, 5, .5) * skygge_af(a, 26, 40, 30, .7))[..., None]` | én smal og én blød skygge. `skygge_af` giver det lys, der er **tilbage**, så der ganges |
| Tingen | `L = laeg(L, billede, a, x, y)` | foto, logo eller Blender-ting lagt ovenpå (regnet om med `lin`) |
| Kameraet | `I = fremkald(L, t, eks=1.1, vig=.8, tone=…)` | filmkurve, glød, korn, mørke kanter, farvetone |
| Skriften | `I = skrift(I, stak(196, dict(ord=[('DET', .2)], st=112, til=2.), dict(ord=[('MIG', .6)], st=330, til=2., ind='slag', venter=0)), t)` | en lille linje og ét kæmpe nøgleord. Tallene er ordtiderne |
| Det faste | `vandmaerke(I)`, `maerkat(I, 'POV: …', t)`, `gem(I, fil)` | vandmærket, noten og filen |
| Overgange | `crt_sluk`, `sne`, `lodret`, `lysind` og funktionen `billede` i `samlet.py`, `whip` i `lys.py` | fjernsynet, der slukker, sne på skærmen, rap med kameraet, skygge ind over, og lys lige i linsen (den kan loope) |

- **Materialerne:** `python3 hent.py mappe tex:asphalt_02:4k acg:Metal009 hdri:hansaplatz model:lifebuoy:2k` (Poly Haven og ambientCG, CC0). `eksempel/materiale.py` henter alt til de seks. Kig efter flere på polyhaven.com/textures.
- **Fotos af rapperen:** `python3 stile/rapper.py "Navn" mappe/rap/kortnavn --link LINK`.
- **Prøvebilleder:** `LYS_ROD=mappe python3 eksempel/still.py s4 1.0 1.9` skriver `mappe/st/s4.png` (0,5-3 s pr. billede).
- **En scene er en fil** med `SEK`, `START`, `bag(rute)` og `billede(t, V, ren=False)`. `eksempel/samlet.py` sætter dem sammen med overgange. Seks sekunder bliver renderet på 1-4 minutter med tre processer.
- **Blender-tingene** ligger færdige i `eksempel/plader/` (fjernsyn og køleskab). Kransen laves med `ring.py 0 1` (63 billeder, ca. 12 minutter). De andre: `tvmur.py amb lys uv` og `koel.py hold|kap|rim|kaprim 100 22` (2-6 minutter pr. billede).

**Nummer 7-12** ligger i `eksempel2/` med samme opbygning: `materiale.py` henter alt, `still.py s9 1.0 5.2` laver prøvebilleder med fire processer (3-6 s), `samlet.py ark ud.jpg 60` laver hele klippet som ark på 25 s, `maal_ord.py` siger, hvilke ord der står for kort, og `del a b navn` renderer. Nyt i `faelles2.py`, som kan bruges i alle scener:

| Kode | Det gør den |
|---|---|
| `tegn(b, h, fn)` | skia-tegning som (lineær farve, alfa) |
| `Form(hoej, farve, ru)`, `bland(A, B, a)` | din egen overflade af et højdekort (presset ramme, vævet mærke, broderi), lagt sammen med et ægte materiale |
| `sdf(x, y, cx, cy, w, h, r)`, `nor(h)` | afstand til en afrundet kasse, og normaler af et højdekort |
| `foto(f, x, y, b)` | udsnit af et foto, sort-hvidt |
| `flyt(I, a, sted(cx, cy, b, h, z, rot))` + `over(L, q, a)` | læg en ting ind med drejning og størrelse |
| `kurve(sang, start, sek)` | sangens rigtige styrke pr. billede: visere, lys og rystelser, der følger lyden |

## Sådan ligner det noget, der er filmet

1. **Én lampe med et sted og en højde.** Lav lampe = lange skygger. Et koldt, svagt lys fra den anden side gør skyggerne blå i stedet for sorte. Tænd, sluk eller flyt lampen på nøgleordet.
2. **Alt kaster skygge på det, det ligger på:** en smal, mørk skygge helt tæt på og en bred, blød længere væk. Skyggen fjerner lampens lys, men ikke lyset fra himlen (se `SOLSAND` og `RUM` i `s5.py`).
3. **Regn i lineært lys**, og lad `fremkald` lave billedet til sidst. Så brænder det lyse blødt ud, og tingene hører sammen.
4. **Korn .045 er nok.** Referencerne har mindre korn, end man tror.
5. **Teksten er ren:** Anton i creme, en lille linje på 112 og ét nøgleord på 300-360 i øverste tredjedel. `skrift` giver den lidt papir og en skygge på scenen. `lys=` lader scenens lampe falde på bogstaverne.
6. **Fotoet af rapperen er en ting i scenen:** et print, en polaroid, en skærm, et magnetfoto. Han er aldrig sat ind i stedet eller handlingen.
7. **Én Blender-ting som lag:** render den for sig med dybde og samme kamera og lys, og læg den ned i scenen (`ringlag.py`). Skærme renderes sorte med ét lag lys pr. skærm og et uv-kort, og så kan alt vises på dem (`tvmur.py` og `s3.py`).
8. **Kør look-tjekket.** De seks ligger på 0,26-0,43 i "lys og skygge", referencerne på 0,42 og de flade idéer på 0,13.

## Rettet undervejs (gør det rigtigt fra starten)

- **Blitz og blink højst tre gange i sekundet** på hele skærmen. Fire skud på et halvt sekund blev til to rigtige blitz og to svage glimt.
- **Et cover med to personer er ikke et billede af rapperen.** Brug pressefotoet, solo-covers eller et cover, hvor navnet står under personen, og læs `kilder.txt`, før et ansigt kommer på.
- **Vandmærket ligger ved y 950-985.** Hold trykt tekst i scenen væk derfra.
- **Tekststakken skal slutte over y 690**, når tingen begynder dér. Mål det på det sidste ord, ikke det første.
- **Skriv det skrevne i scenen, så det ikke gentager teksten ovenover**, men spørgsmålet bag den ("hvad gemmer du?", "hvad er du lavet af?").
- **Stopper en sætning lige før næste ord**, så tag et slag mere med og ton lyden ud på 0,1 s (`lyd.py`, sidste tal), så det sidste ord når at stå.

- **Huse i en vandpyt smelter**, når bølgerne er ens for alt. Husene spejles roligt (`spejl(.36)`), og kun månen danser (`.62`).
- **Et ansigt over flere skærme** kan først kendes, når øjnene ligger på hver sin øverste skærm. Det samme med et Danmarkskort: ét kort med bynavn pr. skærm er bedre end ét kort over syv.
- **En hvid hat set oppefra er en hvid klat.** Vip den 36° mod kameraet, og gør båndet højere.
- **Ting, der flyver ind foran søgelyset, bliver sorte.** Giv dem et svagt lys fra kameraets side.
- **Dåser og flasker:** logoet skal vende rigtigt mod kameraet, og lampen skal halveres, ellers bliver hele køleskabet hvidt.
- **Tekst på både lyst og mørkt:** tegn den i to farver, og vælg efter lyset bag hvert punkt (`L_LYS` og `L_MORK` i `s2.py`).
- **Blenders EXR med flere lag er delt i flere dele.** `ringlag.hent` læser dem alle.
- **Den forrige linje skal være væk 0,1 s, før den næste kommer**, ellers står ordene oven i hinanden.

Månekortet er fra Solar System Scope (CC BY 4.0). Resten af materialet er CC0. Logoer og fotos tilhører mærkerne, fotograferne og pladeselskaberne.
