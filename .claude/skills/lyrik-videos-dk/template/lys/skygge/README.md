# Skygger på en solbeskinnet væg

Motoren til **Skyggehånden** (Benny Jamz, Gilli, Kesi – Hajde, 2026-12-24). Den bygger videre på `../lys.py`: rigtig væg, rigtig sol, korn og ren skrift. Her kommer hænder, hoveder, palmeblade og sollys gennem vinduer, persienner og vand til, og så rigtige ting, som skyggerne kan røre ved. Alt på billedet kan bruges i andre stile, også uden hænder. Opskriften scene for scene er §AW i `references/scene-opskrifter.md`.

![](oversigt.jpg)

## I gang

```bash
cd .claude/skills/lyrik-videos-dk
python3 template/lys/hent.py mappe/hent tex:white_stucco                    # væggen, kun første gang
LYS_ROD=mappe python3 template/lys/skygge/start.py ud.png 1.2               # to hænder i sollys med tekst. Kopiér den, og byg videre
```

| Trin | Kode | Det gør den |
|---|---|---|
| Væggen | `S,A = vaeg('white_stucco', 1.6)` | S er det, solen giver. A er det, himlen giver inde i skyggen. Andre: `painted_plaster_wall`, `beige_wall_001`, `white_planks_clean`, `white_plaster_02`, og færdige `fliser(4)` og `mursten()` |
| Solen | `V = vindue_()*palme(t, blade)` | hvor solen når frem (0-1). Gang lagene sammen: `persienne`, `loevlys`, `vandlys`, `tremmer`, `kirkerude`, `disko`, eller tegn dit eget med `gobo(tegn, blødhed)` |
| Hånden | `V *= skygge([han(PEG, x, y, 640, 0, 0, -38)])` | `han` eller `hun` = (stilling, x, y, længde, rx, ry, rz, spejlet). Fingrene er skarpe og armen blød, som i virkeligheden |
| Bevægelsen | `nogle(t, [(0., han(…)), (.6, han(…))])` | glider mellem to hele håndstillinger. `bland(a, b, k)` blander kun fingrene |
| Hovedet | `q,T = hoved('hun', 'ponytail01', x, y, 440, 90)` og `V *= flade_skygge(q, T, 3.2)` | profil. 90 kigger mod højre, -90 mod venstre. Hår: `short01`-`short04` til ham; `ponytail01`, `braid01`, `bob01`, `bob02`, `afro01`, `long01` til hende (`hun2` og `hun3` har nogle af dem og andre ansigter) |
| Tingen | `F,a = kontakt(0); paa_mur(S, A, V, F, a, x, y, 15.)` | tingen får murens sol og kaster selv skygge. Kopiér S, A og V først |
| Lyset | `L = lyset(S, A, V, MORGEN)` | MORGEN, DAG, VARM, GYLDEN, SOLNED eller NAT, og `bl(DAG, SOLNED, k)` glider imellem dem |
| Ordene | `tekst(L, stak(165, dict(ord=[…], st=170, til=2.), …), t)` | sort maling på væggen: ordet kommer som en uskarp skygge og bliver skarpt på ordtiden. `f={'HÅND': ACC}` giver farven |
| Skiftet | `gaa('persienne', A, B, k, t)` | 20 overgange, der alle sker i lyset: persienne, vand, haand, sky, nedefra, taend, iris, moerkt, doer, blade, papir, buer, voks, blink, ramme, fej, palme m.fl. |

- **Stillingerne** står i `stil.py`. En finger er fire tal i grader: (spredt, knoled, midterled, yderled). `p(pege, lang, ring, lille, t=tommel, led=(håndled op/ned, til siden))`.
- **`start.py`** er den korteste hele scene. **`hajde/`** er hele filmen (21 scener og tidslinjen) som eksempel. Den kræver `hajde/`-mappen i repoet (sangens ordtider) og `hajde/opsaet.sh`.
- **`python3 oversigt.py ud.jpg`** tegner arket igen, når der er kommet nyt til.
- **Hastighed:** 0,4-0,7 s pr. billede pr. kerne. 55 sekunder renderer på 4½ minut.

## Sådan ligner det sol og ikke en tegning

1. **Skyggen er ikke sort.** Den har himlens farve. Derfor regnes væggen i to lag (S og A), og `lyset` lægger dem sammen.
2. **Skarp ved fingrene, blød ved armen.** En skygge, der er lige skarp hele vejen, ligner en papfigur.
3. **Lad noget røre sig, som ingen har bedt om:** palmebladene vugger, også når hænderne står stille.
4. **Teksten er malet på væggen** (den ganges på), så skygger og lys går hen over bogstaverne. Om natten er bogstaverne lys i stedet.
5. **Én rigtig ting pr. scene**, og skyggen rører ved den på ordet: trykker på kontakten, får uret på, bliver brændt.
6. **Overgangen er vejret eller en hånd:** en sky, en dør, et palmeblad, en persienne. Så føles 21 scener som ét sted.

## Rettet undervejs (gør det rigtigt fra starten)

- **En hånd skal kunne læses på omrisset alene.** Vis den fra siden, når den skal gribe, tale eller gå, og forfra, når den peger. Prøv altid stillingen på `oversigt`-måden, før scenen bygges.
- **Rigtige hænder dækker hinanden.** Hjerte, kys og pinky promise virker først, når der er et hul med lys i midten. `hul(V)` finder hullet, så det kan fyldes med farve.
- **Hoveder over 440 px dækker teksten**, og næsen bliver skåret af kanten.
- **Ordet lige før et skift skal have luft.** Mål det: tid fra ordet til linjen går væk eller skiftet begynder. Under 0,25 s er for lidt. Tre linjer blev delt for tidligt i første udgave, så "mødt", "hen" og "mig" kun stod i 0,05-0,1 s. Løsningen er at lade hele linjen blive stående.
- **En hånd, der fejer billedet væk, skal feje fra venstre mod højre**, så det sidste ord er det sidste, der forsvinder.
- **En ru mur støjer.** Store sten og 60 % sløret struktur, ellers ser man muren og ikke hånden.
- **To ting på samme sted lige efter hinanden** (knappen og sedlen) skal have 0,2 s tom væg imellem.
- **Hvide kasser og beslag** er usynlige på en hvid væg. Giv dem skygge (`hoejde` 12-18) eller en mørk kant.

Hænder og hoveder er taget ud af figurerne i `3d-lyric-stil/figurer/` (MakeHuman, CC0). Kun omrisset bliver brugt. `data/krone.npz` er ét stillbillede fra Blender med gennemsigtig baggrund.
