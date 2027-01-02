# Kilder

| Fil | Hvad og hvem | Licens | Kilde |
|---|---|---|---|
| `template/ting/maerker/logoer.json` | 240 logoer. Hvert logo har sin kilde i feltet `kilde` | logoerne tilhører firmaerne og bruges kun til at vise mærket, når sangen nævner det | Simple Icons, Iconify, World Vector Logo, mærkernes egne sider. Fundet med `stile/logo.py` |
| `template/ting/maerker/foto/*.webp` (bil, ur, telefoner, mønter, sedler, maske) | klippet ud af de 16 billeder, brugeren sendte 2026-12-23. Bilerne har fået opdigtede danske plader | brugerens billeder | sendt af brugeren |
| `assets/penge/` | danske sedler og mønter, brugeren sendte 2026-12-21 | brugerens billeder. Aldrig som flad kopi | sendt af brugeren |
| `template/ting/billeder/haand-*.png` | hånden, der tørrer ruden: en 3D-krop, ikke et foto af nogen | CC0 | MakeHuman, lavet med `template/ting/billeder/haand.py` |
| `template/ting/billeder/gade-nat.jpg` | gade om natten (Hansaplatz i Hamborg, ikke en dansk gade, så skriv ikke et dansk navn hen over den) | CC0 | Poly Haven |
| `template/ting/oppefra/*.webp` | 46 ting fotograferet oppefra: skeer, glas, flasker, nøgle, sko, myg, kalender m.m. Bygget i Blender. Kompas, lommeur, lighter, lysestage, redningskrans, spand, clipboard og lampe er modeller fra Poly Haven, og hænderne er fra MakeHuman | CC0 (modellerne). Logoerne på flasker, dåser, sko og nøgle tilhører firmaerne | Poly Haven, MakeHuman, og `mand-over-bord/st/` |
| `template/ting/ttf/` | skrifter | OFL | Fontsource |
| `template/ting/pinata/ikoner.json` | 18 figurer fra Fluent Emoji (lama, papegøje, chili, hus, kuffert, sanser m.m.), lammet fra Noto Emoji og æslet "Piñata" af Delapouite fra game-icons.net. De bliver tegnet om til crepepapir | MIT (Fluent, Microsoft), Apache 2.0 (Noto, Google), CC BY 3.0 (game-icons.net) | Iconify |
| `template/look/eksempel/otte.jpg` og `stile/preview/otte-flade.jpg` (stills fra prøveklippet) | pressefotos af Gilli, Kesi, Sivas og Shakira og coveret til Shakiras "Grandes Exitos" | tilhører fotograferne og pladeselskaberne: kun små billeder til at vise stilarten. Fotofilerne ligger ikke i repoet | Deezer, se `template/look/eksempel/materiale.py` |
| samme | tre stykker film: "Design for Dreaming" (1956, Prelinger) og "House on Haunted Hill" (1959) | står som frie (public domain) på Internet Archive | archive.org, se `materiale.py` |
| samme | logoerne WhatsApp og Tango | tilhører firmaerne | `logoer.json` |
| `stile/seks-stile-7-12.jpg` og `stile/preview/fotoautomaten.jpg` (stills fra prøveklippet) | pressefoto af Branco og udsnit af coverne til Ingen introduktion, No Warning, Do You Love Me? og Frihed | tilhører fotograferne og pladeselskaberne: kun små billeder i en fotostrimmel. Fotofilerne ligger ikke i repoet | Deezer og iTunes, hentet med `stile/rapper.py` |
| samme, nummer 10 | logoerne Dior, Gucci, Dolce & Gabbana og Prada | tilhører firmaerne | `logoer.json` |
| samme | materialerne Metal009, Fabric061, Paper001 (ambientCG) og white_plaster_02 (Poly Haven) | CC0 | `template/lys/eksempel2/materiale.py` |

| previews `projektoren.jpg`, `revet-fotokopi.jpg`, `lysbordet.jpg` og de tre videoer i §AZ | billeder fra kunstnernes egne musikvideoer (LaminVEVO, NODEVEVO, BrancoVEVO på YouTube) og pressefotos og covers (Deezer, iTunes) | tilhører fotograferne, filmholdene og pladeselskaberne: kun små stills i repoet. Hentes med `stile/hent_yt.py` og `stile/rapper.py` |
| `template/lys/lysbord/` | 15 fotos til dias: StockSnap (Defender, patroner, celle, hånd i hånd, øjne, skak, bildør, leopard, babyhånd, fotoalbum, gadehjørne), Burst (timeglas), iNaturalist 386217484 (forglemmigej) | CC0, og Burst er fri til brug | `eksempel/hent_dias.py` |
| `template/lys/projektor/` | skriften Saira | OFL | Google Fonts. Kloden er NASA Blue Marble (fri) |

**De 16** (`template/lys/de16/`, `stile/de-16.jpg` og de 16 previews):

| Klip | Hvad og hvem | Licens | Kilde |
|---|---|---|---|
| 3, 4, 5, 7, 11, 16 | billeder fra kunstnernes egne musikvideoer: Gilli (GilliVEVO), Nik & Jay (Warner Music Denmark), TopGunn (TopGunnVEVO), Benny Jamz (Benny Jamz), Merro8 (Shot By Seb), Jamaika (Ace Entertainment) | tilhører filmholdene og pladeselskaberne: kun små billeder her til at vise stilen, og billederne selv ligger ikke i repoet | `template/lys/de16/hent_billeder.sh` |
| 8, 10, 14 | Lamin, Branco og Node som i §AZ | samme | rækkerne ovenfor |
| 7 | mur UVSNXMW1SY, gade LLR7GN4RIT, hjerne 5NLKT00MVB (StockSnap), paraply "red-umbrella-walk-in-the-rain" (Burst) | CC0, og Burst er fri til brug | `klargoer.py` |
| 15 | modeller LFKUHOHQJN og 2010434197 (StockSnap), "professional-man-portrait", "hand-with-idea-lightbulb" og "puffy-cloud" (Burst). De er tegnet om til sten og ild og forestiller ikke Lamin | CC0, og Burst er fri til brug | `klargoer.py` |
| 16 | hunden JM6KOTW1NW (StockSnap) | CC0 | `klargoer.py` |
| 5, 16 | skriften Comic Neue | OFL | Fontsource |

## Indlæser (Volkan – Bimmer Eller Benza, 2026-12-25)

| Ting | Kilde | Licens |
|---|---|---|
| BMW'en og Mercedesen | brugerens egne billeder (`template/ting/maerker/foto/`) | brugerens |
| p-kælderen, huset og de parkerede biler | Poly Haven: `parking_garage` og `stuttgart_suburbs` | CC0 |
| fingeraftryk og støv på glasset | ambientCG: `Fingerprints001` | CC0 |
| kortet over Vestre Fængsel | OpenStreetMaps bidragydere | ODbL, skriv "© OpenStreetMap" |
| BMW-mærket og Mercedes-stjernen | `template/ting/maerker/` | varemærker, tilhører BMW og Mercedes-Benz |

## 23 Kilo (D-Block Europe, Central Cee – Overseas, 2026-12-25)

| Ting | Kilde | Licens |
|---|---|---|
| musefælde, badeand, stof til foret, gummi til båndet | Poly Haven: `mousetrap`, `rubber_duck_toy`, `cotton_jersey`, `rubberized_track` | CC0 |
| villaen med pool og de sorte stiletter | StockSnap `8512A55AD8` og `OYB0IZTBTV` | CC0 |
| parasollerne på stranden | Burst (Shopify): `grassy-beach-umbrellas` | Burst-licensen, fri brug |
| Rolex-uret | brugerens eget billede (`template/ting/maerker/foto/`) | brugerens |
| tre polaroids | billeder fra den officielle musikvideo (YouTube `I4Ra4z2Arqg`) | tilhører kunstnerne og pladeselskabet; ligger ikke i repoet |
| Richard Mille, Off-White, Jeep, Maersk, Lamborghini, Ferrari, Porsche, BMW, Bentley | `template/ting/maerker/` (Richard Mille og Off-White fra worldvectorlogo) | varemærker, tilhører mærkerne |

## Pauseskærmen (Willev – Undervuderet, 2026-12-25)

| Ting | Kilde | Licens |
|---|---|---|
| 26 filmklip (spotlys, festival, kaktus, cowboy, spejl, palme, studie, øje, champagne, fodbold …) | Mixkit; adresserne står i `template/lys/dvd/eksempel/kilder.json` | Mixkit Free License. Klippene ligger ikke i repoet |
| fjernbetjeningen fra 1961 | Internet Archive, Prelinger: `Televisi1961` | public domain |
| motorvejen, storbyen og bylysene | Internet Archive: `pixabay-21770`, `pixabay-21116`, `pixabay-22276` | CC0 |
| geden, gaden, hættetrøjen, klatreren, lynene, dvd-bordene | StockSnap | CC0 |
| forstærker, hammer, pokal, sko, basketbane, dj, klub, OPEN, blokke | Burst (Shopify) | Burst-licensen, fri brug |
| DVD-logoet og Prada | `template/ting/maerker/` | varemærker, tilhører DVD FLLC og Prada |
| `template/lys/rundt/foto/abe.webp`, `gris.webp` | chimpanse (© Wairambar Rainforest) og gris (© Tim Johnson), klippet fri | CC BY | iNaturalist, observationerne 127958395 og 261545658 |
| `template/lys/rundt/foto/maane.webp` | månens overflade | CC BY 4.0 | Solar System Scope |
| `template/lys/rundt/sprite/*.webp` | 37 runde ting bygget i Blender (`studie.py`). Dolk, badeand, vækkeur og lommeur er modeller fra Poly Haven | CC0. Mærkerne tilhører deres ejere | egne billeder |

**Rapperens billeder** (pressefoto, cover, musikvideo) tilhører fotografen og pladeselskabet. `stile/rapper.py` skriver kilderne i `kilder.txt`. Læg dem ikke i repoet, men i videoens arbejdsmappe, og skriv i leveringen, hvor de kommer fra.

## Pilotbriller (Benny Jamz – Pilot, 2026-12-25)

| Ting | Kilde | Licens |
|---|---|---|
| 17 filmklip (landingsbane, cockpit, røg, lastbil, tog, hvirvel, papegøjer, dans, discokugle, jul …) | Mixkit; adresserne står i `template/lys/briller/eksempel/kilder.json` | Mixkit Free License. Klippene ligger ikke i repoet |
| flyvindue, chokolade, svamp, slange, sutsko, bro, asfalt, tastatur, Nyhavn, roser | StockSnap (samme fil) | CC0 |
| gummistøvler, studielys, metal | Poly Haven, ambientCG | CC0 |
| Rolex, Off-White, BMW, Apple, Mercedes | `template/ting/maerker/` | varemærker, tilhører ejerne |
| billede fra musikvideoen, linkets cover og covers til Koldt Herinde, 1010, B.O. Bop/Wawa og Gelato | YouTube, Deezer, iTunes | tilhører fotograf, kunstner og pladeselskab. Ligger ikke i repoet |

## Uendeligt zoom (Tobias Rahim, Andreas Odbjerg – Stor Mand, 2026-12-25)

| Ting | Kilde | Licens |
|---|---|---|
| vækkeur, dollar, brødrister, hus, sko på vej, kanal, måne, øl, asfalt, silhuet, gade, papirbåd, roser | StockSnap; numrene står i `template/lys/zoom/eksempel/hent.py` | CC0 |
| hænderne | Burst (Shopify): `hands-hold-red-apple` | Burst-licensen, fri brug |
| kortet over Danmark | Natural Earth (10 m) | public domain |
| kortet over Aarhus | OpenStreetMaps bidragydere | ODbL, "© OpenStreetMap" står på kortet i filmen |
| de to kunstnere | billeder fra den officielle musikvideo (YouTube `HfmWPfqyYyY`), pressefotos fra Deezer (kun omridset) | tilhører fotograf, kunstnere og pladeselskab. Ligger ikke i repoet |
| Evergreen | evergreen-marine.com, nu i `template/ting/maerker/` (`evergreen`, `evergreen-line`) | varemærke, tilhører Evergreen Marine |

## Guldfiskeposen (Emil Stabil – Boom Boom Boom, 2026-12-25)

| Ting | Kilde | Licens |
|---|---|---|
| guldfisken | iNaturalist, foto 347270084 | CC0 |
| pariserhjul (`LKJINN2P3C`), karrusel (`A8CFE9WADG`), Mercedes (`HWB67VMHDJ`), finger (`UYEQFX5VDZ`), kat (`FYVUEHATWU`), haj (`UKZCDUVYZS`), kromkranie (`ZK8O6RDT8X`) og hånd med lighter (`UZ8XKPAEQ1`) | StockSnap | CC0. Personerne i bilen er mørklagt, så de ikke kan ses |
| logoer: Louis Vuitton, Netto, 3M, Mercedes, Rolex, Richard Mille, Nike, Apple, Nokia | `template/ting/maerker/` | varemærker, tilhører firmaerne |
| linkets cover | YouTube `Oi64V_ft2zc` | kun brugt til farverne. Tilhører fotograf, kunstner og pladeselskab |

## Ekstratoget (Kesi – Ekstra, 2026-12-26)

| Ting | Kilde | Licens |
|---|---|---|
| filmklip i vinduerne (numre og titler i `template/lys/tog/eksempel/kilder.json`) | Mixkit | gratis licens. Hvert klips egen side er tjekket ("copyrightNotice": "Free"). Klip med "Mixkit Restricted License" er ikke brugt |
| hænder, der måler, klipper og syr | "Pattern for Smartness", 1948, Prelinger/Internet Archive (`Patternf1948`) | public domain |
| himmel (`9NRF8XPDPJ`), by om natten (`7AVEXUYJHQ`), månen (`JQG2VEJN6M`), Nyhavn (`CWQTH6Q5O9`) | StockSnap | CC0 |
| stål, containerblik, rullejalousi, rust, velour, grus | Poly Haven og ambientCG | CC0 |
| danske sedler | brugerens egne billeder (`assets/penge/`) | altid i bevægelse, aldrig en flad kopi |
| logoer: Mærsk, DSB, Rejsekort, Louis Vuitton, Gucci, Prada, Fendi | `template/ting/maerker/` | varemærker, tilhører firmaerne |

## Vejrudsigten (ZK – Solskin, 2026-12-26)

| Ting | Kilde | Licens |
|---|---|---|
| København: huse, veje, vand, parker og bane (også maskerne i `template/lys/vejr/kbh/`) | **© OpenStreetMap contributors** | ODbL 1.0: skriv kilden, og del bearbejdede kortdata på samme vilkår |
| skyerne (`kloofendal_48d_partly_cloudy_puresky`) | Poly Haven | CC0 |
| saksen (`FOTXQJQPG0`) | StockSnap | CC0 |
| ZK | tre billeder fra musikvideoen, som brugeren sendte linket til (YouTube `xmIOu2iVDcc`) | tilhører kunstner, fotograf og pladeselskab. Ligger ikke i repoet |
| danske sedler og mønter | brugerens egne billeder (`assets/penge/`) | altid i bevægelse, aldrig en flad kopi |

## Klippet ud (Artigeardit, KESI – Er Her, 2026-12-26)

| Ting | Kilde | Licens |
|---|---|---|
| 35 fotos: kat, sal, buket, ansigt, brudepar, øje, trappe, vej, flaske, kasket, mannequiner, dør, folk, sidespejl, stol, ramme, saks m.fl. (numrene i `template/lys/klippet/eksempel/hent.py`) | StockSnap | CC0 |
| rød kjole, fem venner med solformørkelsesbriller, hårknold | Burst (Shopify) | gratis licens |
| musen (`photos/221438373`) | iNaturalist | CC0 |
| FUJIFILM-trykket på bagsiden, Adidas på kasketten | rigtige mærker | varemærker, tilhører firmaerne |
| Artigeardit og KESI | pressefotos, covers og billeder fra deres egne musikvideoer | tilhører kunstner, fotograf og pladeselskab. Ligger ikke i repoet |

## Gul streg (Benny Jamz, Kesi – Tjep, 2026-12-29)

| Ting | Kilde | Licens |
|---|---|---|
| 23 fotos: hånd, mobil, notesbog, kasseapparat, venner, kalender, smykker, skiløber, kvinde, klør dame, kilometertæller, mønter, bænk, lystfisker, bon, linedanser, hund, bus, svanebåd, jet, yacht, skak, løber (numrene i `template/lys/fedtstift/eksempel/hent.py`) | Pexels | Pexels-licensen, gratis. Fotoene ligger ikke i repoet |
| Benny Jamz, KESI og vennerne på filmstrimlen, og Mercedesen | billeder fra de officielle musikvideoer (Tjep, Woodstock, Ibiza, Hajde) | kunstnerne og pladeselskabet. Ligger ikke i repoet |
| logoer: Danske Bank, Netto, Shell, Lidl, Rolex, Mercedes | `template/ting/` | varemærker, tilhører firmaerne |
| strøgene i `template/lys/fedtstift/streger/` | tegnet af vores egen kode efter fotoene ovenfor | vores egne |

## Plænen (TopGunn – Kongens Have, 2026-12-28)

| Ting | Kilde | Licens |
|---|---|---|
| TopGunn: portrættet, billedet med armene over kors og printet | coverne til hans singler og hans pressefoto, fundet med `stile/rapper.py` | fotografen og pladeselskabet. Ligger ikke i repoet |
| kvinden på printet og krammet i hjertet | billeder fra den officielle musikvideo (linket) | samme. Ligger ikke i repoet |
| løvinden (`GBV4APX0N7`) og rosen (`W5WITNCF4Z`) | StockSnap | CC0 |
| tusindfryd (`b219183950`) | iNaturalist | CC0 |
| fodbolden (`football`) | Poly Haven | CC0 |
| Danmarks omrids | Natural Earth 1:10m | offentlig ejendom |
| logoer: Tuborg, Jack Daniel's, DSB, iPhone | `template/ting/` | varemærker, tilhører firmaerne |
| plænen | lavet selv i Blender, strå for strå | vores egen |


## Batteriet (Shooter Gang – Stjerneskud, 2026-12-27)

| Ting | Kilde | Licens |
|---|---|---|
| ni fotos: bil, boligblok, hæk, kølerstjerne, kalender, havn, by om natten, svejser, irsk kaffe (numrene i `template/lys/fyr/eksempel/hent.py`) | StockSnap | CC0 |
| rumdragten på månen (`as16-113-18339`) og skibet (`jsc2022e044211`) | NASA | offentlig ejendom |
| asfalt (`asphalt_02`) og pap (`Cardboard004`) | Poly Haven, ambientCG | CC0 |
| flasken | producentens produktbillede fra baileys.com | varemærke, tilhører firmaet. Ligger ikke i repoet |
| logoer: Mercedes, Baileys, DHL, Netto, iPhone | `template/ting/maerker/` og produktbillede | varemærker, tilhører firmaerne |
| danske sedler | brugerens egne billeder (`assets/penge/`) | altid i bevægelse, aldrig en flad kopi |


## Ledningen (Finn Askew – Music All Over Her Body, 2026-12-29)

| Ting | Kilde | Licens |
|---|---|---|
| denim (`denmin_fabric_02`) | Poly Haven | CC0 |
| danseren med hovedtelefoner (klip 4849) | Mixkit | Mixkit License. Klippet ligger ikke i repoet, kun numret i `template/lys/ledning/eksempel/hent.sh` |
| friskæring af danseren | Robust Video Matting | GPL-3.0, kun brugt som værktøj |
| pressefoto af Finn Askew og singlens cover | pladeselskabet | tilhører kunstneren. Ligger ikke i repoet |
| iPod, propper, pære, ringe, knap og nitte | lavet selv i Blender | vores egne. iPod er et varemærke, der tilhører Apple |
| logoer: Levi's, Nike, Zippo, Mercedes, BMW, Porsche | `template/ting/` | varemærker, tilhører firmaerne |


## Hotelfacaden (Kundo – Shen Mao, 2026-12-29)

| Ting | Kilde | Licens |
|---|---|---|
| værelser, gæster, tiger, måne, stjerner, skyline, telefon og vinduespudser (numrene i `template/lys/hotel/eksempel/hent.sh`) | StockSnap og Burst | CC0 og Bursts egen fri licens |
| beton (`concrete_wall_008`, `concrete_panels`) og asfalt (`asphalt_02`) | Poly Haven | CC0 |
| landene på jordkloden | pakken `global-land-mask` | MIT |
| billederne af Kundo | hans egen musikvideo "7100" | tilhører fotografen og pladeselskabet. Ligger ikke i repoet |
| hotel, skilte, tv, stol, gondol og sten | lavet selv i Blender | vores egne |
| logoer og produkter: Mercedes, BMW, Nike, Nokia, Coca-Cola, Jack Daniel's m.fl. | `template/ting/` | varemærker, tilhører firmaerne |
| danske sedler | brugerens egne billeder (`assets/penge/`) | altid i bevægelse, aldrig en flad kopi |

## Uden for billedet (Maluda – Napoli, 2026-12-30)

| Ting | Kilde | Licens |
|---|---|---|
| steder, rum, mad, tøj, ringen, løberen, hånden med telefonen m.m. (numrene i `template/lys/udenfor/napoli/hent.sh`; hånden er Pexels 8217475) | Pexels | Pexels' egen fri licens |
| flyvingen og sengen | StockSnap | CC0 |
| terrazzo, fliser og trægulv (`Terrazzo003`, `Tiles074`, `WoodFloor051`) og puds (`white_plaster_02`) | ambientCG og Poly Haven | CC0 |
| coveret til *Napoli* | sangens eget cover, som et lille billede | tilhører Maluda og pladeselskabet. Ligger ikke i repoet |
| IKEA, Coca-Cola og sko | `template/ting/` og fotos | varemærker, tilhører firmaerne |
| danske sedler | brugerens egne billeder (`assets/penge/`) | altid i bevægelse, aldrig en flad kopi |
| pizzeriaet *Napoli*, menukortet, beskeder, afstemning og samlevejledning | tegnet i kode | vores egne |

## Uroen (Noah Carter – Vis dit hjerte, 2026-12-30)

| Ting | Kilde | Licens |
|---|---|---|
| skiven (Noah Carter forfra) | stillbillede fra DR P3, *Get ready med Noah Carter på NorthSide 2024!* (YouTube 1JRDqos1LXU) | tilhører DR. Kun i videoen, ikke i repoet |
| de to ældre billeder på *tilbage* | musikvideoerne *winwin* (LidQR7otedo) og *B.O* (zlZFYMmnW8E) | tilhører kunstneren og pladeselskabet |
| medaljonen | musikvideoen *Storebror* (2gKzA7CvUWQ) | tilhører kunstneren og pladeselskabet |
| månen og jorden | Solar System Scope, 2k-kort | CC BY 4.0 |
| læderet under uret | Poly Haven, `fabric_leather_02` | CC0 |
| uret, værket, skiltene, sedlen, glasset | lavet i kode (`template/lys/uro/`) | vores egne |

## Coveret som verden, prøvebillede (2026-12-30)

| Ting | Kilde | Licens |
|---|---|---|
| havet, båden og jetskien i `template/lys/cover/proeve.jpg` | coveret til Molo, *M.O.L.O.* (Deezer) | tilhører kunstneren og pladeselskabet. Kun som lille prøve af værktøjet, coveret selv ligger ikke i repoet |

## Løgnedetektoren (D1MA – I Know, 2026-12-30)

| Ting | Kilde | Licens |
|---|---|---|
| D1MA ved mikrofonen og bilag C | musikvideoen *Kenti Hayati (Live på Roskilde Festival 2023)*, YouTube MWOkoeWNxgk | tilhører kunstneren, filmholdet og pladeselskabet. Kun i videoen, og som lille preview |
| bilag A (finger på læben) | musikvideoen *I Know*, YouTube 7A3gSrxT2Q4 | samme |
| *heavy guarded* og manden, der sætter sig ind | stillbilleder fra hans kanal, YouTube BKcS1qJFvnQ og vi5qkRaNqvY | samme |
| øjet, latteren, basketballen | StockSnap ATX4KHFRHK, PC5SPXIGCQ, XREEJO0CPH | CC0 |
| læbestiftkysset, den røde McLaren, Rolls-Royce Wraith, roserne | Pexels 37943354, 9582704, 16052837, 5331263 | Pexels-licens (fri til brug) |
| papir og træ | ambientCG Paper001 og Paper004, Poly Haven `wood_table_001` og `dark_wooden_planks` | CC0 |
| skriften Special Elite (`template/lys/loegn/font/`) | Astigmatic, Google Fonts | Apache 2.0 |
| Holiday Inn, Norwegian, McLaren, Rolls-Royce, Tom Ford, Skattestyrelsen | logoerne tilhører firmaerne og bruges kun, fordi sangen nævner dem | `logoer.json` |
| maskinen, bilagene, blækket, stemplerne | lavet i kode og Blender (`template/lys/loegn/`) | vores egne |

## Oplysningsfilmen (Shooter Gang – Hverdagsting, 2026-12-30)

| Ting | Kilde | Licens |
|---|---|---|
| alle filmklip | Internet Archive, Prelinger-samlingen: `Sleepfor1950`, `BodyCare1948`, `WeDriver1936`, `ToMarket1942`, `Tobaccoa1954`, `WhatIsMo1947`, `LawandSo1949`, `WhyVanda1955`, `BoyinCou1940`, `0617_Vista_Stock_Shots_San_Francisco…`, `HearandN1958`, `0851_Time_Out_for_Trouble…`, `YourThri1948`, `CommandP1942`, `6137_Action_of_the_Human_Heart…`, `Operatio1955`, `StoryofT1956`, `Televisi1961`, `Barbers1959`, `Conquerb1943`, `Gossip1953`, `Jealousy1954`, `frank_and_his_dog`, `WhatAbou1955`, `BullyThe1952` | public domain ifølge arkivet |
| humlebien (`template/lys/oplysning/eksempel/bi.png`) | iNaturalist, foto 716505768, (c) William Harland, klippet fri | CC BY 4.0 |
| seddeltælleren i fjernsynet | coveret til *Hverdagsting* | tilhører kunstneren og pladeselskabet. Kun i videoen og i det lille preview |
| opskaleringen | Real-ESRGAN `realesr-general-x4v3` | BSD-3 |
| Jack Daniel's | logoet tilhører firmaet og bruges kun, fordi sangen nævner det | `logoer.json` |
| mærkaten, garantibeviset, nedtællingen, sedlerne | lavet i kode | vores egne |

## Uden chauffør (Shooter Gang – Hverdagsting, anden udgave, 2026-12-31)

| Ting | Kilde | Licens |
|---|---|---|
| kabinen | brugerens foto af en Mercedes-AMG (pressefoto fra Mercedes-Benz), gjort til nat med FLUX.2 klein | fotoet tilhører Mercedes-Benz. Ligger ikke i repoet |
| de andre billeder | FLUX.2 klein 4B, lavet på maskinen | Apache 2.0 |
| AI-klippene | LTX-Video 2B 0.9.8 distilled, lavet på maskinen | LTX-Videos licens. AI skal siges højt: slå "AI-genereret indhold" til |
| rapperen, banden, koncerten | Apples smagsprøver af *Safeman* og *Stjerneskud* | tilhører kunstnerne og pladeselskabet. Kun i videoen, ikke i repoet |
| gaden bag den nye chauffør | Pexels, video 3554563 | Pexels-licens (fri til brug) |
| humlebien | iNaturalist, foto 716505768, (c) William Harland, klippet fri | CC BY 4.0 |
| Mercedes-Benz, AMG, Jack Daniel's | logoerne tilhører firmaerne | `logoer.json` |
| duftetræet, brevet, skærmene, sedlerne | lavet i kode og AI, eget tryk | vores egne |

## Elevatoren (MellemFingaMuzik – AMG, 2026-12-31)

| Ting | Kilde | Licens |
|---|---|---|
| elevatorerne, panelerne, kælderen, jorden, penthousen, betjentene, maden, skakten, skærmen, rammen, poserne, måtten og tasken | FLUX.2 klein 4B, lavet på maskinen (`template/lys/elevator/eksempel/plader.json`) | Apache 2.0. AI skal siges højt: slå "AI-genereret indhold" til |
| opskaleringen | Real-ESRGAN `realesr-general-x4v3` | BSD-3 |
| AMG'en, Maseratien, aben, poolen, uret, kæden, tasken, de to rappere | Apples smagsprøve af musikvideoen til *AMG* | tilhører kunstnerne og pladeselskabet. Kun i videoen, ikke i repoet |
| banegården, krydset, Eiffeltårnet, speedbåden | Mixkit, video 4180, 4401, 4145, 17271 | Mixkits licens (fri til brug) |
| Santorini, havet der suser forbi | Pexels, foto 1010657 og 2909241 | Pexels-licens (fri til brug) |
| AMG, Maserati, Louis Vuitton, Dior, Gucci, Prada | logoerne tilhører firmaerne | `logoer.json` |
| displayet, prislapperne, skiltene, sedlerne | lavet i kode | vores egne |

**Tændstikkerne (Benny Jamz – Vi varme, 2026-12-31)**

| Hvad | Kilde | Licens |
|---|---|---|
| Benny Jamz (øjnene, etiketten og portrættet af svovlhoveder) | coveret til "Vi varme", hentet fra brugerens link | tilhører fotografen og pladeselskabet. Ligger ikke i repoet |
| asketræ, eg, linned, ternet stof, beton | Poly Haven (ash_veneer, black_oak_veneer, rough_linen, gingham_check, concrete_wall_008) | CC0 |
| blade | ambientCG (LeafSet014) | CC0 |
| kontinenterne på kloden | Natural Earth, 1:110m land | frit (public domain) |
| faresymbolet for brandfarligt | GHS02, FN's officielle symbol | frit |

**Spar es (Jamaika – Bandolero, 2026-12-31)**

| Hvad | Kilde | Licens |
|---|---|---|
| papiret, hovedet, sparen | coveret *Dedikeret*, hentet fra brugerens link | tilhører fotografen og pladeselskabet. Ligger ikke i repoet |
| Jamaika | hans pressefoto fra musiktjenesterne | tilhører fotografen og pladeselskabet. Ligger ikke i repoet |
| skorpionen | coveret til *Trip Nok* | tilhører fotografen og pladeselskabet. Ligger ikke i repoet |
| Don Omar | hans kunstnerbillede på Deezer | tilhører fotografen og pladeselskabet. Ligger ikke i repoet |
| manden med esset, kvinden med blomsten, flammerne | StockSnap TPHNM3KWZJ, BU5E9XJKGC, GAYVKR05EB | CC0 |
| boligblokkene, skyen | Burst (Shopify): two-apartment-buildings, puffy-cloud | Bursts licens (fri til brug) |
| Christiansborg | Giorgio Galeotti, Wikimedia Commons, "Christiansborg Slot - Copenhagen, Denmark - August 14, 2021" | CC BY 4.0 |
| kronen, flasken, sablen, kælderen, trøjen, sjakalen, mærkatet | FLUX.2 klein 4B, lavet på maskinen (`template/lys/spar_es/bandolero/ai_plan.json`) | Apache 2.0 |
| opskaleringen | Real-ESRGAN `realesr-general-x4v3` | BSD-3 |
| Balenciagas navnetræk | Kerings egen side, tegnet af som `balenciaga-ord` | tilhører firmaet |
| Gucci, Louis Vuitton, Dior, Prada, Versace, Chanel, Fendi, Burberry, Givenchy, Moncler, Armani | logoerne tilhører firmaerne | `logoer.json` |
| tusindlapperne og tyveren | brugerens egne fotos (`assets/penge`) | – |
| fodbolden, pladerne, bundterne, kortene | lavet i kode | vores egne |

**Vejmanden (Ukendt Kunstner – Hele dagen, 2026-12-31)**

| Hvad | Kilde | Licens |
|---|---|---|
| 16 baggrunde: tankstation, hede, landevej, tog, byen om natten, mark, vejkryds, aftenhimmel, billygter, nat med lys, solopgang, allé, park, højhus, motorvej, vej om natten | Pexels 12118343, 6479700, 3010841, 854761, 7168423, 5727675, 6269483, 4814489, 13643105, 18361464, 18310308, 15238831, 4428701, 5801020, 8996085, 17675043 | Pexels' licens (fri til brug). Ligger ikke i repoet |
| Ukendt Kunstner i trafikspejlet | duoens pressefoto fra musiktjenesterne | tilhører fotografen og pladeselskabet. Ligger ikke i repoet |
| Ipren 200 mg og Cillit Bang | produktfotos fra butikker på nettet | tilhører firmaerne. Ligger ikke i repoet |
| 20-kronen | brugerens egne fotos (`template/ting/maerker/foto`) | – |
| Moët & Chandon, Netto, DSB | logoerne tilhører firmaerne | `logoer.json` |
| skiltenes ridser og smuds, aluminium på bagsiden | ambientCG (Metal036, Scratches004, SurfaceImperfections012) | CC0 |
| Danmarkskortet | Natural Earth, 1:10m | frit (public domain) |
| skriften på skiltene | Overpass (Red Hat), `ting/ttf/overpass-800.ttf` | SIL OFL 1.1 |
| skiltene, manden, toget, lagkagen, champagnen | lavet i kode efter de danske færdselstavler | vores egne |

**Møntkikkerten (ZK – Udsigt, 2026-12-31)**

| Hvad | Kilde | Licens |
|---|---|---|
| møntkikkerten | Pexels 14749287 | Pexels' licens (fri til brug). Ligger ikke i repoet |
| fotografier: Rotterdam, mølle, Christiansborg, blok med tændte vinduer, betonblok, blok i sne, havnen i Marbella, sejlskib, yacht i solnedgang, megayacht, to venner bagfra, to måger, surikater, to katte, fly | Pexels 5402027, 6470641, 14677240, 17572911, 7245551, 30079891, 2405648, 18168023, 34053333, 27628884, 38375466, 28186125, 19050681, 14423668, 33384361, 18384349, 19046666, 9623271 | Pexels' licens. Ligger ikke i repoet |
| optagelser: København, bjerg, tåge, vinduer om natten, solopgang, kælder, ur, champagne | Pexels 7750611, 2109907, 2818558, 9431644, 12976938, 19217898, 7033607, 8967914 | Pexels' licens. Ligger ikke i repoet |
| ZK | hans egne musikvideoer *Solskin* og *Po Po* (forhåndsvisninger fra musiktjenesterne) | tilhører ZK og pladeselskabet. Ligger ikke i repoet |
| Rolex Datejust, dankortet, 20-kronen og sedlerne | `template/ting/` | mærkerne tilhører firmaerne |
| Danske Bank | logoet tilhører banken | `logoer.json` |
| linsen, støvet, navneskiltet, solstrålerne | lavet i kode | vores egne |

**Det orange ark (Benny Jamz, Gilli – Orange Freestyle, 2026-12-31)**

| Hvad | Kilde | Licens |
|---|---|---|
| papirets struktur | ambientCG (Paper001, Paper002, Paper003) | CC0. Ligger ikke i repoet |
| Danmarkskortet (`template/lys/papir/dk.json`) | Natural Earth, 1:10m, gennem world-atlas | frit (public domain) |
| Louis Vuitton, Nike, Skat, DSB | logoerne tilhører firmaerne | `logoer.json` |
| 1000-, 500- og 200-kronesedlerne | `template/ting/seddel.py` | – |
| husene, figurerne, toget, færgen, maskinen, scenen og bogstaverne | lavet i kode | vores egne |

**Flipbogen (D1ma – Losses, 2026-12-31)**

| Hvad | Kilde | Licens |
|---|---|---|
| optagelser: øje, bøn, storm, gade, bokser, sol, kram, barnets skridt | Pexels 12041905, 1879456, 12699538, 9944602, 4831582, 4801939, 7218706 | Pexels' licens. Ligger ikke i repoet |
| fotos: persienne, vand i hænder, myg, venner, gynge, smil, åbne hænder, bøn | Pexels 8571687, 68262, 12972048, 4453153, 4300115, 12474261, 2258248, 34154599 | Pexels' licens. Ligger ikke i repoet |
| fotos: monark, vækkeur, revnet asfalt, spire, by ved vandet | StockSnap WTHI8VSLLF, 1HDO9I6J22, EAH4L9KSFE, EIQTJEJYF6, SC8D1GTUNJ | CC0. Ligger ikke i repoet |
| D1ma | musikvideoen *Bellevue* (Tobias Rahim feat. D1MA), 30 sekunders forhåndsvisning fra musiktjenesten | tilhører kunstnerne og pladeselskabet. Ligger ikke i repoet |
| papirets relief | ambientCG (Paper001) | CC0. Ligger ikke i repoet |
| الحمد لله | skriften Amiri | SIL Open Font License |
| 20-kronen | `template/ting/maerker/foto/` | – |
| timeglasset, lynlåsen, kompasset, månen, fuglene, persiennen og al blyant | lavet i kode | vores egne |

**Modlyset (Anton Westerlin, Lamin, Ozzy – Entré, 2026-12-31)**

| Hvad | Kilde | Licens |
|---|---|---|
| optagelser: publikum ved koncert (fire) og ild (to) | Mixkit 14084, 14106, 48507, 48509, 52284, 52304 | Mixkits frie licens. Ligger ikke i repoet |
| fotos: telefon i to hænder, publikum, hænder, crowdsurfer | Pexels 17964711, 1763075, 5191480, 5935412, 2417726 | Pexels' licens. Ligger ikke i repoet |
| coveret (farver, låseskærm og ét billede) | sangens cover fra linket | tilhører kunstnerne og pladeselskabet. Ligger ikke i repoet |
| Lamin, Ozzy og Anton Westerlin | billeder fra deres egne videoer på YouTube | tilhører kunstnerne og pladeselskaberne. Ligger ikke i repoet |
| ur, bil, sedler og logoer | `template/ting/` | mærkerne tilhører deres ejere |
| møllet, røgen, tårnene, flasken, kruset og uret med tal | lavet i kode | vores egne |

**Nordvæggen (Kundo, Lamin – North Face, 2027-01-01)**

| Hvad | Kilde | Licens |
|---|---|---|
| Kundo ved bordet, på bænken og skoen | 30 s af sangens officielle musikvideo (`stile/musikvideo.py`) | tilhører kunstnerne og pladeselskabet. Ligger ikke i repoet |
| de to i jakker, klatrerne, kvinden, slæden, teltet, isen, stemplet, hytten og butikken | AI-billeder lavet lokalt med `stile/ai_billede.py` (`template/lys/nordvaeg/figurer/plan.json`) | vores egne, opdigtede. Ingen af dem er rigtige mennesker |
| The North Face, Rolex, Prada, Danske Bank | `template/ting/` | mærkerne tilhører deres ejere |
| Krak | det officielle app-ikon fra App Store | mærket tilhører ejeren |
| sedler, bundter, girokort | `template/ting/` | vores egne tegninger efter brugerens billeder |
| jakken, sneen, skiltene og kontrakten | lavet i kode | vores egne |

**Synsbedraget (Kundo – Bedrag, 2027-01-01)**

| Hvad | Kilde | Licens |
|---|---|---|
| Kundos profil (vasen, kopierne, de tre skygger, hjertet) | coveret til hans egen *Bar en drøm*, Deezer | tilhører kunstneren, fotografen og pladeselskabet. Ligger ikke i repoet. Ansigtet er ikke ændret |
| *All Is Vanity* (C. Allan Gilbert, 1892) | archive.org | frit (public domain) |
| Jorden | NASA Goddard, Blue Marble | frit (NASA) |
| hånden, øjet | StockSnap GODSMPODH8 og ATX4KHFRHK | CC0 |
| gipsansigtet | Poly Haven `marble_bust_01`, vendt på vrangen | CC0 |
| træ til klodsen, bordet og togskinnerne | Poly Haven `oak_veneer_01`, `fine_grained_wood` | CC0 |
| broccoliskoven, tallerkenen, pizzaen, korridoren, mini-baren og manden i frakke | AI-billeder lavet lokalt med `stile/ai_billede.py` (`template/lys/synsbedrag/ai_plan.json`) | vores egne, opdigtede. Manden er ikke en rigtig person |
| pengesedler | `template/ting/seddel.py` | som i de andre videoer |
| vase, fliser, vaterpas, søjler, skinner, farveprøve, stikkontakter, ur, lygtepæl, cirkler, skilte | lavet i kode | vores egne |

**Dashcam'et (Branco, Stepz, Gilli, Benny Jamz – Liv$til, 2027-01-01)**

| Hvad | Kilde | Licens |
|---|---|---|
| vejene (11 klip) | Pexels: 35147217, 35677223, 40712350, 40631491, 30157068, 15317963, 15270404, 36637655, 10816903, 29256505, 18359332 | Pexels-licensen (frit at bruge, også uden navn). Ligger ikke i repoet |
| de fire på reklameskiltet | pressefotos fra Deezer | tilhører kunstnerne, fotograferne og pladeselskaberne. Ligger ikke i repoet. Ansigterne er ikke ændret |
| LIV$TIL-bogstaverne på reklameskiltet | sangens eget cover | tilhører pladeselskabet. Ligger ikke i repoet |
| de tre klovne | AI-billeder lavet lokalt med `stile/ai_billede.py` (`template/lys/dashcam/ai_plan.json`) | vores egne, opdigtede. Ingen af dem er rigtige mennesker |
| Mercedes-stjernen på hjelmen | lavet i Blender (`stjerne.py`) | mærket tilhører ejeren |
| pengesedler | `template/ting/seddel.py` | som i de andre videoer |
| skilte, bro, tog, lystavle, telefon, ballon, lastbil, spørgeskema | lavet i kode | vores egne |

**Bjælken** (`template/lys/bjaelke/`, TopGunn – Dejlig, 2027-01-02):

| Del | Hvad og hvem | Licens | Kilde |
|---|---|---|---|
| coveret til *Dejlig*, klippet om i papirlag, og TopGunn i raster fra samme cover | TopGunn og hans pladeselskab | tilhører pladeselskabet og fotografen. Ligger ikke i repoet, kun små stills | Deezer |
| to udklip af TopGunn (arme over kors og åbne arme) | covers til hans andre singler | samme | Deezer, hentet med `stile/rapper.py` |
| TopGunn, der synger i scenen med læbestiften | 5 billeder fra hans musikvideo *VARM* (2018) | samme | iTunes-uddraget, hentet med `stile/musikvideo.py` |
| `port/hun*.json`, `port/kryds.json`, `port/eks.json`, `port/bolle*.json` | opdigtede personer og seks boller, klippet om fra AI-billeder | vores egne | `ai_plan.json`, lavet med `stile/ai_billede.py` |
| Louis Vuitton-mærket og navnet på tasken | tilhører Louis Vuitton | kun til at vise mærket, når sangen nævner det | `logoer.json` |
| papirets struktur | Paper001-003 (ambientCG) | CC0 | samme som Det orange ark |

**Silkeklædet** (`template/lys/silke/`, Kidd – Buongiorno, 2027-01-02):

| Del | Hvad og hvem | Licens | Kilde |
|---|---|---|---|
| coveret til *Buongiorno*, og den udgave, hvor de to mænd er væk | Kidd og hans pladeselskab | tilhører pladeselskabet og tegneren. Ligger ikke i repoet, kun små stills | fra brugerens link |
| tre udklip og et billede af Kidd | stills fra *The Voice '21 Radio Awards* (The Voice), *Musiksommer på P3* (P3 x Musik), *Kysset med Jamel* (Jamel Sundoo) og *ZULU Awards 2021* (TV 2 ZULU) | tilhører Kidd og dem, der har lavet optagelserne. Ligger ikke i repoet, kun små stills | YouTube, hentet med `stile/hent_yt.py` |
| ting og steder (hoved, maske, kanin, ur, diamant, mokkakande og resten) | AI-billeder | vores egne | `ai_plan.json`, lavet med `stile/ai_billede.py` |
| Netto-skiltet | logoet tilhører Netto | kun til at vise mærket, når sangen siger *billig* | `logoer.json` |
| 20-kronen | `udklip.moent`, brugerens eget foto | altid i bevægelse | `assets/penge/` |
| håndjernene | samme foto som i Magneten | se Magneten | `template/lys/magnet/foto/` |
| stoffet, ringene, øjnene, skiven på uret og hattens bånd | regnet ud i kode | vores egne | `silke.py`, `verden.py` |

**Vippekortet** (`template/lys/vippekort/`, Jonathan – Fake det, 2027-01-02):

| Del | Hvad og hvem | Licens | Kilde |
|---|---|---|---|
| coveret til *Fake det* | Jonathan og hans pladeselskab | tilhører pladeselskabet og fotografen. Ligger ikke i repoet, kun små stills | fra brugerens link |
| tre billeder af Jonathan (smiler, alvorlig, blikket) | stills fra *Fra ide til demo: Hjemme hos Jonathan* (GAFFA) og visualizeren til *hun mærker aldrig smerten.* | tilhører Jonathan og dem, der har lavet optagelserne. Ligger ikke i repoet, kun små stills. Ansigtet er ikke ændret, kun rettet ind, farvet og beskåret | YouTube, hentet med `stile/hent_yt.py` |
| hende, vennerne, hunden, kompasset, munden, kagen, huset og resten | AI-billeder af opdigtede mennesker og ting | vores egne | `ai_plan.json`, lavet med `stile/ai_billede.py` |
| Rolex | `udklip.ur` | mærket tilhører Rolex. Kun til at vise tingen | `template/ting/` |
| 500-krone-sedlen | brugerens eget foto | altid buet og skrå | `template/ting/maerker/foto/` |
| velour bag uret og sedlen | velour_velvet (Poly Haven) | CC0 | polyhaven.com |
| riller, skilte, tårer, regn, bobler, urskive og nål | regnet ud i kode | vores egne | `kort.py`, `scener.py`, `billeder.py` |
