# Volkan – Bimmer Eller Benza · Indlæser

**Lavet og sendt 2026-12-25.** 55,2 sekunder (92 slag = 23 takter ved 100 BPM), 1080x1920, 30 billeder i sekundet, looper.

![](../.claude/skills/lyrik-videos-dk/stile/preview/indlaeser.jpg)

**Idéen:** *Og vi venter*. Hele videoen er en bilannonce på en skærm i mørket, og billedet loader ulideligt langsomt. For hvert omkvæd bliver klodserne finere, til man endelig ser, om det er en bimmer eller en Benza. Så er den solgt.

Linje for linje, hvad der blev rettet, og reglerne for stilen: skillets `references/scene-opskrifter.md` §BC. Motoren til nye videoer: skillets `template/lys/skaerm/`.

| Fil | Hvad |
|---|---|
| `kode/film.py` | kameraets vej, teksten, lighteren, røgen og render |
| `kode/side.py` | annoncen, fotoet i klodser, alle vinduerne, musen, SOLGT og LIKE/FØLG/SKRIV |
| `kode/skaerm.py` | motoren: rigtige LCD-pixels, glas, dybde og bevægelsessløring |
| `kode/data.py` | kortet over Vestre (OpenStreetMap), huset og de parkerede biler |
| `kode/foto.py` | BMW og Mercedes i en rigtig p-kælder |
| `kode/proeve.py`, `ark3.sh`, `proevebilleder.jpg` | de tre første prøvebilleder |
| `lyd/lav.py`, `lyd/ord.json` | klip og loop af sangen, og de 181 ord med tid |

```bash
export ROD=/en/tom/arbejdsmappe TRAADE=1
pip install opencv-python-headless skia-python scipy soundfile numba
L=.claude/skills/lyrik-videos-dk/template/lys
python3 $L/hent.py $ROD/hent hdri:parking_garage hdri:stuttgart_suburbs acg:Fingerprints001
curl -o $ROD/vestre.osm 'https://api.openstreetmap.org/api/0.6/map?bbox=12.5215,55.6575,12.5370,55.6675'
cd bimmer-eller-benza/kode && python3 foto.py && python3 data.py
../../$L/vaerktoej/byg.sh film.py indl 1656                                  # 5 minutter med fire processer
../../$L/vaerktoej/lever.sh indl $PWD/../lyd/loop.wav $ROD/ud.mp4 22          # loop.wav laves af lyd/lav.py ud fra mp3'en
```

Sangen, videoen og `loop.wav` ligger ikke i repoet. Klippet begynder 14,59 s inde i mp3'en. Kortet er © OpenStreetMaps bidragydere. BMW- og Mercedes-mærkerne tilhører BMW og Mercedes-Benz.
