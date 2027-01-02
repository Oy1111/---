# silke/: rigtigt stof i bevægelse, og en verden til tryllenumre (Silkeklædet, Kidd – Buongiorno, §CJ)

Lavet 2027-01-02. Coverets lille gule firkant er **tryllekunstnerens silkeklæde**. Det er regnet ud som et net af punkter med vægt, vind og kollision, så det falder, folder sig og bliver revet væk som rigtigt stof. Alt andet er fotos i coverets mørkeblå og creme, og **kun klædet og det, det rører, er gult**.

![](oversigt.jpg)

## Filerne

| Fil | Hvad den gør |
|---|---|
| `silke.py` | motoren: `ark()` (et stykke stof), `sim()` (fald, vind, kugler og kasser, det kan lægge sig om, punkter, der bliver holdt), `tegn()` (satin med glans langs trådene, folder, skygge i sig selv) og `bordskygge()` |
| `verden.py` | `duo()` (foto → mørkeblå til creme, men det gule bliver), `plade()` og `plpx()` (et billede som scene, og hvor et punkt på det ligger på skærmen), `frit()` (ting klippet af grønt), `saet()` (sæt tingen ind med skygge), `net()` og `torus()` (blankt metal), `oeje()` (glasøje, der kigger), `baand()` og `tekstbaand()` (silkebånd med skrift), `fej()` (overgangen), `klaede()`, `ord_()` og `raekke()` (skriften, som selv skifter mellem creme og blå) |
| `sc1.py`, `sc2.py` | de 22 tryllenumre, ét pr. linje |
| `film.py` | `SC` (hvornår), `OV` (17 overgange), `SLAG` (små stød), `billede(n)` |
| `kanin_t.py` | den trætte kanin: de stående ører væk, lukkede øjne på |
| `ordtjek.py` | står hvert sunget ord i koden på sin tid? |
| `ai_plan.json` | prompterne til pladerne |
| `lyd.py` | udsnittet med usynligt loop |

## Genbrug hver for sig

- **Silken som overgang:** `fej(B, k, retning, seed)`, hvor `k` er antal billeder siden start. Den dækker alt fra k 7 til 13 og er væk ved 16. Klip på k 10. `seed` 1-3 er tre forskellige stykker, 99 er en, der bliver hængende et halvt sekund og bliver revet væk på ordet (`_rolig`). Hold `k` på hele tal, ellers bliver folderne slørede. `rolig_()` løfter skyggerne, mens stoffet fylder alt, så det ikke flimrer.
- **Klæde over en ting:** lav `_kol(t)` (kugler og kasser i cm), slip stoffet, og lad formen forsvinde på ordet. Så falder klædet tomt sammen: `s19` (*vi to mangler ingenting*) og `s11` (klædet bliver revet af en æske).
- **Ting, der skal hænge fast:** giv punkter i `pins` lidt slæk, ellers glider stoffet af (`_topins`).
- **Glasøjne, der kigger på noget:** `oeje(B, x, y, r, se=(-1..1, -1..1), farve)`. De blinker med `laag`.
- **Et ord på et bånd:** `tekstbaand('ORD ORD', ...)` og `baand(C, b)`. Kig på, om det er spejlvendt.
- **Coverets farver på alle fotos:** `duo(L, gul=True)`. Alt bliver samme verden, og det gule overlever.

## Kør den

Kopiér filerne til `$S/b`. I arbejdsmappen `$S` skal der være `b/loop.wav` (fra `lyd.py`), `ai/` (pladerne fra `ai_plan.json`), `ai2/isse.png` (toppen af porcelænshovedet, skåret ud af `ai/buste.png` og gjort fire gange større), `ai2/kanin_luk.png` (fra `kanin_t.py`), `link/cover_uden_kant.jpg`, rapperens udklip i `kl/` og billedet til slutningen, `b/zulu_x3.png`.

```
export S=/en/mappe LYRIK=/sti/til/skills/lyrik-videos-dk; cd $S/b
P=3 python3 film.py stills ark.jpg 3.6 18 29.5 43.6          # udvalgte billeder
ROD=$S/b bash $LYRIK/template/lys/vaerktoej/byg.sh film.py silke 1662      # hele filmen
```

Første gang regner den stoffet ud og gemmer det i `sim/` (10-40 sekunder pr. stykke). Sangen, coveret og billederne af Kidd ligger ikke her.
