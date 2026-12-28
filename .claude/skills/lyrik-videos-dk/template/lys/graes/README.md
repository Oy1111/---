# graes/ : en rigtig plæne, set lige oppefra

Hvert strå er lavet i Blender én gang. Derefter er alt numpy: man kan **farve, male, trampe, vande og lyse** på plænen strå for strå, cirka ét sekund pr. billede. Brugt i *Plænen* (TopGunn – Kongens Have, 2026-12-28).

![](../../../stile/preview/plaenen.jpg)

## Det kan den

| Hvad | Sådan |
|---|---|
| **Et foto gror frem i græsset** (som Ackroyd & Harveys græsportrætter: gult og grønt græs i stedet for sort og hvidt) | `F.tone = portraet('foto', x, y, b, u=udsnit)[0]`: 0 = mørkegrønt, .25 = plænen, 1 = visne strå |
| **Stribemaling**: tekst, cirkler, stiplede linjer, kasser | `F.creme = tegn(lambda c: ...)`, og rød spray i `F.roed` |
| **Trådt ned**: fodspor med mønster, aftryk af en ting | `F.ned_a` (stråene ligger mod øverst til højre) og `F.ned_b` (mod nederst til venstre). Sålen i den ene og rillerne i den anden giver et rigtigt aftryk |
| **Opkørt jord**: hjulspor | `F.jord` |
| **Skygger**: en person uden for billedet, skyer, en cykel | `F.skyg = tegn(lambda c: c.drawPath(skyggesti(mand(), x, y, hoejde, retning), pen(.88, slor=3.5)))` |
| **Ting i græsset**: telefon, papir, blomst, bold | `Ting(rgba, x, y, bredde, rot, z=hoejde)`: får solens skygge, og stråene stikker op om kanten |
| **Lamper** (pærer, forlygte, ildfluer) | `F.lamper = [(x, y, radius, farve, styrke)]` |
| **Døgnet**: dag, eftermiddag, gylden, skumring, blå, nat, morgen | `sol(t, [(sekund, 'dag'), (sekund, 'gylden'), ...])` |
| **Overgange, der hører til i en park** | i `eksempel/film.py`: `vind` (en bølge gennem græsset), `vand` (sprederen), `toerke` (plænen visner), `sky`, `klip` (slået i baner), `koer` (kameraet kører videre over plænen, som ikke har nogen ende) |

## I gang

1. `pip install bpy opencv-python-headless skia-python OpenEXR`
2. `python3 pak_ud.py ARBEJDSMAPPE` lægger de tre færdige plader (op, a, b) i `ARBEJDSMAPPE/m/`. Der skal ikke renderes noget. Vil du have en ny plæne: `eksempel/plader.sh` (cirka 13 minutter på 4 kerner) og `eksempel/pak.py`.
3. Kopiér `plaen.py` og filerne i `eksempel/` til arbejdsmappen, og skift scenerne i `scener.py`, linjerne i `tekst.py` og ordtiderne i `ord.json`.
   Fotoene ligger ved siden af arbejdsmappen: `klip/` (`NAVN.jpg` og `NAVN_a.png`, lavet med `klip_fri.py`), `link/` (fra `stile/link.py`), `rap/` (fra `stile/rapper.py`) og `hent/` (Danmarks omrids `ne.json` og fodbolden). Kilderne står i `assets/KREDITERING.md`. Bolden: `ting3d.py MAPPE/plade/bold 12 420`.
4. Prøvebilleder, render og levering: `../vaerktoej/ark.sh`, `byg.sh` og `lever.sh` (1662 billeder).

## Fælder

- **Fotoet skal være stort.** Et strå er cirka 60 px langt. Et ansigt på 400 px bliver til grød, et på 620 px kan genkendes på et splitsekund. Klip personen fri, og stræk lyset (3 % til 93 %).
- **Mal på billedpunktet, ikke på roden.** Følger malingen strået helt til roden (`.30` og op), bliver små bogstaver flossede. `.13` giver en kant af strå, der stadig kan læses. Fotos: `.30`. Aftryk: `.42`.
- **Mørkt græs bag teksten.** Hvide bogstaver på gult græs drukner. `billede_L` gør græsset mørkere i en blød rand om bogstaverne.
- **Å fylder.** Ringen i Anton går .38 af skriftstørrelsen op over de andre bogstaver. `Blok` giver selv plads.
- **Ting kastede skygge på sig selv** og blev grå. Lyset på tingene skal regnes, *før* tingenes egne skygger lægges på (`vh0`).
- **To bogstavrækker på samme plads:** den gamle linje skal være væk, før den nye bliver sunget. `tekst.py` flytter selv tiden, så der er mindst 0,05 s luft, og hvert ord står mindst 0,28 s.
- `skia.Path` kan ikke bruges som nøgle i `lru_cache`. En bue på 360 grader eller mere bliver til en lille stump, så brug 359.
- `look_tjek.py` siger altid "for mange detaljer" om græs. Det er materialet. Dæmp i stedet farven (`maet=.91`) og stråenes kontrast (`udsnit`).
- **I loopet:** den første scene skal begynde at komme ind, *før* den sidste er slut (`felt` trækker `T_ALT` fra), så billede 0 er rent.
- **Store, lyse ting må ikke falde ned fra kameraet.** Et ark papir gør hele skærmen hvid i ét billede. Lad det glide ind fra kanten (`s_liste`). Mørke eller små ting må gerne falde (`lagt`).
- **En kommentar midt i en linje med flere sætninger sletter resten af linjen.** Kør ét billede fra hver scene, før en bid bliver renderet.
- **Kun den del, der er rettet, skal renderes om:** `film.py del a b ud.mp4` på de berørte billeder, resten klippes til med `trim`, og det hele samles med `concat`.
