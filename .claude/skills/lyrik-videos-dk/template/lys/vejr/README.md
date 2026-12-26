# vejr/: hele København set oppefra, i sol, regn, flod, nat og gråvejr (Vejrudsigten, Solskin, §BJ)

Kameraet hænger over en model af byen med 148.771 rigtige huse, hver med sin egen højde. Solen har en rigtig stilling, så hvert hus kaster skygge, og havnen glimter. Ovenpå ligger skilte af emalje, fotograferede skyer, mønter, sedler og rapperen som papudklip, og alt skygger for det, der ligger under.

```bash
export ROD=/sti/til/arbejdsmappe SKILL=/sti/til/lyrik-videos-dk
python3 kort.py                                    # kortet fra de færdige masker i kbh/ -> $ROD/kort (30 sekunder)
python3 eksempel/hent.py                           # skyerne og saksen
python3 eksempel/lav.py hel.wav                    # loop.wav og ord.json
bash eksempel/ark.sh ark.jpg 8 1.0 17.9 51.2       # prøvebilleder på et ark, 1 sekund pr. billede på fire kerner
python3 eksempel/fart.py                           # hvor mange px billedet flytter sig, og hvor det rykker
bash ../vaerktoej/byg.sh $PWD/eksempel/film.py solskin 1694        # i baggrunden, ca. 10 minutter
bash ../vaerktoej/lever.sh solskin $PWD/eksempel/loop.wav ud.mp4 28.5   # 30 MB; 26 giver 47 MB, for husene er mange små detaljer
```

| Fil | Det, den gør |
|---|---|
| `kort.py` | byen: land, parker, veje, bane, vand, huse med højde, bydelenes navne og gadelys. `KAM`-enheder: 1 = 2,5 m. Midtbyen findes også i dobbelt størrelse. `kbh/` har maskerne (13 MB), så intet skal hentes |
| `hentosm.py` | henter en anden by fra OpenStreetMap |
| `tavle.py` | motoren. `sted(bredde, længde)` giver pladsen på kortet. `Kam(x, y, zoom, tip, rul)` er kameraet. `Sol(az, el, farve, styrke, amb, nat, sky, drift, vand, lamper, regn)` er vejret: `el` 4-12 = solopgang med lange skygger, `nat=1` tænder gaderne, `vand` 0-.45 lader byen gå under vand fra havnen og ud, `sky` er skyggen fra skyerne, `lamper` er fx blå blink. `by(kam, sol, t)` tegner byen i to lag (himmel og sol), 0,14 s |
| `tavle.py`: `Ting` og `laeg_ting` | en ting med farve, buler, blankhed og eget lys, som kan svæve (`z`), dreje (`rot`, `sx`, `sy`) og skygge. `skaerm=True`: tingen står foran kortet (rapperen, ugens vejr) |
| `eksempel/plader.py` | 25 færdige ting: rapperen som trykt papudklip med saksekant, 8 rigtige skyer klippet ud af himlen, solen (smil, solbriller, elefanthue), emaljeskilte, vejrskilte, dagskilte, 9°-flag der vifter, termometer, ur, koldfront, politibil, lyn, saks, barnetegning, pengeskab af voks, iPhone, mønter, sedler, fodspor, LIKE / FØLG / SKRIV |
| `eksempel/film.py` | rejsen: `KAM` (tid, sted, zoom), `V_` (vejret time for time), `scener` (det, der sker), `skyer`, `forrest`, `regn`, `straaler` |

**Regler, der holder det roligt**
- Byen er dæmpet (70 % farve), mørkere og uskarp væk fra midten. Så står tingen klart, selv om der er tusindvis af huse.
- Den øverste tredjedel ligger altid i skygge. Styrken regnes ud fra, hvor lyst billedet er (`k` i `ramme`), så creme skrift kan læses både i sol og om natten.
- Tingene falder ned og lander præcis på ordet (`saet(..., t0)`), og kameraet er fremme 0,1 s før.
- Kameraet flytter sig op til 86 px pr. billede mellem linjerne. Det kræver bevægelsesslør i kameraets retning (`tavl`), ellers flimrer husene.

**Kan genbruges til:** en jagt gennem byen, en bestemt bydel, strømsvigt, oversvømmelse, solopgang, "hele byen snakker", bus- og taxakort. Selve vejrudsigten må ikke bruges igen, uden at brugeren beder om det.
