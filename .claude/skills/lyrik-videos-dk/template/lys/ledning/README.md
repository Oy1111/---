# ledning/ : ét kabel, der tegner alt

Et langt, hvidt høretelefonkabel ligger på rigtigt denim, set lige oppefra. **På ordet strammer kablet sig til det, der bliver sunget**, og så slapper det af igen. Kameraet følger ledningen hele vejen uden et eneste klip. Brugt i *Ledningen* (Finn Askew – Music All Over Her Body, 2026-12-29).

![](../../../stile/preview/ledningen.jpg)

## Det kan den

| Hvad | Sådan |
|---|---|
| **Kablet** | `G.kabel(P, z=0, r=12.5, emi=0)`: en rund ledning med glans, kontaktskygge og kryds over og under sig selv. `z` løfter den op over en ting, `emi` får den til at gløde (kan være ét tal pr. punkt, så lyset løber igennem den) |
| **Slap til stram** | `morf(slap(P), P, k)`: samme længde ledning, der går fra rodet til figur. `k` med `fjed` giver et lille efterslag |
| **Færdige figurer** (`figurer.py`) | pære med glødetråd, flamme, højttalerspiral, L og R, hjerte, g-nøgle, basnøgle, knude, svamp, håndspejl med narrehat, løve, hus med røg, bil, guitar. Alle begynder i venstre side og slutter i højre, så de kan sættes efter hinanden. `python3 figurer.py ark.png` viser dem |
| **Broderi** | `satin(polygon, vinkel, afstand, farve)` fylder en flade med tråd, og `sting(P)` er jeansstikninger. `G.traade(T, p=k)` syer dem frem |
| **Film syet med tråd** | `billedbroderi(L, M, x, y, sk, palet)`: hvert billede af en film bliver til satinsting i fem farver. Rækkerne er låst til stoffet, så det er mønstret, der danser, og ikke trådene |
| **Film bleget ned i stoffet** | `G.bleg(gråt billede, x, y, b)`: som et blegemiddeltryk, hvor vævet stadig ses |
| **Diskokugle** (`disko.py`) | `Kugle(x, y, r, vinkel)` med ægte spejlinger i hver flise: `.skygge(G)`, `.tegn(kam)` til `G.efter` og `.pletter(kam)` til `G.spot` (lyspletterne kører hen over tøjet) |
| **Ting oven på eller under kablet** | `G.saet('ipod', x, y, sk, under=False)`. Nye ting: `ipod`, `prop_l`, `prop_r`, `jack`, `paere`, `ring_a`, `ring_b`, `knap`, `nitte`. De ligger også i `template/ting/oppefra` |
| **Stoffet i takt** | `G.boelge(x, y, R)`: en bule i stoffet, der løber ud fra bassen. `G.soem(P)`: en rigtig søm med fold |
| **Levende skærm** | iPod'en har en sort skærm (`SKAERM` i `st/ting_l.py`), og `film.py` tegner Now Playing eller menuen på den |

## I gang

1. `pip install numba opencv-python-headless skia-python soundfile onnxruntime scipy` (og `bpy`, hvis tingene skal laves om).
2. `ROD=ARBEJDSMAPPE bash eksempel/hent.sh` henter denim, danseren og laver tingene.
3. `python3 eksempel/lyd.py sang.wav $ROD/lyd.wav`, og ret ord og tider i `eksempel/tekst.py`.
4. Prøver: `ROD=… SK=.5 bash ../vaerktoej/ark.sh eksempel/film.py ark.jpg 12 40 90 140 …` (48 billeder på 18 sekunder). `SK=.5` er halv opløsning.
5. Filmen: `ROD=… SK=1 bash ../vaerktoej/byg.sh eksempel/film.py ledningen 1672`, og derefter `lever.sh`.

Nyt sted i filmen: en figur i `figurer.py`, en funktion `kN` (kablet) og `sN` (tingene) i `film.py`, en linje i `TR` (hvornår kameraet kører, og hvordan) og et lys i `lysk`.

## Loopet

Verden gentager sig, når den samlede rejse er et helt antal gange `FOLD` (6604). Kameraet kører hele tiden videre samme vej, og det sidste sted *er* det første. Alt, der bevæger sig af sig selv (danser, disko, vind), har en periode, der går op i 1672 billeder.

## Fælder

- **Denim er mørkere og finere, end man tror.** Det første stof var lyst og groft og lignede sækkelærred. Mørk indigo og en lille flise ser ud som bukser, og så er vævet dæmpet (`kontrast=.74`), fordi teksten ellers flimrer.
- **Kryds:** kablet skal have en rigtig rækkefølge over og under. To halvdele, der ligger hver sin side af en ting, giver en synlig, skarp kant dér, hvor de mødes. Læg skiftet bag tingen.
- **Glas i seks lys bliver til mælk.** Pæren er tegnet med `glaspaere()`: kun kanter og genskin, og det bag den kan ses.
- **Hvide ting brænder ud** under samme lampe som mørkt denim. iPod'en står med en ton på .30.
- **Naboerne stikker ind.** Der er 1814 enheder mellem stederne, men en sko og et par propper er store. Tegn dem først, når kameraet er på vej.
- **Et omrids fra en film må ikke udjævnes over tid.** Så bliver armen tynd og forkert, når hun bevæger den hurtigt. Udjævn kun langs omridset.
- **`look_tjek.py` siger "for lidt ro"**, fordi denim er vævet. Se selv efter.
