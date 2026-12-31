# vejmand/: manden på vejskiltet (Vejmanden, Ukendt Kunstner – Hele dagen, §BZ)

Lavet 2026-12-31. Den lille mand på skiltet for vejarbejde (A39) har gravet hele dagen, og **i hver linje er han på arbejde i et nyt dansk vejskilt**. Skiltene er rigtige: refleksfolie i sekskanter, snavs, ridser, buler, bladskygger, galvaniseret rør og aluminium på bagsiden. De står i rigtigt lys foran rigtige optagelser, der er gjort uskarpe. Undertavlen under skiltet kommenterer linjen ("HELE DAGEN", "50 - 0", "12 TIMERS HVILE").

![](oversigt.jpg)

**Kan bruges til:** alt om arbejde, køen, rejsen, regler og forbud, byer og veje. Manden og skiltene virker også alene som én scene i en anden stil: et skilt på ordet *stop*, *tog*, *hjem*, *hospital* eller *Skagen*.

## I gang

```bash
export LYS_ROD=$PWD            # arbejdsmappen
python3 start.py proeve.jpg    # ét færdigt skilt, uden andre filer
```

Hele *Hele dagen* kræver optagelserne (`film/ID.mp4` fra Pexels, numrene står i `bag.py`), Ipren-pakken og Cillit Bang-flasken (`ting/`), duoens pressefoto fritskåret (`rap/duo.png`) og Danmarkskortet (`dk.json`, Natural Earth). Kilderne står i `assets/KREDITERING.md`.

```bash
python3 -c "import bag;print('\n'.join(bag.B))" | xargs -P4 -n1 python3 bag.py      # baggrundene, ca. 1 minut
python3 samlet.py stills mappe 1.6 8.6 22.9
python3 samlet.py bid 0 407 0.mp4 &  …                                            # fire dele, ca. 1,2 s pr. billede pr. kerne
```

## `mand.py`: manden med led

`mand(c, x, y, h, stilling, spejl=1, farve=SORT, bag=redskab, for_=foran)`. Fødderne står i (x, y). Kroppen er 100 høj, og hænder og fødder er steder, så knæ og albuer regnes ud.

| Stilling | |
|---|---|
| `forfra(hl, hr)` | lige forfra som på gangsti-skiltet. **Brug den, når han står stille.** Fra siden ser han skæv ud, når han står |
| `gaa(f)`, `loeb(f)` | f = 0-1 er to skridt |
| `grav(f)` + `bag=skovl()` | et spadestik, f = 0 er nede på slaget |
| `boks(f, arm)`, `bor(r)`, `syng(f)`, `sidde()`, `knae()`, `jubel(f)` | |
| `bland(A, B, k)`, `noegler(f, (tid, stilling), …)` | fra den ene til den anden |
| `kjole=1, haar=1` i stillingen | kvinden fra gangsti-skiltet |

## `skilt.py`: skiltet

| Kald | Det gør den |
|---|---|
| `Plade(navn, b, h, form, bund, fig, seed, snavs, rand)` | bund = det trykte, fig = det løftede, der må række ud over kanten (så giv mere `rand`). `p.bule = lambda t: [(x, y, r, k)]` slår buler: k er ca. 1. `p.ekstra = lambda t: maske` er mudder |
| `tegn(L, p, t, lys, K, x, y, yaw, pitch, rul, s)` | mere end 90 grader yaw viser bagsiden |
| `Lys(himmel, sol, retning, lygte=(x, y, r, styrke, farve), blad=)` | **lygte er det, der gør det ægte:** folien kaster forlygterne lige tilbage, mens sorte figurer bliver sorte |
| `stolpe(L, lys, K)`, `Kam(x, y, zoom, rot)` | zoomets fodpunkt er skiltets underkant, så skiltet vokser opad og aldrig rammer vandmærket |
| `trekant, firkant, rund, ottekant, rude`, `tekst(c, s, x, y, st)` | skriften er Overpass 800 (`ting/ttf/overpass-800.ttf`). `→` og `←` i teksten bliver til vejpile |

## `tavler.py` og `film.py`

- `advarsel(gul)`, `_T` (trekant), `_F` (blå tavle), `under('TEKST')` (undertavle), `graver()`, `bunke()`, `hus()`, `bil()`, `seng()`, `lokomotiv()`, `Ting(fil, bredde)` (et produktfoto i scenens lys), `danmark()`.
- 27 færdige skilte: A39, C41 vognbredde, sangboks, boksering, STOP, A75 med damplokomotiv, hjemzone, hotel, P-skive, rundkørsel, 20-krone, læge, hold tilbage, trafikspejl med et foto i, u-vending forbudt, 0-24, spa, 10 % stigning, omkørsel, rasteplads, kage, Lolland-Skagen, bjerget af jord, gangsti, hovedvej, guldgraver og LIKE/FØLG/SKRIV.
- Overgange i `OV`: skiltet drejer om stolpen og er et nyt på den anden side (`drej`), bliver slået rundt (`snur`), en lastbil kører forbi (`lastbil`, Netto og DSB), whip, op og ned ad stolpen (`ned`), champagnen stiger (`bobler`), mudder (`mudder`), zoom, blitz og et glimt af rent glas (`blank`).

## Fælder

- **Tre linjer tekst fylder ned til y 640.** Skiltet må højst være 705 px højt og stå med foden ved 1402. `hovedskilt()` regner det selv ud.
- **Hvide figurer blev grå om natten,** da alle figurer var matte. Nu er det kun de sorte.
- **Buler med k over 2 gør hele skiltet mørkt.** Hold dem omkring 1.
- **Baggrundene skal være meget uskarpe** (blænde 3-5 px på 360 bredde), ellers slås de med skiltet.
