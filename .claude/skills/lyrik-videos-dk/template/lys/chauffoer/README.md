# chauffoer/: en bil, der kører sig selv (Uden chauffør, Shooter Gang – Hverdagsting, §BV)

Lavet 2026-12-31. Hele videoen er set fra bagsædet af en Mercedes-AMG om natten, og der sidder ingen bag rattet. Billederne er AI-plader med grønne ruder, spejle og skærme, og bag dem ligger AI-klip af byen og klip fra rapperens egne musikvideoer. Lyset er taget fra referencen *Oke*: næsten sort, magenta fra venstre, guld fra højre, og det slår på hvert slag. Teksten står rent på det mørke loft.

```bash
export ROD=/sti/til/arbejdsmappe                           # pl/ pl2/ npl/ v/ vf/ mv/ kommer til at ligge her (ligger ikke i repoet)
D=.claude/skills/lyrik-videos-dk/template/lys/chauffoer
cp $D/eksempel/{ord.json,bi.png} $ROD/; cp FOTO_AF_KABINEN $ROD/pl/amg.png
sed "s#ROD/#$ROD/#g" $D/eksempel/plader.json > $ROD/plader.json; sed "s#ROD/#$ROD/#g" $D/eksempel/klip.json > $ROD/klip.json
python3 stile/ai_billede.py $ROD/plader.json $ROD/pl            # pladerne. 25-30 minutter i baggrunden
# eller tag dem, der ligger færdige i chauffoer/plader/ (gem dem som png i $ROD/pl). Kabinen fra fotoet skal altid laves selv
# ref: amg768.png = fotoet i 768x768, amg_rat.png = udsnittet omkring rattet, nat_rat.png = amg_nat skåret til x 0-480, y 540-920 og sat op til 768x608
python3 $D/plader.py $ROD/pl $ROD/pl2                      # dobbelt så store
ROD=$ROD python3 $D/amg.py                                 # kabinen i lag: ruder ud, rattet fri, den ægte stjerne på
python3 stile/ai_video.py $ROD/klip.json $ROD/v     # AI-klippene, og så ffmpeg -i v/x.mp4 vf/x/%04d.jpg
ROD=$ROD python3 $D/eksempel/film.py stor $ROD/p_ 6 80     # prøvebilleder
ROD=$ROD bash $D/../vaerktoej/byg.sh $D/eksempel/film.py navn 1702
```

| I `motor.py` | |
|---|---|
| `plade(n)` | pladen med det grønne skåret væk og det grønne skær taget af resten. Ligger der en færdig i `npl/`, bruges den |
| `matr(n, s, fx, fy, rot, tx, ty)`, `vis(n, M)`, `pt(M, x, y)` | kameraet på en plade: tæt på, skævt, i bevægelse. Alle mål er i pladens egne 768 x 1344 |
| `laeg(billede, x, y, b, …)` og `klip(n, t)` | en video eller et foto bag ruden. Et klip, der er for kort, løber baglæns tilbage uden hop |
| `skaerm(I, n, M, w, h, tegn)` | et skærmbillede tegnet i skia og lagt i den grønne skærm med rigtigt perspektiv |
| `lys(I, t, v, h, k, styrke, slag, lampe)` | lyset: farve fra venstre og højre, slaget, og en gadelygte, der glider hen over loftet hvert andet slag |
| `traet(...)`, `fald(...)`, `smaa(...)`, `trae_tex(farve, linjer, lille)` | duftetræet med eget tryk: falder ned i elastik præcis på ordet, svinger og drejer. `smaa` er dem, der allerede hænger i spejlet |

| I `eksempel/film.py` | |
|---|---|
| `kabine(t, bag, …, sving, skaerm_, lk)` | kabinen med rattet som eget lag, stemningslyset i instrumentbrættet, rapperen i bakspejlet og byen bag ruden |
| `forrude`, `siderude`, `spejl` | de tre andre pladser i bilen med en video bag |
| `visker`, `sedler_rude`, `persienne`, `fake`, `dug`, `nik`, `sidespejl`, `blitzfoto`, `bi`, `bokeh` | hændelserne: viskeren gør ruden skarp, tusindlapper på ruden, persiennen klapper i, neon på ruden, skrift i duggen, nikkehunden, fjender i sidespejlet, fartkameraet, humlen på spejlet, byens lys ude af fokus |
| `ny_chauffoer(t, t0)` med `ny.py` | et foto-ægte menneske bag rattet: billede af AI, rigtig optagelse af gaden bag ruden, den ægte stjerne på rattet, og hoved, skuldre og hænder, der bevæger sig (`references/ai-video.md` §3c) |
| `WHIP`, `ZOOM`, `BLINK` | overgangene: kameraet drejer hovedet, går tæt på, eller lyset slår |

**Et rigtigt foto bliver til en plade med lag** (`amg.py`): 1) foto → AI med `ref`: "the same car interior at night in a tall vertical picture"; 2) udsnit af rattet → AI: "remove the steering wheel, keep everything else identical"; 3) ruder og rat tegnes op som polygoner efter et gitter på billedet; 4) mærket tages fra det rigtige foto. Det samme kan gøres med en butik, et værelse, et tog eller et fly.
