# TopGunn ft. Benjamin Hav – "Nik & Jay" · POOLEN

**Længde:** 55,567 s = 22 takter ved 95 BPM = 1667 frames (samme uddrag, lyd og ordtider som `traening/nikjay/`).
Lyd: `nikjay-lyd.m4a` (−12,7 LUFS, peak −0,7 dBFS). **Ingen SFX.**

**Idé:** Vi kigger lige ned i en pool gennem én sommerdag og -nat. Nøgleordene er **oppustelige badebogstaver** (Fredoka 700,
vinyl-glans, søm, regnbuefarver), der plasker ned i vandet på ordtiden. Hver linje bliver til badedyr og ting, der flyder.
Lyset går dag → solnedgang (orange glitter-spejling) → nat (turkise poollys tænder med flimmer på "Jay", bål i fadet,
lanterner) → blå time → solopgang. Kaustik danser på mosaikbunden hele vejen.

| Tid | Linje | Billede |
|---|---|---|
| 0,00 | – | titlen NIK & JAY som badebogstaver flyder i poolen (= sidste frame) |
| 0,51 | Pigerne vil ha' vores auto | bogstaverne skubbes ud, flamingo-ringe, mint cabriolet plasker ned på "auto" |
| 3,23 | For mig og Benny … Nik & Jay | to baderinge med figurer i durag driver ind (Nik gul/pink, Jay mint) |
| 7,80 | Se solnedgangen | orange glitter-spejling af solen på vandet |
| 10,98 | vi' de nye Nik & Jay | kanonslag midt i poolen |
| 12,38 | … kun havde en dag tilbage | parasol-skygge glider hen over bunden |
| 14,14 / 15,04 | Vi' de nye … | nat, poollysene tænder med flimmer |
| 17,63 | Durag, bål ned' på stranden | en durag flyder forbi, bålet tænder i fadet |
| 19,21 | Vi' de nye ×2 | seks lanterner i en ring, pulserer på "vi'" og "Jay" |
| 23,00 | Vi har aldrig dårlige dage | smiley-badebold |
| 25,48 | Du' for lækker … dreje rundt, damn | flamingo-ring snurrer 360° på "dreje rundt" |
| 28,32 | F\*ck at ta' i byen, jeg vil kun træn' | banetove og en svømmer, der crawler op ad banen |
| 30,83 | Kæmpe smil … ligesom børnene | læber, så en ællingeparade |
| 33,29 | … kærlighed, jeg gør det bare | hjerte, plask på "gør" |
| 36,10 | Hun sagde, Benny, det' et trick | spillekort lander og vender på "trick" |
| 37,86 | Foddamen ligner Peter Belli på en prik | fødder dingler i vandet, prikket badebold på "Peter" |
| 40,66 | Vind i håret, rockstar-briller | vindkrusninger, kæmpe solbriller |
| 42,81 | … leve … gå | fodspor på terrassen |
| 45,39 | Mod Strandvejen, vind i hår | cabrioleten kører op ad banen med kølvand |
| 47,66 | … løber … går | hvirvel med blomsterblade |
| 50,12 | De si'r, mindre er mer' … enormt | lille and → KÆMPE and på "enormt" |
| 52,59 | Du ved, kærlighed gør blind … i morgen | hjerte med solbriller, solopgang |
| 53,40 | outro | tre luftmadrasser: ♥ LIKE · ⊕ FØLG · 💬 SKRIV + "og ønsk det næste nummer" på håndklædet |
| 54,95 | loop | madrasser glider ud, titelbogstaverne flyder tilbage på plads (frame 0) |

**Teknik:** `pool-ting.js` laver vinyl-look med `puff()` (rand, mørk side, highlight, spec som source-atop-pas). Kaustik =
24 periodiske Worley-frames (F2−F1). Bunden brydes med vandrette strimler (sinus). Tingene tegnes i et eget lag, der kun
får en mild udgave af døgnets lys, så badedyrene er farverige selv om natten. Bob og kaustik er periodiske over TOTAL, så
loopet er sømløst.
