# Fotokopien (bygget direkte efter brugerens reference R7, Top Boy-videoen)

- `kopi.py`: kopimaskinen. Alt på `K.c` (gråt) bliver til rasterprikker, og alt på `K.o` (farve) ligger ovenpå: laps, tusch, gul tape. `billede = K.faerdig(t, n)`.
- `eksempel/node.py`: hele Node – Pull Up (28,8 s, 16 scener). `eksempel/node_ord.json` er ordtiderne.
- Prøvebilleder, render og levering: `../vaerktoej/`.

**Målt i referencen:** varmt gråt papir (194,189,186 øverst til 229,226,223 på midten) med folder, prikker og en revet sort kant til højre og for neden; raster i 45 grader med 8,6 px mellem prikkerne; hård kontrast (sort 21,20,20); person klippet ud med 13-15 px hvid saksekant foran en væg af lamper; fotoet fylder y 470-1260 med tape i hjørnerne, eller hele siden under en revet papirkant ved y 186; Anton på hvide, sorte og neongule laps (80-110 px, nøgleordet op til 265 px); løsesumsbogstaver til enkelte ord; ordet er sløret og halvt gennemsigtigt i 2-3 billeder; overgange: papiret glider ind, siden rives over, kopimaskinens lysbånd kører ned; slutkortet er samme opstilling som åbningen.

**Det, der gør det:** 7 forskellige rigtige billeder af rapperen, og ellers tegnede ting, der får samme raster. Én farve (neongul) og kun på laps, pile og enkelte streger.

**Fælder:** ansigtet må ikke gemmes bag lapperne: læg dem under eller over hovedet. Et foto, der er skåret af forneden, skal gå over i sort (`ned()`), ellers ses kanten. Mørke billeder skal have `gamma` under 1, før de bliver til raster. Rystelsen må højst være 8 px, ellers ses sidens kant.
