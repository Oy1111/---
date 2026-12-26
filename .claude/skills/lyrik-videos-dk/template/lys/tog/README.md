# tog/: et nattog i ét stræk, hvor hvert vindue er et rigtigt filmklip (Ekstratoget, Ekstra, §BI)

Kameraet kører langs siden af et tog om natten. Der er ingen klip. Vognene er malet stål, messing og glas med rigtigt lys, og bag ruderne ligger filmklip med ægte dybde. Toget er en ring: efter den sidste vogn kommer den første, og derfor looper filmen af sig selv.

```bash
export ROD=/sti/til/arbejdsmappe
python3 eksempel/hent.py                                     # klip, fotos og materialer (roligt tempo, ca. 8 minutter)
python3 eksempel/fr.py eksempel/fr.txt                       # klippene som enkeltbilleder, 1 minut
python3 eksempel/lav.py $ROD/hel.wav                         # loop.wav og ord.json (tiderne pr. ord)
printf '%s\n' venner sove oejne spise doer fragt mund snak designer by alt spejl signal nat damer ur slut | xargs -P4 -n1 python3 eksempel/vogne.py     # vognene, 2 minutter
python3 eksempel/film.py stills $ROD/st 1.2 12.2 42.3 49.5   # prøvebilleder, 1 sekund stykket
python3 eksempel/ark.py ark.jpg "$ROD/st/s_*.png" 4
bash ../vaerktoej/byg.sh $PWD/eksempel/film.py ekstra 1600   # hele filmen i baggrunden
bash ../vaerktoej/lever.sh ekstra $PWD/eksempel/loop.wav ud.mp4 27
```

| Fil | Det, den gør |
|---|---|
| `tog.py` | motoren. `Byg(L)` bygger en vogn som plader (farve, buler, blankhed, metal, huller): `mal`, `mat` (ægte materiale), `rude` (vindue med ramme), `krop`, `understel`. `Kam` er et rigtigt kamera med drejning og hældning. `togside` lægger lyset på: gadelamper, der kører forbi, lys fra vinduerne og himlen. `film_i` lægger et klip på et plan bag ruden, `plan` lægger en tegning hvor som helst i rummet |
| `scene.py` | alt omkring toget: himmel, by og buske i hver sin fart, tunnel, jord med sne og grus, skinne, snefald i rummet, gardiner, bordlampe, rullegardin, genskin i ruden og lysende tavler (`lystavle`) |
| `eksempel/vogne.py` | de 17 vogne til denne sang: salon, dobbeltdækker, øjne, skydedøre, containere, køreplan, stationsure |
| `eksempel/film.py` | rejsen: farten, kameraets nøgler (`N_` = tid, vogn, plads, størrelse, tagkantens højde), hvad der er i hvert vindue (`VIN`), og render |
| `eksempel/ting.py` | det, der sker: rullegardin, porte, skydedøre, sedler der blæser ud, rejsekortstander, signaler, stationsskilt, målebånd og ringen om månen |

**Sådan får et vindue liv.** `VIN[vogn][vindue]` er en liste af `(tændes, klip, fra, farvning, valg)`. Med `ved=(tid i sangen, tid i klippet)` rammer en hændelse i klippet ordet: øjet åbner på *ah*, proppen springer på *li'*. Vælg udsnittet med `fokus` og `zoom`.

**Regler, der holder det roligt**
- Kameraet kører langsomt, mens der synges, og flytter sig hurtigt (0,4 s) mellem linjerne. Farten giver selv sløringen.
- Tagkanten ligger ved y 650 eller lavere, når teksten har to rækker, så bogstaverne står på himlen.
- Ét ord pr. linje er gult som lampen. Alt andet i skriften er creme.
- Klip med stærke farver er fine, fordi hvert vindue er lille. Er vinduet hele skærmen (dørene), så vælg et roligt klip.
- Toget skal stå stille mindst to gange. Ellers mærker man ikke, at det kører.

**Kan genbruges til:** bus, S-tog, metro, fly, husfacade, reklamesøjler, spisebiler, en gade med butiksruder. Selve idéen med toget må ikke bruges igen, uden at brugeren beder om det.
