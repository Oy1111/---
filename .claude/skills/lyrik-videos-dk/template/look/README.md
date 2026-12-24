# Flade udseender: otte stilarter uden 3D

Lavet, fordi brugeren skrev (2026-12-24): "Jeg føler lige nu, du laver bare 3D hele tiden … du skal lave forskellige typer nye idéer og stil ligesom de her." De otte er prøvet i ét klip på 20 sekunder af Rica, som brugeren har fået. **Brugeren kan sige navnet eller "flad stil 3"** ("brug Fotokopi"): `python3 stile/vaelg_stil.py --brug "Fotokopi"`. Lodtrækningen kan også trække dem.

**Flad er ikke stilen i sig selv** (brugeren 2026-12-24 kl. 09.48: "det er ikke den rigtige stil"). Bruger du en af dem, så giv den en lampe, skygger, korn og et rigtigt materiale fra `template/lys/`.

![](eksempel/otte.jpg)

| Nr. | Navn | Sådan ser det ud | Funktioner i `look.py` | Skal bruge | God til |
|---|---|---|---|---|---|
| 1 | **Blækfilm** | gammel film tegnet om til blæk på én stærk farve, 12 tegninger i sekundet | `rotoskop`, `trykt` | 2-3 sekunders film med ét ansigt eller én krop, klippet fri billede for billede | råb, panik, vrede, dans |
| 2 | **Dørspion** | næsten helt sort, og rapperen ses gennem et hul | `gennem(form='rund'/'noegle')`, `glasring`, `bankering` | ét pressefoto, klippet fri | besøg, politi, adresse, at blive holdt øje med |
| 3 | **Kæmpeprikker** | fotoet er kun prikker på én farve, og prikkerne skifter til det næste motiv | `moerke`, `prikker(k=…)` | 2-4 fotos med et stort ansigt, eller et logo | flere rappere på samme sang, opkald, bas |
| 4 | **Én farve** | hele skærmen har tingens egen farve, og der er ét kæmpe logo eller ord | `taeller`, `boble`, `fartstriber`, `straaler`, `maerker.logo` | et ægte logo eller én ting | brands, apps, fart |
| 5 | **Afgangstavle** | lufthavnens tavle klapper om og lander på ordet | `tavlelinje` | ingenting | byer, rejser, navne, tal, lister |
| 6 | **Telenovela** | farvefilm fra 1950'erne, ryk-zoom på ordet, titel som en serie og gule undertekster | `Klip`, `udsnit`, `spring`, `undertekst`, `farvefilm` | 3-10 filmklip | kærlighed, løgn, replikker, drama |
| 7 | **Fotokopi** | grov fotokopi på hvidt og neonpapir, tape, neontusch og maskinens lys | `kopi`, `kopilys`, `neonstreg`, `tape` | fotos, klippet fri | navne, plakater, fans, efterlysning |
| 8 | **Kontaktark** | fotografens film i strimler, en fedtstift vælger, og kameraet kører ind i billedet | `filmstribe`, `firkantom`, `rundtom`, `fedtstift` | mange billeder (også stills fra videoen selv) | valg, minder, slutning og loop |

## I gang

```python
import sys; sys.path.insert(0, '.claude/skills/lyrik-videos-dk/template/look')
from look import *                                       # også alt fra ../ting/faelles.py (P, rekt, tekst, blod, ud, fjeder ...)
q = saet(ind_('rapper_fri.png'), 540, 1150, 1.4, .5, .5) # billedet på plads: midten (.5, .5) af fotoet lander på (540, 1150)
a = tegn(farve('#ffd21a'), lambda c: (prikker(c, moerke(q), 31), ordrad(c, [('HUN', 1.2), ('RINGER', 1.4)], t, 420, 'smal', 380, '#141115')))
a = korn(a, t, .012, 15)                                 # RGB i 0-1, 1080 x 1920. Alt er rene funktioner af t
```

- **Se de otte uden materiale:** `python3 look.py ark.jpg` (bruger bilen, der ligger i skillet).
- **Eksemplet:** `eksempel/otte.py` har én funktion pr. stilart (`s1` til `s8`). Hent materialet med `python3 eksempel/materiale.py mappe`, og kør `MAT=mappe python3 eksempel/otte.py ark ark.jpg 0.5 3.3 6 8.5 12 13.5 17 19.2`.
- **Hele klippet:** `mkdir -p ud; seq 0 19 | TR=1 MAT=mappe xargs -P4 -I{} python3 eksempel/otte.py bid ud/b{}.mp4 {} 20` (ca. 90 sekunder i alt), saml bidderne med ffmpeg, og læg sangens første 20 sekunder på.
- Fotos af rapperen: `python3 stile/rapper.py "Navn" mappe --klip`. Gamle film: Internet Archive, se `FILM` og `S` i `moonlight/kode/hent.py`.

## Fra stilart til hel video

1. **Idéen først.** Stilarten er kun udseendet. Idéen kommer fra sangen (SKILL.md §0 trin 4), og scenerne i `otte.py` må ikke bare gentages.
2. **Bliv i udseendet hele videoen**, og lad overgangene ske med stilartens egne ting: hullet lukker, prikkerne skifter motiv, brikkerne klapper, lyset kører ned, fedtstiften ringer ind.
3. **Hold farven nede.** Målt med `look_tjek.py` (referencerne: farve 0,09, ro 0,42, kanter 0,075, kulører 1,5):

| | ro | farve | kanter | kulører | I en hel video |
|---|---|---|---|---|---|
| Blækfilm | 0,52 | **0,33** | 0,10 | 1,0 | den stærke farve på omkvædet eller hvert 3.-4. ord, ellers creme eller sort bund |
| Dørspion | 0,69 | 0,08 | 0,05 | 1,0 | klar, som den er |
| Kæmpeprikker | 0,48 | **0,43** | 0,08 | 1,1 | sorte prikker på creme det meste af tiden, farven i korte stød |
| Én farve | 0,77 | **0,54** | 0,03 | 1,5 | én ny farve pr. brand, og sort eller hvidt imellem |
| Afgangstavle | 0,56 | 0,04 | 0,04 | 0,8 | klar, som den er |
| Telenovela | **0,14** | 0,13 | 0,04 | **3,5** | film er urolig af sig selv: få klip, stort ansigt, mørk bund bag teksten |
| Fotokopi | 0,47 | **0,21** | 0,12 | 1,4 | hvidt og sort, og neonpapir kun på nøgleordet |
| Kontaktark | 0,27 | 0,17 | 0,10 | 4,8 | sort-hvide billeder, og kun fedtstiften i farve (her var alle otte farver med) |

## Fælder

- **Teksten hører til i øverste tredjedel, og ansigtet nedenunder.** Første udgave havde ord hen over øjnene. Sæt fotoet, så øjnene er på y 950-1250.
- **Blækfilm:** 12 tegninger i sekundet (`i = int(t*12)`). Zoom på maskerne, ikke på det færdige billede, så stregen bliver ved med at være skarp.
- **Dørspion:** farv kun ansigtet i de to mørkeste toner, ellers ligner en lys næse en klovnenæse. Døren skal tegnes frem, ikke være der på én gang.
- **Kæmpeprikker:** 26-34 px mellem prikkerne (eksemplet bruger 31). Er de mindre, ligner det bare et foto. Er de større, kan man ikke se, hvem det er. Bølger (`k`) må højst gøre prikkerne 25 % større.
- **Afgangstavle:** `t0` er tiden, hvor det FØRSTE bogstav står. Resten kommer 0,022 s efter hinanden, så lange ord skal starte lidt før. Brikkerne klapper kun gennem A-Å. Tal og accenter (Á) lander rigtigt, men kommer ikke forbi undervejs.
- **Telenovela:** lad udsnittet følge personen (`lin(.70, .645, …)`), ellers går de ud af billedet, når man zoomer.
- **Fotokopi:** lyset skal køre hen over den forrige scene, så papiret kommer frem bag det. Et ark, der bare ligger der, står stille efter et sekund: giv det et lille ryk på hvert slag.
- **Kontaktark:** rød fedtstift kan ikke ses på et rødt billede. Brug hvid. Navnene under billederne skal med i højden, ellers bliver de skåret.
- **`from look import *` tager ikke `_xy` med.** Skriv `from look import _xy`, når en scene skal bruge den.
- **`np.roll` giver striber i kanten**, når billedet ryster. Brug `ryk(a, dx, dy)`.

## Regler for fotos

Rapperen må vises som prikker, kopi, blæk eller flade farver, men ansigt, krop og handling ændres ikke realistisk, og våben og stoffer kommer aldrig i hånden på dem. Fotos, film og sang bliver i videoens arbejdsmappe og ikke i repoet. Kilderne står i `assets/KREDITERING.md`.
