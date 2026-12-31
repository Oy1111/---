# elevator/: hele sangen er én elevatortur (Elevatoren, MellemFingaMuzik – AMG, §BW)

Lavet 2026-12-31. Dørene i en rigtig elevator går op præcis på ordet, og bag dem ligger det, linjen siger: et klip fra musikvideoen, en rigtig optagelse, et foto eller et AI-billede af et sted. Elevatoren selv bliver finere gennem sangen: slidt kælder, børstet stål, guld og marmor. Tallet over dørene er et LED-display, der spiller med.

```bash
export ROD=/sti/til/arbejdsmappe                 # pl/ pl2/ mvk/ stk/ foto/ kommer til at ligge her (ligger ikke i repoet)
D=.claude/skills/lyrik-videos-dk/template/lys/elevator
cp $D/eksempel/ord.json $ROD/; cp LYD.wav $ROD/amg.wav          # amg.wav bruges til at måle bassen billede for billede
python3 stile/ai_billede.py $D/eksempel/plader.json $ROD/pl     # 21 plader, 35-40 minutter i baggrunden
python3 $D/../chauffoer/plader.py $ROD/pl $ROD/pl2              # dobbelt så store
# mvk/<navn>_%03d.jpg = klip fra musikvideoen i 30 b/s, stk/<navn>_%03d.jpg = rigtige optagelser, foto/ = fotos
ROD=$ROD bash $D/../vaerktoej/byg.sh $D/eksempel/film.py navn 1616
```

**De tre elevatorer og resten af de færdige plader ligger i `plader/`** (jpg, 768 x 1344), så en ny video ikke skal vente på dem. Motoren bruger dem af sig selv, når de ikke ligger i `$ROD`. Skal de være skarpere, så læg dem i `$ROD/pl` som png, og kør `chauffoer/plader.py`. `cctv_tom` er overvågningsbilledet, hvor AI'ens sko er malet væk.

| I `motor.py` | |
|---|---|
| `DOER[n] = (x0, y0, x1, y1, søm, display)` | hvor åbningen, sømmen mellem dørene og displayet er på pladen, i pladens egne 768 x 1344. Det er alt, der skal måles på en ny plade med døre (tog, garage, pengeskab, skab, saloon) |
| `doer(n, M, k, B, spild, gulv, lys, ekstra)` | dørene åbnet k (0-1) med billedet B bag. Dørbladene er pladen selv i to lag. Lyset fra B falder ind i kabinen (`spild`) og spejler sig i gulvet (`gulv`). `ekstra(c)` tegner på selve dørbladene, så ord eller et mærke deles, når dørene går op |
| `aaben(t, op, luk, h)` | hvor åbne dørene er: de rammer præcis på ordet med et lille hop |
| `bag_i(n, M, billede, z, fx, fy, dx, dy, g)` | læg et billede i åbningen. Musikvideoen er meget bred, så `fx` vælger personen |
| `display(O, n, M, 'PH', op, t)`, `tavle(A, r)`, `prikker(s)`, `pil(op, t)` | LED-displayet: 5 x 7 prikker pr. tegn, rullende pil, glød. `tavle` kan også vise en kurve eller store tal |
| `Tx([(versalhøjde, y, 'ORD ORD', [tider])], slut)` | ren Anton i creme med blød skygge på scenen. `flyt` flytter hvert ord for sig |
| `etage(A, B, k, op)` | overgangen: elevatoren kører en etage, og betonkanten passerer |
| `bas(t)`, `styrke(t)`, `ryst(t, [(tid, px)])` | sangens egen bas, og rystelser på anslag |

| I `eksempel/film.py` | |
|---|---|
| `rul(n, M, etager, p, v)` | dørene står åbne, mens elevatoren kører: etagerne suser forbi udenfor med beton imellem. Bruges til "til en penthouse" og til det frie fald, der lukker loopet |
| `panel(n, M, navne, t, taend)` | knappanelet: indgraverede tegn på AI-pladens blanke knapper, og ringe, der tænder. `PAN[n]` er knappernes midter |
| `s_hoejt` | hullerne i en højttaler danner et ægte logo og lyser med sangens egen bas |
| `pengevaeg()`, `ud_af(...)` | penge helt op bag dørene, og sedler, der vælter ud mod kameraet |
| `prismaerke(...)` | lapper fra en prispistol med navn, pris og stregkode |
| `s_bevis` | overvågningsskærmen: tasken er der, signalet hopper, og så er den væk |
| `pose(...)` | luksusposer skåret fri af én AI-plade med ægte mærker på |

## Fælder

- **Anton er .860 høj, ikke .73.** `F16.CAP` er for lille, så to linjer rører hinanden. Motoren her har den rigtige værdi.
- Ringen på **Å** rammer linjen ovenover. `T2` flytter selv linjerne 44 px fra hinanden.
- Et bredt logo i huller kræver tætte huller (14,5 px). Med 25 px blev AMG til en rød stribe.
- Sedler bag dørene ligner konfetti, hvis de er lyse og ens. De skal krølle, ligge i fem lag og være mørke imellem.
- I spejlet ligger pladens loft oven på det grønne: skub personen ned, ellers forsvinder hovedet.
- Skriv **"perfectly frontal"** og **"closed doors"** i prompten. Så er dørene lige, og åbningen er et rektangel.
- En **grøn skærm kaster grønt lys** på bordet og koppen, og det bliver også skåret ud. Sæt navnet i `RUDE`, så kun den største grønne flade tæller, og mål resten af skæret væk.
- En **mørkegrøn pose på grøn baggrund** kan ikke skæres på farven, kun på lyset (`poser_`).
- Knappernes midter passer aldrig efter prompten: AI'en lavede 6 rækker i stedet for 5. **Mål pladen, og ret `PAN`, `PGN` og `PL`.**
- Tekst oven på et knappanel kan ikke læses. `daempet` gør panelet mørkt bag ordet.
- Er tasken på pladen **åben og tom**, så fyld den (`fyldt`): sedler i åbningen med skygge langs kanten.
- AI'en skriver falske navne på skærme og måtter. Kig efter dem i 1:1, og mal dem væk, eller læg det ægte mærke ovenpå.
- En **silhuet af en båd i solnedgang** kunne ingen se var en båd på 0,9 sekund. Vælg optagelsen, der læses på et øjeblik: her en hvid båd lige fra oven, drejet 54 grader, så den skyder opad i den høje døråbning (`stk/speed`).
- **Musikvideoen kan selv have sorte blink.** Mål lysstyrken på hvert billede i et klip, før det bruges, og spring de sorte over (`mvk/bagl`). Ellers blinker døren sort midt i ordet.
- Skriv aldrig en `#`-kommentar midt i en af de lange linjer: resten af linjen forsvinder.
