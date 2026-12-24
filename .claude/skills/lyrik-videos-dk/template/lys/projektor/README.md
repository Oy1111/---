# Projektoren (bygget direkte efter brugerens reference R2, Gadepenge-videoen)

Brugeren 2026-12-24: "NEJ LAV PRÆCIS SÅEN I DEN STIL SOM VIDEOERNE". Den her motor rammer referencen side om side.

- `projektor.py`: lyset. `foto()` klargør rapperens billede, `laeg()` kaster det op på væggen, `Linje()` er teksten, `faerdig()` lægger stråler, støv, linse og korn på.
- `saira/`: skriften er **Saira 800, og hver linje strækkes til samme bredde med skriftens egen bredde-akse** (50 til 125). Det er den præcise skrift fra referencen (OFL).
- `eksempel/lamin.py`: hele Lamin – 100 % (30 s, 22 scener). Kør: `ROD=arbejdsmappe python3 eksempel/lamin.py stil mappe/ 60 185` (prøvebilleder), `... del 0 75 00.mp4` (render).
- `lyd_loop.py`: klipper sangen til et loop og giver den samme styrke som de andre videoer.

**Målt i referencen:** sort rum; et nyt kæmpe billede pr. linje (1-2 s), hårdt klip med lys i linsen (falder på 0,3 s); varm sort-hvid, og nogle gange én stærk farve (rød, blå, gul, grøn); tekst x 75-920, første linje y 216-318, bogstaver 100-190 px; ordet er sløret i 2-3 billeder og står så skarpt; korte stråler ned under ordene; ordene knækker 13 px hen over personens omrids; ansigtet skinner svagt igennem bogstaverne; lyset er rødbrunt i kanten; linsen nederst skifter side fra scene til scene; støv og enkelte lysprikker.

**Det, der gør det:** 10-16 forskellige rigtige billeder af rapperen. Find dem med `stile/soeg_video.py "Navn officiel video"` og `stile/hent_yt.py navn=ID …` (cover og tre billeder i 1280x720 fra hver af hans egne videoer). Klip Vevo-mærket fra (nederst til venstre).

**Fælder:** sammenlign altid i stor størrelse (540 px bred) ved siden af referencens billede. Strålerne skal regnes i mange små skridt (88), ellers ses teksten som ekko. Loop: lampen går ned til 0,5 % og op igen, så enderne mødes i mørke.
