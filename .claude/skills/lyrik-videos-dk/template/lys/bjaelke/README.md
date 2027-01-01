# bjaelke/: den sorte censurbjælke som hovedperson, klippet i papir (Bjælken, TopGunn – Dejlig, §CI)

Lavet 2027-01-01. På coveret har alle en sort bjælke over øjnene undtagen TopGunn. Her hopper bjælken af og **bliver til alt, linjen siger**: solbriller, læbestift, bardisk, skoledør, stilet, hank på tasken, bageplade, narrehue, telefon og saks. **Kun den er helt sort.** Alt står i papirmotoren `../papir/papir.py`, så start der, hvis du mangler et ord om lyset.

![](oversigt.jpg)

## Filerne

| Fil | Hvad den gør |
|---|---|
| `bj.py` | motoren: `morf(A, B, k)` (bjælken bøjer sig om til den næste form), `bjaelke()`, `sort()`, `flip()`, `censur()`, `Portraet` (et ansigt i papirlag), `foto()` og `film()` (rapperen i raster, stillet efter øjnene), `vaeg()`, `kabler()`, `blitzlys()` |
| `sc1.py` | omkvædet: coveret i papir, det delte ansigt, parret med briller, billeder på hovedet, ansigt i tre strimler, læbestift og kys, glas der vælter, rødt papirhav |
| `sc2.py` | verset: skole, afgangsbevis, stilet, Louis Vuitton-taske, bageplade, kærestebrev, nar, telefon, saks, parret med LIKE / FØLG / SKRIV |
| `film.py` | `STED` (hvornår næste ark kommer, og fra hvilken side), ordene `tx_A` til `tx_P`, `BAR` (hvem der tegner bjælken hvornår) og `billede(n)` |
| `forb.py` | `lag()`: et billede → papirlag i `port/`, og `trykt()`: et foto → raster med hvid klippekant |
| `hun.py` | et AI-ansigt → papir, hvor hud, hår, trøje, læber, iris og øreringe er hver deres papir |
| `bolle.py` | bollerne i fem lag papir med birkes |
| `port/` | færdige papirlag: `hun`, `hun2` (griner), `kryds` (arme over kors), `eks`, `bolle0-5`, `sko` |
| `ai_plan.json` | prompterne til de opdigtede ansigter og bollerne |
| `tid.py`, `lyd.py` | ordtider fra to målinger, og udsnittet med usynligt loop |

## Genbrug hver for sig

- **En ting, der bliver til noget nyt på hver linje:** skriv formen som en liste af punkter, og kald `sort(T, morf(A, B, d_(t, a, b)))`. Er begge en bjælke, drejer den af sig selv, så den aldrig bliver en skæv rude undervejs. Lad formen ligge 0,15-0,2 s om det, og lad den lande på ordet.
- **Papirportræt:** `Portraet('hun').tegn(T, x, y, st)`, hvor `st` er px mellem øjnene. Rapperens udklip bruger samme mål (`pf(T, navn, x, y, st)`), så to halve ansigter altid passer sammen.
- **Et ord, der skal dækkes:** `_cens('ORDET', fra, til, y, st)` regner selv ud, hvor bjælken skal ligge.
- **Næste ark:** en linje i `STED` med `op`, `ned`, `h`, `v` eller `saks` (arket klippes over og falder til hver sin side).

## Kør den

Kopiér filerne her til `$S/b`. I arbejdsmappen `$S` skal der være `b/` med filerne, `b/port/`, `b/tryk/` (rapperens udklip fra `trykt()`), `b/p_titel.png` (coverets bogstaver som maske), `b/hent/t/` (papiret Paper001, Paper002 og Paper003 fra `../hent.py`) og `lyd/fuld.wav`. Mangler et billede, kommer bare fejlen `'NoneType' object is not subscriptable`.

```
export S=/en/mappe LYRIK=/sti/til/skills/lyrik-videos-dk; cd $S/b
python3 film.py stills ark.jpg 0 1.9 12.2 45.7      # udvalgte billeder
ROD=$S/r bash $LYRIK/template/lys/vaerktoej/byg.sh film.py dejlig 1657  # hele filmen, cirka 7 minutter med fire kerner
```

Coveret, billederne af TopGunn, musikvideoerne og sangen ligger ikke her.
