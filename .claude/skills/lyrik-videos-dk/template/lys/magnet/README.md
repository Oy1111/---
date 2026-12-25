# Magnet: jernspåner på et sort bord (stil 88, Magneten)

170.000 jernspåner ligger på en sort gummimåtte under én lampe. En rød magnet kommer forbi, og spånerne samler sig til det, teksten siger: et ansigt, en bil, en hest, et ord. Alt er lys på rigtige materialer: måtten er fotograferet, tingene er rigtige fotos klippet fri, og hver spån er en lille skæv stålsplint med egen retning, hældning og glans. Magneten er den eneste ting fra Blender (36 små billeder i `sprite/`).

Færdig film: `come_my_way/` (D1ma, Vc Barre – Come my Way). Opskrift: `references/scene-opskrifter.md` §BB. Se `oversigt.jpg`.

## Kom i gang

```bash
mkdir -p min/lyd && cd min
python3 ../.claude/skills/lyrik-videos-dk/template/lys/hent.py hent acg:Rubber004        # måtten (CC0)
LYS_ROD=$PWD python3 ../.claude/skills/lyrik-videos-dk/template/lys/magnet/start.py prove.jpg
```

`start.py` er en hel lille film på 8 sekunder (tre billeder, en ting, magneten, tekst og loop). Kopiér den, og byg videre. Ligger der en `lyd/ordtider.json` i mappen, bruger motoren dens slag og længde.

## Filerne

| Fil | Indhold |
|---|---|
| `spaan.py` | spånerne. `Billede(lys)` gør et foto til spåner: hvor lyst der er, bestemmer hvor tæt de ligger, og formerne i fotoet bestemmer, hvilken vej de peger. `felt()` giver feltlinjerne mellem poler. `tegn()` lægger dem på bordet med glans, skygge og fart |
| `bord.py` | måtten under lampen, `Magnet` med pels af spåner på polerne, og `magnet_paa()` |
| `smed.py` | ting i krom, stål, guld og plastik ud fra en form: `metal()`, `kugle()`, `rulleoeje()`, `plaster()`, `knap()`, `glimt()`, `lysplet()` |
| `film.py` | tidslinjen: billeder, skift, ting, magnet, kamera, lampe, kontaktark |
| `foto/` | rigtige ting klippet fri og klar til brug i alle stile: håndjern, kromkranie, stopskilt, rød stilet, redningskrans, galakse, æsel, galopperende hest (11 billeder), Hennessy-mærket og et kort over Norden. Kilderne står i `foto/KREDITERING.md` |

## Sådan bygges et billede

```python
from film import *
@billede('bil')                                                     # et billede af spåner
def _(): g,a=…; return B_(toner(g*a,a),bund=.004,rille=.4,antal=.7)   # antal = hvor stor en del af spånerne der er med
skift('bil',12.96,.42,'fej',fra=(1250,400),til=(-200,1300))          # står færdigt på 12,96; flyveturen tager 0,42 s
@liv('bil')                                                         # bevægelse inde i billedet
def _(X,t): X.x+=…                                                  # X = x, y, a (retning), t (lys), z (højde), sk, alfa
magnet(12.4,13.3,lambda t:(x,y,vinkel,størrelse,højde),kraft=.4)     # magneten og hvor hårdt den trækker
@over(9.9,10.8)                                                     # en rigtig ting oven på spånerne (under(…) = under dem)
def _(L,t): laeg_ting(L,flaske,540,1100,300,v=4,z=.3)
stoed(9.91,12); lampe(9.9,10.2,1.,1.3)                               # et slag i bordet, lampens styrke
```

**Flyvetur (`skift(..., art)`):** `fej` (magneten fejer forbi, og sværmen følger), `sug` (alt ind i ét punkt og ud igen), `spraeng` (trykbølge), `fald` og `stig` (bordet vippes), `ryst`, `hvirvel`, `dyk` (kameraet ned gennem billedet), `bolge`, `ring` (ring i vandet), `drys` (spånerne løber ned til næste linje, og resten bliver liggende) og `klip`. Brug aldrig den samme to gange i træk.

**Feltlinjer:** `base=flad([(x,y,+1),(x2,y2,-1)])` sammen med `s1=30,s2=30` giver de ægte buer fra pol til pol. Uden det følger spånerne lysets kant og lægger sig i ringe om polen. Modsatte fortegn trækker, ens fortegn skubber.

**Teksten** er ren Anton i creme øverst. `come_my_way/tekst.py` får hvert ord til at skubbe spånerne væk, når det lander, så der altid er sort bag bogstaverne.

## Fælder

- **Hold spånerne om tingen.** Et helt billede fyldt med spåner bliver gråt mudder, og look-tjekket siger "for lidt ro". `bund=` er løse spåner overalt: hold den under .006, og lad dem falde af ud mod kanten.
- **Ansigter kræver hård kontrast** (`toner(..., gam=1.9, clahe=.25)`) og mindst 700 px i bredden, ellers kan man ikke se, hvem det er.
- **Tænk på, hvad jern kan.** Ting af metal ligger ovenpå og bliver tiltrukket. Alt andet (mennesker, dyr, steder) er spåner.
- **Store ord bygges med `drys`.** Titlen kom først ind ord for ord med `stig`: alt fløj ud og ind igen, og det blinkede sort to gange på 0,4 sekund. Nu bliver COME stående, og spånerne løber ned og bliver til MY og så WAY (`_titel` i `come_my_way/sc_d.py`).
- **Se tre billeder inde i hvert skift.** Trækker et billedes `liv` spåner væk (magneten river et hjerte ud), skal de slippes igen, når det næste begynder, ellers mangler der store stykker. Det klarer `tilstand()` selv. `python3 enkelt.py` i `come-my-way/` finder enkelte billeder, der ikke hører til.
- **Tjek filmen mod sig selv, før den bliver sendt.** Et stillbillede kan være rigtigt, mens filmen er forkert, hvis noget lægger sig oven i sig selv fra billede til billede. BOOM og POW blev brændt helt hvide på den måde. `python3 taet.py` i `come-my-way/` regner hvert 24. billede om for sig selv og sammenligner.
- **Spånerne må ikke dække teksten:** top-zonen (y < 640) skal være fri eller mørk, også mens de flyver.
- Rapperen er altid *et billede af spåner* eller et tryk, aldrig lavet om, og aldrig sammen med våben.

**Tid:** ca. 2 sekunder pr. billede pr. kerne (170.000 spåner, bevægelsessløring; 4 sekunder, når der ligger ti ting på bordet), så 55 sekunder tager ca. 15 minutter på 4 kerner. Ret kun få billeder ad gangen, når filmen er renderet. `SPAAN=60000` giver hurtige prøver.
