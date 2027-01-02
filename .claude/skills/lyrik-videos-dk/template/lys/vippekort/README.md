# vippekort/: ét billede med to sider, der skifter, når kortet vippes (Vippekortet, Jonathan – Fake det, §CK)

Lavet 2027-01-02. Hele videoen er ét riflet **vippekort** (som de gamle klistermærker og postkort, hvor en hest galopperer, når man vipper det). Den ene side viser det, hun spiller, og når kortet vippes **på ordet**, ser man det, der er sandt. **Reglen gennem hele videoen: det falske er i støvede farver med gul skrift, det sande er sort-hvidt som coveret med hvid skrift.**

![](oversigt.jpg)

## Filerne

| Fil | Hvad den gør |
|---|---|
| `kort.py` | motoren: `Kort(billeder, dybde)`, `hjem()` (kortets plads i rummet) og `tegn()` (100 riller, hver med sin egen vinkel til øjet, så siden skifter rille for rille hen over kortet; to billeder oven i hinanden midt i skiftet; dybde i motivet; glans på hver rille; afrundede hjørner og skygge). `skr()` og `linje()` er skriften, som er trykt **i** kortet og derfor selv vipper |
| `scener.py` | de 15 kort, ét pr. linje: `fase(t, [(tid, side, varighed)])` er det eneste, der skal til for at vippe på et ord. Desuden `draabe()` (en tåre, der bryder lyset), `regn()`, `bobler()` og `s4()` (et kompas med egen nål) |
| `vaeg.py` | slutningen: kameraet går ud fra ét kort til et bord med 25, og de vipper som en bølge til FAKE DET, JONATHAN, LIKE, FØLG og SKRIV |
| `film.py` | `SC` (hvornår), `OV` (overgangene), `SLAG` (små stød), `billede(n)` |
| `billeder.py` | gør fotos til kort: `farv()` (falsk), `sh()` (sandt), dybdekort fra en maske, og skilt, seddel og ur |
| `blink.py` | måler flimmer i udvalgte stykker, før der renderes: `python3 blink.py 10:12.6 47:49`. Grænsen er .25 |
| `hjerte.py`, `masken.py`, `hund3.py`, `bolden.py` | små rettelser af AI-billederne: urværket i røntgenbilledet, hendes ansigt på masken, hunden rykket ned, og fodbolden lagt frit på knæet |
| `ordtjek.py` | optager alle ord, mens kortene tegner dem, og siger, hvis et ord mangler eller står under et kvart sekund |
| `ai_plan.json` | prompterne. Side B er altid lavet med side A som `ref`, så de to ligger oven på hinanden |
| `lyd.py` | udsnittet med usynligt loop |

## Genbrug hver for sig

- **Et foto, der har to sandheder:** `K = Kort([A, B], [dybde_a, dybde_b])`, og `laegkort(L, greb(K, fase(t, [(ordtid, 1)]), t, T))`. Virker med alle fotos, også uden AI: rapperen glad og alvorlig, før og efter, en ting og dens pris.
- **Tre sider** (`gennem`: Jonathan → hende → røntgen): giv tre billeder og `fase` til 2.
- **Ansigter skal ligge oven på hinanden.** `oejne(billede, øje1, øje2)` stiller to fotos efter øjnene.
- **En væg, der skriver:** `_raekke('ORD', …)` laver ét billede på tværs af fem kort, og hvert kort viser sit stykke. `side()` giver hvert kort sin egen forsinkelse, så ordet kommer som en bølge.
- **Overgangene** (`OV`): vend om på bagsiden, kast væk, dyk fra rund ting til rund ting, smæk et nyt kort oveni, skub, lameller som på en gammel reklametavle, og bid af kortet.

## Tal, der virker

- 100 riller på 1200 px. Vip på ±6,5° med et lille overslag på .20-.28 s. Hurtigere ligner et klip, langsommere bliver grødet.
- Skrift: lille linje 124 px og nøgleord 330 px i kortets mål, i den øverste tredjedel, hvor billedet er tomt. Bed om "a lot of empty wall above" i alle prompter.
- Ryst ikke kortet hurtigere end 3 Hz, og vip højst tre gange på et sekund. Ellers flimrer rillerne.
- Dybden er 46 px mellem motiv og baggrund. Over 60 får kanterne trappetrin.

## Kør den

Kopiér filerne til `$S/b`. I arbejdsmappen `$S` skal der være `b/loop.wav` (fra `lyd.py`), `ai/` (fra `ai_plan.json`), billederne af rapperen i `jx3/` og `j/`, og `t/velour_velvet` (Poly Haven, CC0).

```
export S=/en/mappe LYRIK=/sti/til/skills/lyrik-videos-dk LYS_ROD=/en/mappe LYS_HENT=/en/mappe/hent; cd $S/b
python3 hjerte.py; python3 masken.py; python3 hund3.py; python3 bolden.py          # retter AI-billederne
python3 billeder.py fest barn hund kompas troede oje knae maske3 ur seddel grin kage facade cover
P=3 python3 film.py stills ark.jpg 1.02 13.4 24.1 33.8          # udvalgte billeder. STUB=1 bruger andre kort, hvor et mangler
python3 ordtjek.py
ROD=$S/b bash $LYRIK/template/lys/vaerktoej/byg.sh film.py vippekort 1688      # hele filmen
```

`ref` i `ai_plan.json` er set fra `$S`. Skal kameraet tættere på, så læg billederne i dobbelt størrelse i `ai2x/` (`template/lys/chauffoer/plader.py`), så bliver de brugt i stedet. Det var ikke nødvendigt her, for rillerne bestemmer skarpheden.

Sangen, coveret og billederne af Jonathan ligger ikke her.
