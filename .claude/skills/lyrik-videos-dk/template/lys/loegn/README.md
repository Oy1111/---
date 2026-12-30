# loegn/ : løgnedetektoren, hvor papiret kører, og pennene skriver sangen

En gammel løgnedetektor set lige oppefra. **Papiret kører op ad skærmen, spørgsmålene står på det, og sangen er svarene.** Tre penne følger med (HAM, HENDE, DIG), en kam af fine nåle tegner rigtige fotos som bølgelinjer, og lamperne siger SANDT eller LØGN. Én tagning uden klip. Brugt i *Løgnedetektoren* (D1MA – I Know, 2026-12-30).

![](../../../stile/preview/loegnedetektoren.jpg)

## Det kan den

| Hvad | Sådan |
|---|---|
| **Rigtigt lys på en Blender-ting** | `st/maskine.py` bygger maskinen og renderer den én gang pr. lys: lampe, himmel, LØGN, SANDT, SPORT, COMFORT og et strejflys fra siden. `motor.py` lægger lysene sammen med de styrker, `LYS(t)` siger, og ganger dem på papiret. Så kan en lampe blinke uden en ny render |
| **Lyset ligger klar** | `plader/` er alle lysene i lille størrelse (4-5 MB). `python3 pak.py ud plader/ ROD/ud/`, så skal Blender slet ikke bruges |
| **En side pr. linje** | `@side(hvornår, rykkets varighed, hvor hurtigt papiret kryber, længde)` over en funktion, der tegner siden. Papiret rykker til næste side præcis på ordet |
| **Ord med blæk** | `raek(c, t, y, størrelse, [(ord, tid, farve)])`: ordet ligger blegt på papiret og får blæk fra venstre mod højre, når det bliver sunget. For brede linjer bliver gjort mindre af sig selv |
| **Fotos som nålespor** | `sving.py` + `spor_lav.py`: et foto bliver til 100 lodrette bølgelinjer, hvor mørkt er stort udsving. Tegnes i én farve med `spor(navn, farve)` |
| **Pennene** | `ham(t)`, `hende(t)`, `dig(t)` er x-værdier i px. Blækket er kurven bagud i tiden, så de kan tegne et hjerte, et øje eller gå amok. `LOEFT` er de tider, hvor pennen er løftet |
| **Rigtige ting på papiret** | `ting.py`: nøglekort (Holiday Inn), boardingpas (Norwegian), Tom Ford-label, brev fra SKAT, visitkort, polaroid, læbestiftkys, håndskrevet liste. `T.laeg(ting, x, y, bredde, vinkel, højde)` giver dem skygge |
| **Stempel** | `stempel(c, 'LØGN', x, y, st, vinkel, t, hvornår, farve)` |
| **Uden blæk** | relief-laget `T.R`: bogstaverne er trykket ned i papiret og ses kun i strejflyset. Brugt på *uden spor* |
| **Hul i papiret** | `HUL(...)`, `stjerner`, `prikbil`: lyset kommer bagfra gennem prikker. Brugt til stjernehimlen i loftet på en Rolls-Royce. `doer(...)` er en dør, man kan køre kameraet ind gennem |
| **Riv papiret af** | `@side(..., riv=(fra, til))`: siden bliver flået af på *get the f\*ck out my face* |

## I gang

1. `pip install skia-python opencv-python-headless numpy rembg onnxruntime`.
2. Lav en mappe (`ROD`) med alle filerne herfra. `python3 pak.py ud plader ud`. Papirets struktur ligger i `hent/t/` (ambientCG Paper004). Prøvet fra en tom mappe: samme billede som filmen.
3. Læg fotos i `../foto`, og ret `klip.py` (udklip) og `spor_lav.py` (nålespor), og kør dem.
4. Ordtider i `ord.json` ({linje: [[ord, sekund], …]}) med `ordtid.py`. Stemmens styrke med `lydkurve.py` (pennene ryster med den).
5. `python3 film.py stil s/ 40 400 900` er små prøvebilleder, `python3 film.py stor ud.png 40` er ét i fuld størrelse, og `python3 ark.py ark.jpg 6 0 50 100 …` er et kontaktark.
6. `python3 ordtjek.py` siger, om alle ord er med, og hvilke der står for kort. `python3 stribe.py ud.jpg 50 0` viser vandmærket gennem hele filmen.
7. `../vaerktoej/byg.sh film.py loegn 1642` og `../vaerktoej/lever.sh`. Ca. 1,2 s pr. billede pr. proces.

Ny maskine eller nye knapper: hent `wood_table_001` fra Poly Haven (`../hent.py`) til bordet, ret `st/maskine.py`, og kør `st/alle.sh` og `st/alle2.sh` (ca. 45 minutter på fire kerner). Teksten på knapperne og pennene står øverst i filen.

## Fælder

- **Pladerne tager længst tid.** De grove (halv størrelse) er nok, indtil filmen er færdig. Fine plader kun af maskinen og knapperne.
- **Skia-flader er i forhold til gennemsigtighed ganget på.** Læses de uden `alphaType=kPremul`, bliver blege ting lysere i stedet for mørkere (gitteret og de blege ord forsvandt).
- **Rykket må ikke æde ordet.** Første udgave havde 35 ord, der stod under 0,3 s, fordi papiret rykkede for tidligt. `ordtjek.py` fandt dem.
- **Hurtigt papir skal sløres i blækket, ikke i hele billedet.** Ellers bliver maskinen uskarp.
- **Lampen skal udjævnes**, ellers bliver blækket gråt i toppen og sort i bunden.
- **Gambling og bandeord** er ikke i maskinen, kun i teksten: skriv dem med stjerne.
- **Kameraet må ikke skubbe navneskiltet ind i vandmærket** (y 1445). Det skete på SPORT og COMFORT.
