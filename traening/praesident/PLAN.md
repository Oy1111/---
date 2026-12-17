# Carmon – "Præsident" · plan (54,6 s loop, 9:16)

**Udsnit:** sang 11,81–66,44 s = vers 1 + omkvæd + uh-uh. Videotid = sangtid − 11,81177.
**LOOP:** præcis 132 beats (33 takter) ved 145 BPM = 1639 frames. Video-tid 0 ligger på en downbeat (takt 7).
Lyden er klippet på beat-gitteret med 12 ms mikro-fade. Vers 2's første ord ("Jeg går …") begynder ~0,6 s før klippet. Derfor glider de sidste
0,7 s over i sangens egen instrumental-stem (demucs, krydsfade 65,45–65,70 s), så der ikke står et halvt ord ved sømmen.
Takt 40 er sangens eget fald i energi før vers 2. Sømmen springer derfra til intro-beatet før vers 1, så det lyder som et break, der går ind i et nyt vers.
Titel og outro går ud på BT(128). Åbningsbilledet (havnen ved nat) glider ned med en rød baglygte-bjælke og tegnes med negativ tid, så sidste frame = første frame
(målt middelforskel ~3/255 = kun korn og blink).
**Lyd:** KUN sangen. Ingen SFX (brugerens regel). Limiter 0,82 → −10,1 LUFS, peak −1,5 dBFS.

**Beat:** 145,0 BPM, takt = 1,655 s. **Ordtider:** whisper missede hele vers 1 (14–38 s). Verset er derfor lagt på med brugerens tekst
direkte i forced alignment (MMS-FA på vokal-stemmen) i vinduer, der er klippet efter vokalens pauser (median +3 ms fra vokal-onsets).

**Stil:** glat 404-nat-gradient (N11/N14, gradient-nat-lyric-stil). Navy-gradient-himmel, måne med glød og lyskegle, København med
varme vinduer og et kobbergrønt spir og en kuppel, bokeh og regn. Rim-light-silhuetter. Teksten er marmor-Anton med accent-ord i kursiv
Playfair rød-pink (#ff5b6e) med glød, fader og skalerer ind på 1'ere. Kameraet laver langsom dolly-in, bob på beatet og rystelse,
RGB-split og blitz på nøgleordene. Let korn, vignet og vandmærke RAPFRADK.

**Indhold (sikkert):** ingen våben, ingen stoffer, ingen fotos. Sangens slang vises bogstaveligt:
"varer" = flyttekasser, "trapper" = trapper (dansk ordspil), "keys" = nøgler på et klaver, "bando" = et tilnagglet hus,
"safe" = et pengeskab, "skejs/stak" = stiliserede KR-sedler. Kunstneren vises ikke: figurerne er anonyme silhuetter.

| # | linje | scene |
|---|-------|-------|
| intro | (beat, 1,4 s) | Københavns havn ved nat: måne, skyline med spir og kuppel, spejlinger i vandet, en sort bil kører ind på kajen |
| 0 | En star som the ceiling, det' fuld panorama | bilens loft fuld af fiber-stjerner (stjerneskud), solskærmen glider af panorama-taget → nattehimmel og måne |
| 1 | Kig op, og du kigger i space | ud gennem taget: warp-stjerner, ringplanet, raket, stjerne-glimt på "space" |
| 2 | Jeg hører, de sparkede hans dør op i går | opgangsdøren (3. TV) sparkes op: støvlespor, splinter, varmt lys, blåt blink i vinduet, kalender-seddel "I GÅR" |
| 3 | Men det' lige meget, for varerene, we got it for days | VARER-kasser stables på beatet, kalenderen river dage af → ∞ på "days" |
| 4 | Stier gennem blokken, han kender dem ind og ud | kort oppefra over blokken, en lysende rød sti snor sig ind og ud mellem husene |
| 5 | Nærmest umuligt at fange ham på MATE | overvågningskamera + skærm (CAM 04, REC): kun en sløret streg → "INGEN MATCH" |
| 6 | Brormand, det' CPH City, min' youngins er litty | CPH CITY-neon blinker tændt på taget, crewet bagfra med stjernekastere på "litty" |
| 7–8 | De trapper, som om det var safe · Skejs | figurer løber op ad trappen til pengeskabet, glimt på "safe", døren springer op og sedler flyver på "Skejs" |
| 9 | Brormand har pillet ved keys, men ved ikk', hvordan man spiller piano | nøgleringen falder ned på klaveret, tilfældige tangenter, skæve toner med "?" |
| 10 | Selvstændig direktør; første firma, det var bando | tilnagglet hus: DIREKTØR-messingskilt, neon "Firma nr. 1", projektør på "bando" |
| 11 | Offroad gennem CPH, se young brother kører slalom, hah | bilen oppefra snor sig mellem keglerne, baglygte-spor, mudder, drift på "hah" |
| 12 | De så mig hop' ud af den Benz, som om jeg var præsident | baglygte-bjælke → rød løber, sort sedan med flag (intet logo), døren åbner, jakkesættet stiger ud, blitz, seglet lyser på "præsident" |
| 13 | Hev en lille stak op af min lomme, som jeg havde glemt | jakkesæt tæt på: hånden trækker en rulle sedler op af lommen, "!" på "glemt" |
| 14 | Baby inde på klubben, hun bevæger den intenst | klubben: discokugle, lyskegler, dansegulv, silhuet der danser, strobe på "intenst" |
| 15 | De trapper ikk' for skejsen, men fordi det' blevet en trend | telefon med #TREND: grafen ER en trappe, figurer klatrer, seddel streget over, pil op |
| 16–17 | Uh-uh-uhh-uh | kortegen (sorte biler med flag og blåt blink) over hængebroen, søgelys over byen |
| 18–19 | Uh-uh-uhh-uh (titel + outro) | talerstol med gyldent segl, flag, rød løber, publikum med mobil-lys → CARMON *Præsident* → LIKE/FØLG/SKRIV → baglygte-wipe tilbage til havnen (loop) |

**Filer:** `praesident.html` (render.mjs) · `praesident-scene.js` (scenen, factory `PraesidentScene`) · `praesident-tekst.js` (ordtider) ·
`praesident-lyd.m4a` (kun sangen) · `remotion/` (`npm install && npm run dev` åbner Remotion Studio, `npm run render` → out/praesident.mp4).
