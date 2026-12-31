# taendstik/: tændstikker, ild og røg i rigtigt lys (Tændstikkerne, Benny Jamz – Vi varme, §BX)

Lavet 2026-12-31. To tændstikker er parret: **hver for sig er de bare træ, og når hovederne rører hinanden, er de varme.** Han er blå med guldbriller, hun er rød med øreringe. Et termometer i siden tæller graderne hele vejen. Alt er regnet i numpy og numba oven på `../lys.py`: rigtigt asketræ, svovlhoveder med korn og glans, flammer, der selv er lampen, og et mørkt bord med genskin. Ingen Blender og intet AI.

![](oversigt.jpg)

## I gang

```bash
mkdir -p min && cd min && export LYS_ROD=$PWD
D=../.claude/skills/lyrik-videos-dk/template/lys
python3 -I $D/hent.py hent tex:ash_veneer tex:black_oak_veneer          # træet og bordene (CC0)
python3 $D/taendstik/start.py prove.jpg          # en lille film i seks billeder. "video" i stedet for navnet laver 4 sekunder, der looper
```

Hele Vi varme (kræver coveret og sangen, som ikke ligger i repoet):

```bash
python3 -I $D/hent.py hent tex:gingham_check tex:rough_linen tex:concrete_wall_008 acg:LeafSet014:1K
mkdir -p kilde bid                               # kilde/cover.jpg (stile/link.py) og kilde/ne_110m_land.geojson (Natural Earth, frit)
cd $D/taendstik/vi_varme
python3 samlet.py ark ud.jpg 0 54 .42            # kontaktark. stills ud.jpg 1.2 8.4 … = enkelte billeder
seq 0 11 | OMP_NUM_THREADS=1 xargs -P4 -I{} python3 samlet.py bid {} 12 $LYS_ROD/bid
python3 lyd.py sang.mp3 $LYS_ROD/loop.wav
```

## `ild.py`

| Kald | Det gør den |
|---|---|
| `stik(L, [(x, y), …], b, lys, hoved=ROED, braendt=px, gloed=0-1, hoedt=0-1)` | en tændstik fra fod til hoved langs en vilkårlig kurve. To punkter er en lige, en Bezier er et halvt hjerte, en spiral er et kram. `braendt` er, hvor mange px der er kul, `hoedt` hovedets kul, `gloed` gløderne |
| `lige(x, y, vinkel, længde, bue, n, sving)` | punkterne til en, der står på bordet, læner sig og danser |
| `flamme(L, x, y, h, t, seed, vind)` | en rolig flamme med blå fod og hvid kerne. `vind` læner den |
| `blus(L, x, y, r, a)` | tændingen, a = sekunder siden. `gnister(…)` hører til |
| `roeg(L, x, y, t, t0, t1, hoej, k, fart, bred)` | røg fra et punkt. `roegord(L, 'DRØM', …)` skriver et ord af røg og blæser det væk |
| `Scene().rum(t, lamper, skygger=[(x, bredde, højde, fod-y)])`, så `.genskin(L)` | mørkt bord set forfra. Den fjerde i skyggen er foden, så dem længere bagude ikke svæver |
| `lampe(x, y, z, farve, styrke, fald)` | flammen er lampen: læg den midt i flammen, og gang styrken med `flak(t)` |

I `vi_varme/`: `vv.py` har pynten (`han`, `hun`), termometeret (`termo`), coveret som æskeetiket (`etiket`) og bordet set oppefra (`bord`, `oppe`, `felt`). `sc_c.py` har finalen: `_felt` tegner 13.000 svovlhoveder ét pr. punkt i coveret, fra tæt på (to hoveder fylder skærmen) til hele portrættet, i ét zoom uden klip. `samlet.py` har 15 slags overgange: ild, der fejer forbi linsen, papirbrand, klode til ur, urviser som visker, røg, æske, tændstik tæt på linsen, og dyk ind i flammen.

## Gør det rigtigt fra starten

- **Flammen er lampen.** Hver flamme skal have sin `lampe` samme sted, og `skaer` omkring sig. Uden dem ligner ilden et klistermærke.
- **`t` skal være et almindeligt tal.** `np.arange` giver `np.float64`, og så siger `cv2.remap` stop (map1.type() == CV_32FC1). `samlet.billede` laver det om.
- **Teksten på ild:** creme på gul flamme kan ikke læses. Dæmp scenen til 15 % bag tekstzonen i det halve sekund, det blusser (`s17`).
- **Rækker af ting hører til under teksten**, til linjen er sunget. Først derefter må de fylde toppen (`_pladser`: rækkerne med `j < 0` kommer sidst).
- **Røg er bløde skyer og ikke tråde:** stor spredning og sløring, og styrken skal vokse fra nul i fronten. Ellers ligner den en pensel.
- **Støj skal foldes ved kanten** (`BORDER_REFLECT`), aldrig med `%`: rest-division giver en synlig søm.
- **Tæt på skal kornet læses blødt** (mellem fire punkter), ellers bliver svovlet til pixels.
