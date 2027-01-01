# dashcam/: rigtige veje om natten, set gennem en forrude (Dashcam'et, Liv$til, §CH)

Lavet 2027-01-01. Et dashcam har kørt den samme tur hvert år siden 2006. **Filmen af vejen er ægte**, alt på vejen er sat ind i meter, og kun det røde har farve.

![](oversigt.jpg)

## Filerne

| Fil | Hvad den gør |
|---|---|
| `plan.py` | tiden (`T0`, `BEAT`, `b(k)`), de 16 scener (`SC`), årene, og hvilket klip hver scene bruger: tidskort, forsvindingspunkt, højde, lys, spejl og farver (`FILM`) |
| `forb.py` | gør klippene klar: skærer, så forsvindingspunktet ligger i (540, 1090), gør dem sort-hvide med coverets røde, trækker himmel og vej videre, hvor klippet slutter, og fjerner klippets egen visker (`uden_visker`) |
| `kerne.py` | motoren: `plade()` (et skilt i meter med sporing), `stang()`, `visker()`, hjelmen med spejling og stjerne, dråber, teksten (`Blok`) og `hud()` (dato, ur og fart) |
| `ting.py` | tingene på vejen: `portal`, `byskilt`, `forbud`, `lystavle`, `dinfart`, `reklame`, og `Klaebet`, en seddel, der klasker på ruden, sidder og blafrer, og bliver tørret af |
| `film.py` | scenerne `sA` til `sP`, det på ruden (plet, telefon, ballon, spørgeskema), kilometertælleren, lastbilen, SD-kortet, teksten (`TB`) og alle skift |
| `stjerne.py` + `stjerne/` | stjernen på hjelmen: 12 billeder fra Blender, hvor gadelygterne løber hen over kromen |
| `klovne/` + `ai_plan.json` | de tre opdigtede klovne, klippet fri, og prompterne til dem |
| `lyd.py` | udsnittet med usynligt loop |
| `ordtjek.py` | **kør den hver gang:** sammenligner alle ord i videoen med sangteksten og finder linjer, der forsvinder for hurtigt |
| `glimt.py` | måler den færdige film: antal billeder, glimt pr. sekund (grænsen er 3) og loopet |
| `strimler.py`, `stil.sh` | gennemsyn: en færdig film som strimler, eller udvalgte billeder på ét ark |
| `pex2.py`, `klipark.py`, `rulle.py`, `vp.py` | hent klip fra Pexels efter nummer, se dem på et ark, og find forsvindingspunktet |

## Genbrug hver for sig

- **En ny sang på vejen:** find 8-12 klip set lige forfra gennem en rude (søg *pov driving night*), læs forsvindingspunktet med `vp.py`, og skriv dem i `plan.FILM`. Så passer alle skilte uden mere arbejde. Kører de i venstre side, så sæt spejl til 1, men kun når der ikke er tekst i klippet.
- **Et nyt skilt:** tegn det fladt i `ting.py`, og stil det med `plade(L, skilt, x, højde, afstand, bredde, højde)` i meter. 2,45 m oppe og 2-3 m til siden ser rigtigt ud.
- **Noget på ruden:** `Klaebet` til papir og sedler, og det samme princip som pletten til alt vådt. Viskeren tager det med, når den går forbi.
- **Andre årstal eller klokkeslæt:** `plan.AAR` og `kerne.ur()`.

## Kør den

Læg filerne her i `$ROD/kode`. I `$ROD` skal der også være `film/raa/` (klippene), `lyd/sang.wav`, og til reklameskiltet `rap/<navn>/foto-01.jpg` og `link/cover_uden_kant.jpg`.

```
export ROD=/en/mappe LYRIK=/sti/til/lyrik-videos-dk/template
python3 kode/pex2.py film/raa tunG=35147217 hw356=35677223 bw1=40712350 bw2=40631491 sne301=30157068 sne153=15317963 \
        miami=15270404 taage366=36637655 tunB=10816903 tunF=29256505 mork183=18359332
for s in A B C D; do python3 kode/forb.py $s & done; wait        # fire ad gangen. --ny laver dem om
sh kode/stil.sh ark.jpg 8 30 150 300 800                         # udvalgte billeder på ét ark
python3 kode/lyd.py && python3 kode/ordtjek.py
sh kode/render.sh                                                # hele filmen, 5-6 minutter med fire kerner
```

Pressefotos, cover, klip og sangen ligger ikke her.
