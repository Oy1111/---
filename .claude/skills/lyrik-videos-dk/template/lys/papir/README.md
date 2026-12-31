# papir/: alt er klippet i karton under én lampe (Det orange ark, Orange Freestyle, §CB)

Lavet 2026-12-31. **Den første hele video i papirklip på lys-motoren.** Alt ligger i lag, har synlig tykkelse og kaster skygge på det, der ligger under. Filmen er ét kamera uden klip langs et papirpanorama på 31.000 px, og det er en ring: det sidste sted er det første igen.

![](oversigt.jpg)

**Kan bruges til:** papirklip i alle former. Pop op-bog, papirdukker, papkasse-by, et ark der foldes, en ting i én farve, der går igennem hele videoen. Tag motoren og figurerne, men **ikke** det orange ark, Strøget til Roskilde eller rejsen: de er brugt.

## I gang

```bash
export LYS_ROD=$PWD                      # arbejdsmappen med hent/t (Paper001, Paper002, Paper003 fra ../hent.py)
python3 start.py proeve.jpg              # samme sted om dagen og om natten
python3 film.py stills ud.jpg 0.9 3.1 13 # enkelte billeder (B=bredde K=pr. række FULD=sti til fulde png'er)
python3 film.py ark ud.jpg 60            # hele filmen som ark, ca. 12 s
ROD=$PWD ../vaerktoej/byg.sh film.py orange 1615
```

## Sådan virker lyset

Hver form bliver tegnet i fire lag på én gang: farven, **højden over bordet** (0-255), papirets struktur og det, der lyser. `lys()` går 78 px op mod lampen for hver pixel og ser, om noget er højere: det er skyggen. Derfor skal man aldrig tegne en skygge selv, kun give tingen en højde. 0,2 s pr. billede.

| Kald | Det gør det |
|---|---|
| `T.klip(sti, farve, h, tyk)` | et stykke karton i højden `h` med en mørk kant på `tyk` px. `tyk=0` er et hul eller en flade i samme plan |
| `T.ord('SKAT', x, y, st, t, t0, farve, ind='fald')` | bogstaver klippet ud ét for ét med få lige snit. `fald`, `klap` (folder op) eller `side`. `til=` lader dem falde af igen, `tid=[...]` giver hvert bogstav sin egen tid. Aldrig bredere end 870 px |
| `T.ordtryk` / `T.tekst` / `T.logo` | tryk på papiret uden højde: ord, almindelig skrift og ægte mærker |
| `T.rejs(x, y, k)` | klapper op om en vandret kant, k 0-1. Læg `fj()` på, så den svajer |
| `T.glo(sti, farve, k)` | vinduer, lygter og lyskegler om natten |
| `T.ark(P, farve, h)` og `orange_ark()` | et løst ark, der bøjer i vinden |
| `figur(...)` | papirmand med led: `kasket`, `haette`, `dreads`, tørklæde for munden, arme i vinkler |
| `haand`, `snakker`, `boble`, `dukke`, `saks`, `publikum` | hånd fra siden, hoved der snakker, taleboble, dukke i kæde, saks, mennesker foran scenen |
| `gaaende`, `bus`, `maager`, `drys` | en, der går forbi med en pose, bus 5C med passagerer, fugle, og klippet papir, der drysser |
| `danmark(s)` | Danmarkskortet som ét stykke karton, med Bornholm i sin egen ramme |
| `tog`, `perron`, `kattegat`, `maskine`, `bog`, `bitter`, `naese`, `lemanden`, `teltet` | de enkelte steder. Se dem i `steder1.py` og `steder2.py` |

## Fælder

- **Et færdigt sted må ikke stå stille.** Første udgave stod næsten stille i 1,5-2 s på STRØGET og KØBENHAVN. Lad nogen gå forbi, og sæt `T.slag = takt(t)`: så vipper alle bogstaver hver sin vej på slaget.
- **Lav aldrig en tekstur pr. farve.** Den første udgave brugte 4-14 s pr. billede, fordi hver ny farve byggede sin egen papirtekstur. Nu er der ét fælles strukturlag, og et billede tager 0,1 s at tegne.
- **Ringen skal gå op.** Alt, der gentager sig (huse, skyer, fliser, stjerner), skal have en bredde, der går op i 31.000 px. `huse(antal=36)` og `himmel` gør det. Ellers springer baggrunden i loopet.
- **Ting fra ét sted bliver synlige på det næste.** Kameraet ser 540 px til hver side. Luk vand med en kaj, og lad ting falde ud, når de er brugt.
- **Store ord skal stå midt for kameraet på ordet**, ikke midt på stedet. Læg kameraets punkter efter ordet.
- **Huse formet som bogstaver** kan kun læses med små vinduer, luft imellem og ingen buske foran: B blev til R.
- Mørke bogstaver oven på mørke vinduer forsvinder. Gør vinduerne lyse.
- Den ene farve må kun findes på det, der betyder noget. Alt andet er sort, creme og grå.
