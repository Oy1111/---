# Opslag: papir på en mur, i ét kamera (Opslaget, "Quando Rondo – ABG", §AX)

`papir.py` lægger rigtigt papir i rigtigt lys: hvert ark er et net, der kan bøje, blafre, vende sig, krølles og kaste skygge på muren og på arkene under sig. Ca. 0,06 s pr. ark, ca. 0,3 s pr. billede i 1080x1920.

```python
import sys; sys.path.insert(0, '.claude/skills/lyrik-videos-dk/template/lys/opslag')
from papir import *
V = Vaeg('blue_painted_planks', 1., moerk=.3)              # et materiale fra ambientCG/Poly Haven, se lys/README.md
T = ark_tex(960, 828, lambda c: ..., toner=None)           # tryk: c er et skia-lærred, toner er en maske (fx look.kopi(foto))
s = Scene(V, ekstra=(540, 1200, 600, 900))                 # den flytbare lampe: x, y, højde, rækkevidde
s.ark(T, net(800, 690, 540, 960, -1.2, blafre(t, .8, 0)))
I = fremkald(s.lys(ekstra=(2., 2., 2.)), 1., eks=1.18, vig=.85)
```

| Byggeklods | Hvad den gør |
|---|---|
| `ark_tex` | papir med tryk, toner, slid, kant og huller |
| `net` + `blafre` | arkets form og vinden |
| `smaek` / `flyv` | kommer på muren / blæser væk |
| `kroel` | krølles til en kugle |
| `Scene.gruppe` | flere ark i samme lag, så skyggerne passer |
| `Scene.relief` | en ting med form (gaven) |
| `Scene.glod` | ild, pærer, mundingslys |
| `lygter` + `lys(kegle=)` | billygter, der fejer over muren |

I `abg/film.py` ligger det færdige, som kan bruges igen: `strimler` (riv-strimler med tidspunkt pr. strimmel), `s_gade` (papir, der brænder), `s_mange` (muren klistres til og blæses ren), `briller`/`hat` (tusch på et foto), `s_mor` (håndskrift i takt), `s_gave`, `talark` (tæller), `s_kort` (kort med nål).

**Løkken:** alt, der blafrer, bruger tid minus filmens længde i de sidste sekunder, så sidste billede går over i det første. Tidspunkter for hændelser er i sangtid. Hold de to adskilt.

**Genbrug:** motoren må bruges igen, idéen ikke. Papir på en mur med 17 strimler er taget.
