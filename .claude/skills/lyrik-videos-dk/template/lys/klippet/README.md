# klippet/: papirfotos med huller i, og et andet foto i farver bagved (Klippet ud, Er Her, §BK)

Alt er sort-hvide fotoprint, der fylder hele skærmen. En saks klipper langs omridset, stykket falder ud mod os, og gennem hullet ses farverne fra et foto, der ligger et stykke bagved. Hullet kaster rigtig skygge, papiret har en hvid kant, og lampen spejler sig i fingeraftrykkene.

```bash
export ROD=/sti/til/arbejdsmappe SKILL=/sti/til/lyrik-videos-dk; cd $ROD
E=$SKILL/template/lys/klippet/eksempel
python3 $E/hent.py f                         # 38 fotos (StockSnap og Burst, gratis). Musen hentes for sig: iNaturalist, foto 221438373 (CC0) -> f/mus1.jpg
python3 $E/masker.py kat par flaske ...      # personen eller tingen klippet fri -> a/NAVN.png (3 sekunder pr. foto)
python3 $E/klar.py                           # mere baggrund foroven til de fotos, der er for lave til 9:16
python3 $E/lav.py sang.wav                   # skriver loop.wav og ord.json i eksempel/ (loop.wav må ikke i repoet)
python3 $E/ordtjek.py                        # står hvert ord længe nok, og hænger loopet sammen?
bash ../vaerktoej/ark.sh $E/film.py ark.jpg 8 0 104 299 420      # 24 prøvebilleder på 20 sekunder
bash ../vaerktoej/byg.sh $E/film.py navn 1656                    # hele filmen, ca. 7 minutter
bash ../vaerktoej/lever.sh navn $E/loop.wav ud.mp4 26
```

Rapperens egne billeder ligger i `r/` (`stile/rapper.py` og billeder fra kunstnerens egne musikvideoer). De er aldrig i repoet.

| Del | Det, den gør |
|---|---|
| `hul.py`: `udsnit`, `sorthvid`, `farve` | foto til print: (midte, bredde), spejlede kanter, sort-hvidt med korn og papirtone, eller varmt farvefoto til bagved |
| `saks(maske)`, `Hul([punkter])` | en maske bliver til det kantede omrids, en saks kan klippe. `Hul` er hullet i printet |
| `snit(h.C, k, form)` | saksens spor: de første `k` (0-1) af omridset som en revne med lys i, plus spidsen og retningen |
| `Visning(t, kam, lampe)` | ét billede bagfra: `.bag(foto, dyb)` · `.lag(...)` noget mellem baggrund og papir · `.print(foto, hul)` · `.stykke(foto, hul, x, y, rx, ry, rz, hoejde, om=hængsel)` · `.ting(...)` løse ting ovenpå |
| `film.py`: `fald`, `saks_paa`, `kort`, `overgang` | stykket falder ud · saksen (fotoet delt i to blade) følger sporet · hele billedet som et foto, der kan smides, trækkes, klippes over, falde eller vendes |
| `person(navn, px, py, sx, sy, skala)` | rapperens foto med fotoets pixel (px, py) på skærmens (sx, sy) og baggrunden farvet om til lampens rav |
| `scener.py` | de 24 scener. Hver er 5-15 linjer: `aab()` klipper og åbner, `fald()` smider stykket |

**Regler, der holder stilen**
- Farver findes kun i hullerne. Skriften har ét ord i rav, samme farve som lyset indefra.
- Et ord i rav må aldrig ligge oven på et hul med rav i. Så er det creme.
- Ingen scene må stå stille i mere end ét slag, før noget bliver klippet, vokser eller skifter.
- Klip hullet på ordet: sporet begynder 0,3-0,55 s før, og stykket slipper 0,03 s før ordet.
- Rapperen er altid et foto *bag* papiret, set gennem et hul. Han bliver aldrig sat ind i billedet.
- Et hul på under 0,6 sekund skal rives ud til siden (`vx=3300, g=9000`), ellers ser man aldrig, hvad der er bagved.
- Lysegrå leggings og bar ryg ligner nøgen hud i sort-hvid. Vælg et andet foto.

**Kan genbruges til:** breakup, jalousi, "slet hende", gruppefotos, familiefotos, forsvundne venner, før og nu. Selve idéen må ikke bruges igen, uden at brugeren beder om det.
