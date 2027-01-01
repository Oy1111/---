# maanetryk/: rigtige japanske træsnit trykt igen, plade for plade, med månen som lampe (Månetrykket, Ukendt Kunstner – Feelings, §CF)

Et gammelt, frit tryk bliver skilt ad i de plader, det blev trykt med (streger, lyseblå, mellemblå, mørk, rød), og trykt igen på kodet washi-papir under en kold lampe fra siden. Månen er hullet i farven: bag papiret sidder en varm lampe. Skriften skifter farve, hvor den krydser månens kant.

| Fil | Gør |
|---|---|
| `mt.py` | motoren: `washi` (papir), `Motiv` (billede til plader), `himmel`, `Lys`, `tryk`, `Ord`, `kartouche` (rødt mærke med kunstner og år), `stempel` (rødt segl) |
| `overgang.py` | `krol` (arket krøller af, med bagsiden gennemlyst), `riv`, `vend`, `ark_ned`, `gnides`, `boelgekant`, `dyk`, `ryk` og `Blok` (den udskårne træblok, trykket kom fra) |
| `film.py` | hele videoen, 57 s: 19 billeder, 13 overgange. `python3 film.py stil MAPPE 12.2 18.9` laver enkelte billeder (tal med punktum er sekunder) |
| `hent_tryk.py` | henter de 23 træsnit fra museerne og lægger maskerne klar (1 minut) |
| `maske.py`, `maske_eksempel.py` | figur skilt fra bund: `flod()` fra frøpunkter, og polygoner til resten |
| `lyd.py` | sømløs lyd: 24 takter, og halen af sidste ord ligger over begyndelsen |
| `masker/`, `raa/` | de færdige masker og de to billeder, der er klippet om |

```bash
export LYS_ROD=mappe; python3 template/lys/maanetryk/hent_tryk.py $LYS_ROD       # coveret ligger ikke her: brug den nye sangs eget
python3 template/lys/maanetryk/film.py stil $LYS_ROD/st 2.0 18.9 39.6
ROD=$LYS_ROD bash template/lys/vaerktoej/byg.sh template/lys/maanetryk/film.py film 1711
```

## Sådan bruges den til en ny sang

1. Find tryk: The Met (`isPublicDomain`), Art Institute of Chicago (`is_public_domain`) og Cleveland (CC0) har åbne søgninger uden nøgle. Søg på engelsk efter **tingen i linjen**, og kun det, museet selv kalder frit.
2. Lav masken: `flod()` med frøpunkter i bunden. Læk ind i ansigter stoppes med lavere `tol` og polygoner. Se altid masken med net over.
3. `mo('navn', z, x, y, gam=.85).lag(dx, dy, rot)` giver pladerne. `gam` under 1 gør mørkere. `skub(A, x, y, rx, ry, dx, dy, rot)` bevæger én arm eller ét hoved.
4. `ark(t, A, himmel(top, midt, bund, y1, y2, seed), Ord(...), (kunstner, år))` er hele scenen.
5. Motiverne skal begynde ved **y 640 til 720**, så de skærer lidt op foran månen (midte 540, 560, radius 340), og ordene står i månen.

## Det, der skal huskes

- **Ordene i månen er sorte, og udenfor er de bart papir.** `_tryk` regner det selv ud for hver pixel, og figuren bliver skåret væk lige omkring bogstaverne.
- **Å fylder 30 % over versalhøjden.** Linjen over skal slutte mindst 0,30 × højden før.
- **Papir og læder er meget tæt på hinanden.** For høje normaler og for meget glans gav læder. Tallene i `washi()` er sat ned til en tredjedel.
- **Flere processer, én cache:** skriv til en midlertidig fil og `os.replace`, ellers læser de andre en halv fil.
- **Nøgenhed:** mange træsnit viser bar hud. Beskær, før du bruger dem (*Waking Up* er beskåret øverst).
- Ca. 1 sekund pr. billede pr. kerne.
