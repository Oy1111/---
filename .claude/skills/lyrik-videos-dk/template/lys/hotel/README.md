# hotel/ : en hotelfacade, hvor hvert vindue er en billedprik

Ét hus om natten med 64 x 100 vinduer. **På ordet tænder, slukker eller trækker vinduerne for**, og så er facaden det, der bliver sunget: rapperens ansigt, en motorvej, en sol, en jordklode, en øl. Tæt på er hvert vindue et rigtigt værelse med rigtige folk, gardiner og saalbænk. Kameraet flyver mellem gaden, taget og ét enkelt vindue uden et klip. Brugt i *Hotelfacaden* (Kundo – Shen Mao, 2026-12-29).

![](../../../stile/preview/hotelfacaden.jpg)

## Det kan den

| Hvad | Sådan |
|---|---|
| **Huset** | `HO = Hotel(plader, fotos, fri, rum, folk, lobby)`, `S = HO.tom(t)` er en almindelig aften, `L = HO.tag(S, Kam(cx, cv, D, pitch, roll))` er billedet. `u` = vindue fra venstre (0-64), `v` = etage fra taget (0-100, gaden er 102), `D` = afstand i vinduer: 2 er ét vindue, 11 er gaden, 80 er hele huset |
| **Et vindue** | `S.E` lysets farve, `S.O` gardinet (0 for, 1 åbent), `S.B` persiennen, `S.K` hvilket værelse, `S.P` og `S.Pd` hvem der står i det og hvor |
| **Et billede over hele huset** | `over(S, maske, farve 100x64x3, …)` i `film.py`. Masken er en bølge (`boelge(t, t0, varighed, orden)`), så vinduerne skifter ét for ét fra et punkt, nedefra eller tilfældigt |
| **Rapperen i vinduerne** | `eksempel/portraet.py`: `net(foto, fri, x0, y0, bredde, …)`. Ansigtet skal fylde mindst 40 vinduer i bredden |
| **Banner** | `banner(L, k, t)`: et stort trykt foto ruller ned ad facaden med stang, folder og blafren |
| **Lys på muren** | `HO.punkt(S, u, v, z, farve, st)` rammer karme og saalbænke fra den rigtige side (meteor, billygter, gadelygte), `HO.lampe` lyser på gaden |
| **Skiltene** | SHEN MAO på taget, HOTEL med pærer ned ad siden, gadelygter: `st/skilte.py`. Nyt navn: ret teksten i `tag` |
| **Himlen** | `himmel('nat' / 'dag' / 'skumring')`, `himmel_mix` og `stjerner` |
| **Ting i luften** | `HO.foran(L, kam, billede, u, v, b, z, vink=, skygge=)`: tv, stol, gondol med vinduespudser, meteor, sko, sedler, konfetti. De kaster skygge på huset |
| **Gaden** | våd asfalt, der spejler lobbyen, bilerne og vinduerne |
| **Bogstaver og tal** | `bogst('LIKE', kolonne, række)`: prikskrift med ét vindue pr. prik |

## I gang

1. `apt-get install -y libegl1 libgles2 libgl1`, `pip install skia-python opencv-python-headless scipy soundfile numba bpy`.
2. `ROD=ARBEJDSMAPPE bash eksempel/hent.sh` henter fotos, klipper folk fri og laver skiltene. En anden rapper: `VIDEO=youtube-id`, og ret udsnittene i `eksempel/net.py`.
3. `eksempel/lav.py` er udsnit, loop og ordtider. `eksempel/tekst.py` er linjerne.
4. Prøver: `ROD=… ../vaerktoej/ark.sh eksempel/film.py ark.jpg 10 6 21 36 …` (60 billeder på under to minutter).
5. Filmen: `ROD=… ../vaerktoej/byg.sh eksempel/film.py shen 1695`, derefter `lever.sh`.

`STED` i `film.py` er kameraets holdepunkter (fra, til, sted ved start, sted ved slut). Mellem to af dem flyver det selv, og `HO.roert` giver bevægelsesuskarphed.

## Fælder

- **Et ansigt i 64 x 100 vinduer kan kun kendes, når det er beskåret tæt.** Hænder foran munden og en hue med brille blev til et kranie. Så blev det billede til et trykt banner i stedet.
- **Lys på facaden æder gaden.** Den skal ligge to etager under stuen (`G = 102`), ellers ligner asfalten sand.
- **Alt uden for huset skal klippes ved taget.** Månen lå først foran vinduerne.
- **HOTEL-skiltet står i vindue 59-63.** Ord i vinduerne skal slutte før 58.
- **Mange tændte værelser bag ting, der falder, giver rod.** Dæmp vinduerne 60 %, så er tingen det lyseste.
- **Look-tjekket kalder facaden "for flad" og "for mange kanter"**, fordi vinduesrækkerne tæller som streger. Brug øjnene: gadebilledet, portrættet og banneret er dem, der skal ligne film.
- **numba-kernen tager otte sekunder første gang.** Kør ét billede, før fire processer starter.
