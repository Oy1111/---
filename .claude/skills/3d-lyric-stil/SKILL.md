---
name: 3d-lyric-stil
description: "Brug det her skill, når brugeren siger '3D', '3D-stilen', 'i 3D', 'brug 3D skillet', eller nævner en af de gemte 3D-stile ved navn: Neonlys-film, Vaskekælderen, Andedammen, Bordet sejler, Piñataen, Gips & Guld, Modellervoks (ler), 3D-gården, Skakbrættet, Ægte 3D-gade, Fuld Tank. Her ligger alle 11 3D-stile med udseende, kode, opsætning, render-tid og fælder, fire færdige menneskefigurer og arbejdsgangen i Blender, three.js og numpy. Brug det sammen med lyrik-videos-dk. Brug det ALDRIG af dig selv: uden et ønske fra brugeren skal en video ikke ligne 3D."
---

# 3D-stilene

Svar altid på dansk. Reglerne i repoets `CLAUDE.md` og i skillet **lyrik-videos-dk** går forud (ægte mærker, danske penge, vandmærke, note, loop, slutkort, kun sangens lyd).

## 1. Hvornår

- **Kun når brugeren siger det** (brugeren 2026-12-24): *"Jeg føler lige nu du laver bare 3d hele tiden … for hver edit ny ide og ny stil"* og *"gem 3d stilen så hvis jeg vil bruge den så … skal jeg bare sige jeg vil bruge den"*. Lodtrækningen trækker aldrig 3D.
- Siger brugeren et navn ("brug Piñataen", "den med ænderne", "gipsstilen"): `python3 stile/vaelg_stil.py --brug "NAVN"`. Den finder kode, opskrift og preview.
- Siger brugeren bare "3D": vælg den af de 11, der passer til sangen og er længst væk fra de sidste seks videoer, eller byg en ny 3D-verden. Skriv valget i én sætning, og gå i gang.
- **Samme stil betyder ikke samme video.** Ny sang = ny idé fra sangen, nye scener og nye ting. Det, der bliver genbrugt, er materialet, lyset, skriften og overgangene.
- Enkelte ting i 3D (et logo, der drejer, en mønt, en seddel) er i orden i alle stile. De ligger i `lyrik-videos-dk/template/ting/`.

## 2. De 11 stile

Alle er **prøvet fra de gemte filer 24-12-2026** (opsat i en ren mappe og renderet til billeder). Mapperne ligger i repoets rod, medmindre andet står. Opskrifterne (§) ligger i `../lyrik-videos-dk/references/scene-opskrifter.md`, og previews i `../lyrik-videos-dk/stile/preview/`.

| Navn | Sådan ser den ud | God til | Kode og opskrift | Start | Hele filmen |
|---|---|---|---|---|---|
| **Neonlys-film** | fotorealistisk natgade i Blender: våde fliser, neonskilte, figurer, flammer, guldregn. Hver del af sangen har sin egen farve | savn, venskab, nat, historier med personer | `langt-vaek/`, §AK | `langt-vaek/opsaet.sh` (1 min) | 1-2 timer |
| **Gips & Guld** | hvid gipsby på et studiebord, næsten sorte lerfigurer med ansigter og stof, guld som eneste farve, ord i gips, der splintres | gade, sorg, ære, engelsk rap | skillet `gips-og-guld-lyric-stil` | `template/opsaet.sh MAPPE` (3 min) | flere timer: 12-45 s pr. billede, og kun hvert andet bliver renderet |
| **Vaskekælderen** | ægte maskine, tromle, trøjer på snor og elevator i en kælder om natten. Lys og farver kan ændres bagefter | hverdag, forandring, tid | `vender-i-morgen/`, §AL | `kode/opsaet.sh` (sekunder) | 7 min |
| **Andedammen** | en å i skoven om natten med lysende badeænder og ord malet med lys | drømmende, sjove tekster, freestyle | `chat-freestyle/`, §AO | `opsaet.sh` (1 min) | 11 min |
| **Bordet sejler** | et værtshusbord på havet oppefra, en lampe svinger, tingene glider, ordene er skåret i træet | druk, fest, vennegruppe | `mand-over-bord/`, §AT | `opsaet.sh` (1 min) | 11 min |
| **Piñataen** | alt er crepepapir på en snor i en malet gård og bliver slået i stykker på slaget | fest, sommer, latin, hurtige tekster med mange ting | `rica/`, §AU, pakken `lyrik-videos-dk/template/ting/pinata/` | `opsaet.sh` (1 min) | 7 min |
| **Modellervoks** | claymation på et lille bord: fingeraftryk, bløde former, rullede ler-bogstaver, 15 billeder i sekundet | sjove og barnlige tekster | `icekiid-cypher-ler/`, §AJ | ingen | `node render.mjs video index.html ud.mp4 --audio lyd.wav --workers 4` |
| **3D-gården** | boligblokke i skumring som en by i 3D, kameraet flyver, politilys, helikopter | gaden, blokken, drama | `lyrik-videos-dk/stile/arkiv/3d-gaarden/` (`PLAN.md`) | ingen | som Modellervoks, siden hedder `drama.html` |
| **Skakbrættet** | et skakparti på sort marmor under én spot. Hver linje er et træk | magt, fjender, ordspil | `lyrik-videos-dk/stile/arkiv/skakbraettet/` (`PLAN.md`) | ingen | som Modellervoks, siden hedder `binladen.html` |
| **Ægte 3D-gade** | nattegade med rapperens egen 3D-figur, der går mod kameraet, bil og sæt-stykker | rapperen i centrum | `branco-3d/` (Remotion og three.js) | `npm ci` | `./render_chunks.sh` |
| **Fuld Tank** | en tankstation om natten: tal der tæller, regninger, Lidl, rapperens foto i lyskassen | penge, biler, historier om hverdagen | `lyrik-videos-dk/template/aegte-3d/`, opskriften `lyrik-videos-dk/references/aegte-3d-historie.md` | ingen, men kør fra `template/` (skrifterne ligger ved siden af) | `node aegte-3d/render3d.mjs video . aegte-3d/index.html ud.mp4` |

## 3. Ny sang i en 3D-stil

1. **Idéen først**, som altid: én ting, ét sted eller en dobbeltbetydning fra titlen. Tegn de vigtigste 6-8 linjer op som billeder, før du åbner Blender.
2. Kopiér stilens mappe (uden mp4) til en ny mappe med sangens navn, og kør opsætningen. Behold motoren, skriv scenerne om.
3. Lyd og ordtider som i lyrik-videos-dk §1.
4. **Tre prøvebilleder i lille størrelse** med færdigt lys og tekst. Er de ikke gode, så ret lyset og udsnittet, før resten bygges.
5. Alle scener i lav opløsning på ét kontaktark, ret, og så den rigtige render i baggrunden (løsrevet, i bidder, med log).
6. Se hvert klip billede for billede, mål loop og ordtider, send, og gem stilen (lyrik-videos-dk §0c). Udseendet i `--gem` er `3d`.

## 4. Vælg den billigste motor, der kan bære idéen

| Motor | Brug den, når | Eksempel |
|---|---|---|
| **Udklip fra Blender, samlet i numpy/skia** (hver ting renderet én gang i flere lyslag) | tingene er få og skal flyttes og lyses om mange gange. Hele filmen kan så laves om på 10 minutter | Andedammen, Vaskekælderen, Løvblæseren |
| **Ét panorama fra Blender og resten i 2D** | stedet er fast, og kameraet drejer | Piñataen (`rica/gaard/gaard.py`) |
| **Hele scener i Blender** (Cycles på processoren, 4-6 prøver og støjfjerner) | personer, rigtige rum og lys, der skal bevæge sig | Neonlys-film, Gips & Guld |
| **three.js i browseren** | mange simple former, spil-agtigt udtryk, ingen ventetid | Fuld Tank, Ægte 3D-gade |
| **Tegnet perspektiv i canvas eller numpy** | plader, brikker, huse og borde med enkle former | Skakbrættet, 3D-gården, Bordet sejler |

## 5. Byggeklodser

- **Fire færdige figurer** i `figurer/` (`dreng1`, `dreng2`, `hero`, `ven`: MakeHuman, CC0, med rigtigt skelet). `langt-vaek/figurer/lib.py` stiller dem op: `C=Char('hero'); C.pose({...})`. Sæt `FIGURGLB` til mappen, hvis scriptet ligger et andet sted. Nye figurer laves med `langt-vaek/figurer/mk.py`. Lav aldrig en figur, der ligner en bestemt rigtig person, og giv den aldrig våben eller stoffer med en rigtig persons ansigt.
- **Tøj, ansigter og stof i ler:** `gips-og-guld-lyric-stil/template/` (`heads.py`, `dress.py`, `figs.py`).
- **Ting, teksturer og himmel** fra Poly Haven (CC0): mønster i `langt-vaek/hent_ph.py` og `vender-i-morgen/kode/hent.py`.
- **Flammer** som færdige billeder: `langt-vaek/faerdig/` (3 slags à 80 billeder), nye med `flammer/sim.py`.
- **Ægte logoer i 3D:** `lyrik-videos-dk/template/ting/maerker.py` (`drej`, `strik`, `neon`), og bilerne har mærket på. Sedler er altid bøjede eller i bevægelse (`seddel.py`).
- **Ord i 3D:** gips, der revner (`kw.py` i Gips & Guld), ler (`icekiid-cypher-ler/scenes.js`), skåret i træ (`mand-over-bord/kode/`), neonrør (`langt-vaek/3d/scene.py`).

## 6. Fælder, der har kostet tid

- **Render hver ting i hvidt lys, ét lag pr. lampe.** Farven kommer på bagefter. Ellers skal alt renderes om, når lyset skal ændres (Vaskekælderen).
- **Render kun hvert andet billede** af rolige scener, og lav mellembilledet ud fra dybde og kamera (`warp.py` i Gips & Guld, `camflow` i Neonlys-film). Optisk flow flænger gitre, vinduer og tekst.
- **Render i spring** (hver 16., så 8., 4., 2.), så hele filmen kan ses efter få minutter.
- Fire kerner: to eller tre Blender-processer ad gangen, aldrig fire oven i hinanden med andet arbejde.
- `transparent_max_bounces` på mindst 10 (32 med røg og glas), ellers bliver røg, hår og blade sorte.
- Pytter og blanke ting spejler lamperne: slå `visible_glossy` fra på dem.
- Læg partikler (regn, gnister, støv) på i det lineære billede før farverne, så de hører til i scenen.
- Tekst skal have et roligt felt øverst (y 0,08-0,30). Flyt kameraet, ikke teksten.
- Blender 5.3 ligger som Python-pakke: `pip install bpy`. Den slår ikke fejl af "CUEW initialization failed" i loggen, det betyder bare, at der ikke er et grafikkort.
- Sig først en render-tid, når 20 billeder er færdige og målt.

## 7. Når en ny 3D-stil er lavet

- Alt, der skal til for at bygge den igen, skal ligge i repoet: et `opsaet.sh`, der virker i en ren mappe, og færdige udklip som webp eller lette EXR-filer, så Blender ikke skal køre igen. Prøv det i en ren kopi.
- Ny række i tabellen her, i `stile/kartotek.json` (udseende `3d`) og i `stile/README.md`, og et preview.
