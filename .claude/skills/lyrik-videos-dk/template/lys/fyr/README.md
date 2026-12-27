# fyr/: fyrværkeri i mørke over våd asfalt og vand (Batteriet, Stjerneskud, §BL)

Alt er sort, og kun skuddene giver lys. Hver gnist har rigtig fart, luftmodstand og tyngde, og hvert skud lyser de rigtige fotos op i sin egen farve: blokken, bilen, flasken, havnen. Jorden er våd asfalt eller vand og spejler det hele. Batteriet er den eneste ting fra Blender.

```bash
export ROD=/sti/til/arbejdsmappe SKILL=/sti/til/lyrik-videos-dk
python3 eksempel/hent.py                                   # fotos (StockSnap, NASA), asfalt og pap -> $ROD/foto, $ROD/mat, og fire udklip
python3 eksempel/etiket.py && bash eksempel/bl.sh          # trykket på batteriet og renderingen i Blender, ca. 6 minutter -> $ROD/bl
python3 eksempel/lav.py hel.wav                            # loop.wav og ord.json
python3 eksempel/alle.py                                   # prøver alle 21 steder og skriver fejl, NaN og tid
bash ../vaerktoej/ark.sh $PWD/eksempel/film.py ark.jpg 10 24 45 86 100     # prøvebilleder på et ark
bash ../vaerktoej/byg.sh $PWD/eksempel/film.py stjerne 1623                # i baggrunden, ca. 7 minutter
bash ../vaerktoej/lever.sh stjerne $PWD/eksempel/loop.wav ud.mp4 28.5
```

`bl.sh` og `batteri.py` kræver `pip install bpy OpenEXR`. Uden Blender virker alt andet, bare uden kassen.

| Det | Sådan |
|---|---|
| Kameraet | `k = Kam(x, y, z, hor, F)`: y = højde, z = hvor langt inde, `hor` = horisontens plads på skærmen. 1 enhed = batteriets bredde. `k.p(X, Y, Z)` giver pixels |
| Bombe | `skal(t0, sted, radius, farve, farve2, n, slags='kugle'/'pil'/'palme'…)` |
| En figur af gnister | `form(t0, sted, punkter('?' eller en skia.Path), radius, farve)`. Læg `fyldt(sti)` oveni, når den skal kunne genkendes på et kvart sekund: kun omridset er for tyndt |
| Komet, fontæne | `spor(t0, t1, bane, farve)` og `spring(t0, t1, sted, retning, spredning, fart, farve)` |
| Billedet | `B = Billede(k, t, lysene(L, t)); B.himmel('nat'); B.gnister(P); B.jord('asfalt' eller 'vand'); B.ting(plade, x, z, bredde); B.ud()` |
| Lyset på en ting | `E=B.e(X, Y, Z)` er skuddenes lys på det sted. Gang det ned (`* .42 + .12`), ellers brænder tingen ud |
| Vand | `B.ring(x, z, t0)` laver ringe, og genskinnet er rigtige spejlbilleder. **Et 👎 på himlen bliver derfor til et 👍 i vandet, helt af sig selv** |
| Ting af rigtige fotos | `Plade`, `foto(...)`, og 24 færdige i `eksempel/ting.py`: Mercedes der bliver Baileys-farvet, Baileys-flaske, irsk kaffe, kølerstjerne, evighedskalender, skib, hæk, DHL-pakke, raket, fareskilte, kinesisk advarsel, Netto-skilt, iPhone, stak sedler, blok |
| Røgen som klip | `billedet` i `film.py`: røgen fra ét skud lukker billedet og åbner sig ind til næste sted, .34 s |

**Regler, der holder det flot**
- **Skriften bestemmer lyset.** `ramme` måler den øverste tredjedel i hvert billede og sænker den, så creme skrift altid kan læses, også midt i et brag.
- Kernen i en bombe må højst være 9 gange så stærk som gnisterne. Ved 14 blev den til en hvid kugle.
- Fotos får kun .3-.5 af skuddenes lys. Farven på tingen (Baileys) skal kunne ses, også på slaget.
- Figurer skal ligge under teksten (midten på y 850-1080) og over horisonten.
- Én farve: rød. Creme hører til Baileys, blåt til politiet, og der er ikke guld i himlen.
- Klip et foto af en hæk eller et tag med et ujævnt omrids, og skær 5 px ind i det, ellers står der en lys kant.

**Kan genbruges til:** stadion, koncert, lyn, bål, havn om natten, en by der bliver oplyst i glimt. Selve fyrværkeribatteriet må ikke bruges igen, uden at brugeren beder om det.
