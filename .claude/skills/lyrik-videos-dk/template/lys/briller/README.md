# briller/: en rigtig guldbrille, og verden er kun skarp gennem glasset (Pilotbriller, Pilot, §BF)

Alt i billedet er sløret og ligger i røg. I midten svæver én pilotbrille i guld, og kun gennem de to glas er verden skarp. Hver linje er et *par*: to vinduer, to hjul, to sko, to papegøjer. Brillen er regnet ud i 3D med rigtigt genskin (én ting i videoen, ikke en 3D-film). Resten er rigtige klip, fotos og ting.

```bash
export ROD=/sti/til/arbejdsmappe                        # kl/ fo/ rap/ link/ k/ + lydfilen
python3 ../dvd/hent.py eksempel/kilder.json $ROD         # 17 klip fra Mixkit og 10 fotos fra StockSnap
bash eksempel/klip.sh                                    # de brugte sekunder som billeder i k/
python3 ../../../stile/rapper.py "Benny Jamz" $ROD/rap --link LINK ; python3 ../../../stile/link.py LINK $ROD/link
python3 eksempel/lav.py $ROD/hel.wav $ROD/loop.wav       # udsnit + eksempel/ord.json (tiderne pr. ord)
python3 eksempel/hjul.py                                 # hjulet klippet ud af Mercedes-billedet og rettet op
python3 stoevle.py 18                                    # den ene Blender-ting (pip install bpy; rubber_boots fra Poly Haven i m/)
LYS_ROD=$ROD python3 eksempel/tekst.py                                # melder ord, der står fremme for kort
bash ../vaerktoej/ark.sh eksempel/film.py ark.jpg 8 60 142 590 1080     # prøvebilleder
bash ../vaerktoej/byg.sh eksempel/film.py pilot 1656     # hele filmen, 8-12 minutter i baggrunden
bash ../vaerktoej/lever.sh pilot $ROD/loop.wav ud.mp4
```

| I `briller.py` | |
|---|---|
| `saet(I, skarp, P, t, tone, sol, S, dug, tone2)` | sætter brillen ind i billedet `I`. `skarp` er samme verden uden sløring. Glasset forstørrer lidt, spreder farverne i kanten og får genskin og fingeraftryk |
| `P = dict(x, y, s, yaw, pitch, roll)` | `s` = pixels pr. mm. 7,6 fylder bredden, 13-15 er ét glas |
| `GROEN ROSA KLAR ROED`, `tone2` | glassets farve. To forskellige glas går også an |
| `dug` | 0-1: glasset dugger til |

| I `verden.py` | |
|---|---|
| `klip(navn, sek)`, `foto_('r/…' 'l/…' 'f/…')` | klip, rapperens billeder, linkets billeder og frie fotos, alt i lineært lys |
| `lay(I, cx, cy, skala, px, py)` | læg punktet (px, py) i billedet på (cx, cy) på skærmen, så det rammer midten af et glas |
| `to(A, B)` | to forskellige verdener, én bag hvert glas |
| `sloer(I, r)` | rigtig skiveformet uskarphed, så lyspunkter bliver til runde pletter |
| `roeg_lag`, `tynd` | tyk og tynd røg fra rigtige klip |

I `eksempel/film.py`: `SPOR` er brillens bevægelse gennem hele filmen, `SC` er de 32 verdener. Overgange: `fokus` (glasset mister fokus og finder det igen), `foer` (glassene ser næste linje, før resten af billedet følger med), `whip` og `blink`.
Hver verden giver et skarpt billede og `dict(moerk, roeg, tone, tone2, dug, bag, foran_fn …)`.
