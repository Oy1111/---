# nordvaeg/: en kæmpe dunjakke er et bjerg, og lynlåsen er liften (Nordvæggen, Kundo, Lamin – North Face, §CE)

Lavet 2027-01-01. *The North Face* betyder nordvæggen. Hele filmen er **én bestigning uden klip** op ad en sort dunjakke: folderne er bjergkamme, sneen lægger sig dér, hvor den ville ligge, og to mand står på lynlåsens slæde og kører op gennem sangen. Når teksten siger *koldt*, sner den til. Når den siger *varmt*, smelter det hele.

![](oversigt.jpg)

## Hvorfor det ligner en rigtig jakke

Jakken er **ikke tegnet og ikke et foto**. Den er syet i kode: to stykker stof, der bliver pustet op mellem sømmene (`stof.py`, rigtig stofsimulering), og folderne kommer af sig selv. Derefter er den et højdekort, som to lamper rammer: én kold oppe fra venstre og én varm fra højre. Alt andet (sne, smeltevand, skygger, højdekurver, film på stoffet) læser det samme højdekort, og derfor sidder det fast.

| Fil | Hvad den gør |
|---|---|
| `stof.py` | pudestoffet. `tryk` .05 er dunjakke, .15 er en ballon |
| `jakke.py` | krop, ærmer og krave → `gem/A0..A3`, `B0..B3` (23 s) |
| `bag.py` | sømsting og det broderede, ægte logo → `C0..C3` |
| `motor.py` | `jakke(kam, lamper, ys, sne, plet, vaad, farve, farve2, bryd, skaerm, skyggelag, blaes, rum)` → lys i et billede, ca. 1 s |
| `klods.py` | `Fig` (en figur eller en ting på stoffet), skygge, kantlys, snekappe, snefald, damp, himmel, fremkaldelse og korn |
| `tinglav.py` · `smaa.py` · `efter.py` | skilte, sedler, ur, kort og stempel · klip figurerne fri · ægte logo på figurerne, bid af isen, PRADA over butikken |
| `start.py` | hele filmen: kamera, lift, 30 scener, tekst |

## Knapperne i `jakke()`

- **`ys`**: lynlåsens højde. Alt over den er åbent, og tænderne følger selv med.
- **`sne`** (-.05 = bar, .4 = sne i folderne, .93 = sne på hver pude) og **`plet`** (et lag oveni): læg et ord i `plet` med plus, og det er **skrevet af sne**. Læg det med minus, og det er **trykket ned i sneen** som et stempel (`skriv()` i `start.py`).
- **`vaad`** 0-1: smeltevand, der glinser og løber.
- **`farve2` + `bryd`**: en ny farve på stoffet, der breder sig i en bølge. `bryd` er, hvor langt den er nået.
- **`skaerm`**: en film kastet op på jakken (`projekt()`), så den følger folderne. **Skru lamperne ned til 10-12 %, og læg `plet` +.45 under**, ellers drukner ansigtet.
- **`blaes`** 0-1: vinden får stoffet til at løbe i bølger.

## Kør den

```
cp -r nordvaeg ARBEJDE && cd ARBEJDE          # gem/ fylder 1,7 GB og må ikke ligge i repoet
python3 jakke.py && python3 bag.py && python3 smaa.py --ny && python3 tinglav.py && python3 efter.py
python3 start.py stil st/ 0 515 705 1000      # små prøvebilleder (STOR=1 giver fuld størrelse)
ROD=$PWD ../vaerktoej/byg.sh start.py navn 1665                       # hele filmen, ca. 11 minutter på 4 kerner
```
Ligger skillet et andet sted end i `/home/user/---`, så sæt `SKILL=/sti/til/lyrik-videos-dk` først.

Sangen (`sang.wav`) og klippene fra musikvideoen (`mv/bord`, `mv/baenk`, `mv/sko`, billeder i 960x720) ligger ikke i repoet. Hent dem igen med `stile/musikvideo.py`. Uden `mv/` skal de tre linjer med `projekt(...)` slås fra.

**AI-billeder:** slæden, de to i jakker, klatrerne, kvinden, teltet, isen, stemplet, hytten og butikken er lavet med `stile/ai_billede.py` (`figurer/plan.json`). De er ting og opdigtede mennesker uden ansigt, **aldrig rapperne**. Logoer, sedler og tekst er de ægte.

## Fælder

- **Forskudte tal:** linjens ord tælles fra 0. Tjek alle `w(linje, ord)` mod `ord.json` med en løkke, før du bygger videre.
- **En ting, der venter på sit ord, skal væk, ikke bare ligge lavt.** `paa_vej()` giver -9 før tiden.
- **Hovederne skal være under teksten.** Tre rækker tekst går ned til y 810, så kameraet skal stå højere end man tror. Flyt `cy`, ikke teksten.
- **Mørkt tøj på grøn bund** bliver ædt af grøn-nøglen. Brug `rembg` til alt med mennesker, træ og glas (`PERS` i `smaa.py`).
- **Skyggen på jakkens bagside** viste lampens trin som en trappe. `blodskygge()` gør den blød.
- **Alt, der svajer, skal nå et helt antal sving på filmens længde** (`round(f*TOT)/TOT`). Snefnuggene hoppede 50 px til siden i loopet, før det blev rettet. Mål skridtet hen over samlingen mod et almindeligt slag.
- **Søgefelt og slutskilte holder sig over y 1360**, så vandmærket står frit. Tjek med `vaerktoej/stribe.py` **før** renderen.
- **Look-tjekket siger "for lidt ro"** (0,05 mod 0,42): stof og sne fylder hele billedet. Det er accepteret her, fordi bunden er én ting. Farven blev taget ned fra 0,19 til 0,15 i `fremkald()`.

## Til en ny sang

Motoren kan være **alt, der er syet og pustet op**: en sovepose, en dyne, et betræk i en bil, en boksehandske, en sofa i læder (sæt `ru` ned). Skift udskæringen i `jakke.py`, logoet i `bag.py` og vejret. Bjerget, liften og nordvæggen hører til North Face.
