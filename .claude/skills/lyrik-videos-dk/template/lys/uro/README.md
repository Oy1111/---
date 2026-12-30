# uro/ : ét ur i ægte metal, med rapperen på skiven og hjertet inde i værket

Hele videoen er ét ur på urmagerens bord. **Skiven er rapperen, og de to visere er DIG og MIG.** Alt, hvad linjen siger, gør viserne: de mødes, skilles, falder, støder sammen. Så går en låge op på brystet, kameraet kører ned gennem hullet, og resten foregår mellem tandhjulene. Brugt i *Uroen* (Noah Carter – Vis dit hjerte, 2026-12-30).

![](../../../stile/preview/uroen.jpg)

## Det kan den

| Hvad | Sådan |
|---|---|
| **Rigtigt metal** | `motor.py` lægger dele i lag med højde, normaler og børsteretning og lyser dem bagefter: lamper, spejlet softboks, skygger, dybdesløring. Ikke Blender og ikke et 3D-program. Ca. 0,8 s pr. billede i 1080 x 1920 |
| **Dele** | `smed.py` laver dem én gang på fem sekunder: skive med foto, kasse, visere, emaljeskilte, tandhjul (`hjul(navn, radius, tænder, …)`), broer med striber og gravering (`bro(navn, form, …)`), skruer, rubiner, medaljon med foto, klokke, viserinstrument, talruller, uro med spiralfjeder og hjerte. Mål: skiven har radius 470 |
| **Tegn en del** | `R.tegn('navn', x, y, drejning, højde, skygge, sx, sy, al, slor, blur, maske)` |
| **Kameraet** | på skiven er det listen `SK` i `film.py`: (hvornår, varighed, udsnit, udsnit lige før det næste). Nede i værket er det listen `Q`. Skala 1 = hele uret, 2-4 = nærbillede |
| **Viserne** | `mig(t)` og `dig(t)` er bare en liste af vinkler med kurver: `'f'` fjeder, `'p'` pendul, der falder, `'b'` blødt, `'i'` smæk |
| **Delt skærm** | `delt(t)`: to kameraer fra det samme sted, som glider fra hinanden med en guldkant imellem |
| **Spole tilbage** | `spol(t)`: viserne kører baglæns og fejer et ældre foto frem på skiven, og tælleren går op |
| **Tælleren** | `tidstal()`: tre ruller, der drejer som et kilometertal |
| **Glasset** | `glasset()`: genskin, revner fra et slag og et fingeraftryk, der fordamper |

## I gang

1. `apt-get install -y libegl1 libgles2 libgl1`, `pip install skia-python opencv-python-headless scipy soundfile numba`.
2. `ROD=mappe`, og læg fotos i `ROD/foto`. `python3 klip_fri.py ROD/foto` klipper rapperen fri. Månen og jorden er `moon.jpg` og `earth_daymap.jpg` (Solar System Scope, 2k). Læderet er `fabric_leather_02` fra Poly Haven (`../hent.py`).
3. `python3 smed.py alle`, derefter `python3 film.py stor ud.png 760`.
4. `python3 lyd.py sang.wav klip.wav` og `python3 tjek_ord.py` (sangens linjer står i `linjer.txt`).
5. `../vaerktoej/byg.sh film.py uro 1637` og `../vaerktoej/lever.sh`.

En ny sang: skift fotoet i `ALT['skive']` (fotoets næsetip skal ca. ligge 190 over midten), teksterne på skilte og broer i `smed.py`, og skriv `mig`, `dig`, `SK` og `tekst.py` om.

## Fælder

- **Ét udsnit bliver kedeligt.** Første udgave viste hele uret i 27 sekunder, og alle linjer lignede hinanden. Hver linje har nu sit eget udsnit: ansigt, åbning, fingeraftryk, hjerte.
- **Slibningen (perlage) i bundpladen skal være svag.** Skarp slibning flimrer og tager øjet fra det, linjen handler om.
- **Blåt metal, guld og rødt er for mange farver.** Mætning 0,80, og den kolde lampe er næsten grå. Rødt er kun DIG, hjertet og de ord, der gør ondt.
- **Skilte bag tekst:** regn ud, hvor viserens skilt lander i nærbilledet (y = midt + (y_mål - y_kamera) · skala), og drej viseren væk, hvis det er over y 700.
- **Vandmærket (y 1445) lå midt i ruden med månen.** Urets midte ligger derfor ved y 1286.
- **Alt, der svajer, skal gå op i loopet:** `O` = én omgang på hele filmen, og svajet er 2 til 6 gange `O`.
- **En kommentar sat ind midt på en linje slugte hele fotoet i medaljonen.** Kommentarer altid til sidst.
