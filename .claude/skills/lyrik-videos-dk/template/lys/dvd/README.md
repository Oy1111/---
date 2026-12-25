# dvd/: rigtige filmklip, og en DVD-afspiller, der gør det, linjen siger (Pauseskærmen, Undervuderet, §BE)

Hver linje er et nyt, rigtigt filmklip eller foto, farvet om fra mørk navy til creme. Afspilleren spiller linjen: NÆSTE, FORTSÆT, SPROG, LYDSTYRKE, LYSSTYRKE, ZOOM, ×8, "Handling ikke mulig", REC, VAR-TJEK, kapitelvalg og stjerner. Det ægte DVD-logo hopper hele vejen og rammer hjørnet lige før loopet.

```bash
export ROD=/sti/til/arbejdsmappe                                  # her ligger kl/ fo/ pl/ ord.json rvm.onnx sang.mp3
python3 hent.py eksempel/kilder.json $ROD                         # klip og fotos (ca. 1 GB, ligger ikke i repoet)
cd $ROD && python3 .../dvd/udsnit.py && python3 .../dvd/maske.py spot spejl cowboy    # de brugte sekunder som billeder i 9:16, og personens omrids
python3 .../dvd/fri.py ged bane haette dj pokal                   # fotos klippet fri (stile/rapper.py)
python3 .../dvd/t.py ark.jpg 10 190 40 118 236 720                # prøveark i fire processer, fejl vises pr. billede
bash ../vaerktoej/byg.sh .../dvd/eksempel/film.py pause 1639      # hele filmen, 4-6 minutter
```

`rvm.onnx` (personer klippet fri i film): `https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx`, 15 MB, ca. 8 billeder i sekundet pr. kerne.

| I `dvd.py` | |
|---|---|
| `kl(navn, sek, cx, cy, z)`, `fo(navn, ...)` | et klip eller et foto fyldt ud til 1080 x 1920. `maske=True` giver personens omrids med |
| `hoej(I, m, skala, x, y0)` | rykker billedet ned, så hovedet er under teksten. Baggrunden fortsætter selv opad, sløret |
| `grad(I, sort, hvid, gam, bevar)` | navy til creme. `bevar` = hvor meget af det gule og røde, der får lov at blive |
| `logoplads(v)`, `logo(c, v)` | logoet, der hopper: 22 ture på tværs og 12 op og ned på 132 slag. Begge tal skal være lige, så looper det. Skubbet på .055 gør hjørnet midtvejs til "lige ved og næsten" |
| `osd`, `ot`, `ikon`, `lydbjaelke`, `stjerner`, `forbudt`, `menu`, `rude`, `under` | alt det, en DVD-afspiller kan vise |
| `spol`, `blokke`, `mosaik`, `skub`, `sluk` | overgange: spolestriber, ridset skive, klodser, næste kapitel, tv'et slukkes |

I `film.py`: `fr([rækker], slut, bag)` tager selv de næste ord. Nøgleordet står bagved personen, de små ord foran. Det sidste ord bliver rykket højst 0,2 s frem, så det altid kan ses i mindst 0,34 s.
