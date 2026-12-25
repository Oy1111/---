# Skærm: en side i ægte LCD-pixels, filmet tæt på (Indlæser, "Volkan – Bimmer Eller Benza", §BC)

![](../../../stile/preview/indlaeser.jpg)

`skaerm.py` tager en almindelig side (et billede, hvor hver celle er én pixel på skærmen) og filmer den: hver pixel bliver til en rød, en grøn og en blå stribe, kanterne glider ud af fokus, der er fingeraftryk og støv på glasset, og kameraet kan køre, zoome, dreje og vippe. Ca. 1 sekund pr. billede i 1080x1920 med ét tråd-sæt, så 55 sekunder tager 7 minutter med fire processer.

```python
import sys; sys.path.insert(0, '.claude/skills/lyrik-videos-dk/template/lys/skaerm')   # ROD=arbejdsmappe skal være sat
from skaerm import *; from lys import fremkald
f, a = lag(620, 1120, lambda c: (rr(c, 60, 300, 300, 420, 7, (206, 210, 217)), tx(c, 'Prøv igen', 180, 370, 24, (24, 27, 33), just='m')))
P = np.power(f, 2.2)                                                      # siden i lineært lys
L = film(P, cx=180, cy=360, z=4.8, tx=.11, ty=-.05, ro=.03, eks=1.22, aab=6.5, fokus=.992, fart=(0, 0))
I = fremkald(L, 0., eks=1.26, gloed=.12, korn=.022, vig=.72)
```

| Styring | Hvad den gør |
|---|---|
| `cx, cy` | det punkt på siden, kameraet peger på |
| `z` | hvor mange billedpunkter en pixel fylder: over 4 ses hver pixel, under 3 er det et rent foto |
| `tx, ty, ro` | skærmen drejes væk, vippes og ruller. ±0,12 og ±0,03 er nok |
| `fokus, aab` | hvilken dybde der er skarp, og hvor hurtigt resten bliver sløret |
| `fart` | kameraets fart i px pr. billede: giver bevægelsessløring. Regn den uden rystelsen på slaget |
| `lampe, farve` | genskinnet i glasset. Skru op, når en lighter eller et billys rammer skærmen |
| `vx, vy` | tegn kun den del af siden, kameraet ser (`lag(..., vx=, vy=)`), så går det tre gange så hurtigt |

**Det færdige, der kan bruges igen** (`eksempel/`, hele filmen):
- `side.py`: vinduer (`vindue`, `pop`, `knap`, `kryds`, `flue`), et foto i klodser, der loader linje for linje (`foto_`, `klods`), hjulet med et mærke i midten (`hjul`), beskeder, søgefelt, kort med tremmer, skyder, kopiér og sæt ind, fejlvinduer i en hale, SOLGT-bånd, knapper til LIKE/FØLG/SKRIV, og musen med klik (`MU`, `mus`).
- `film.py`: kameraets vej som en liste (`KAM`), rystelse på slaget (`RYST`), lighter og røg som genskin (`genskin`), og teksten som linjer med `*ravgult*` og `_creme_`.
- `kort.py`: et rigtigt bykort fra OpenStreetMap. Hent området med `curl 'https://api.openstreetmap.org/api/0.6/map?bbox=VEST,SYD,ØST,NORD' -o ROD/vestre.osm` (højst ca. 1 x 1 km), og ret, hvad der skal fremhæves. Skriv "© OpenStreetMap" i leveringen.
- `foto.py`: et udklip af en bil sat ind i en rigtig p-kælder med lygter, spejling og skygge.

**Materiale, første gang:** ambientCG `Fingerprints001` og Poly Haven `parking_garage` og `stuttgart_suburbs` med `python3 template/lys/hent.py` (se `lys/README.md`).

**Genbrug:** motoren må bruges igen, idéen ikke. En annonce, der loader, er taget. Prøv et kassedisplay, en bilradio, en babyalarm eller et ur.
