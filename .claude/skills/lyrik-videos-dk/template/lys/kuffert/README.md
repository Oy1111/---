# kuffert/: rigtige ting falder ned på ordet, set lige oppefra (23 Kilo, Overseas, §BD)

Hele videoen er kode og kører uden Blender: kuffert, låg i ni vinkler, vægtens display og alle tingene ligger pakket her og i `template/ting/oppefra/`.

```bash
cd template/lys/kuffert/kode; export ROD=/sti/til/arbejdsmappe      # tom mappe er nok
./ark.sh proeve 2.75 6.4 8.6                                         # prøveark i halv størrelse -> $ROD/../proeve.jpg
../../vaerktoej/byg.sh $PWD/film.py overseas 1694                    # hele filmen (fire processer, 6-8 minutter)
```

| Fil | Indhold |
|---|---|
| `kode/motor.py` | numpy/numba: `Ting` (seks lys + alfa + højde), lampe, skygge, svæv, bevægelsessløring, tone og korn. `ting('navn')` finder selv tingen i studiet eller i biblioteket |
| `kode/verden.py` | kufferten i to stakke, låget i ni vinkler, gummibåndet, displayet (`display`), teksten trykt på foret (`Ord`, `tryk`), `Ramme.kast` (tingen lander på ordet), `lampe`, `ryst`, `vaegt` |
| `kode/smaa.py` | papirting i kode: pas, boardingkort, kalender, postkort, L-skilt, prisskilt, polaroid, dørskilt, stempel, bog, bagagemærker til LIKE / FOLLOW / COMMENT, Rolex, sedler |
| `kode/film.py` | de 17 scener, `Xray` (røntgen med tre stoffer), toilettets hvirvel, bagagebåndet, sigtekornet, overgangene (gummilapper, iris, whip, sug, låg) og loopet |
| `lyd/` | ordtider (`ord.json`, `tekst.py`) |
| `st/` | fotostudiet i Blender: `studio.py` + `ting_o.py` (nye ting), `koe.sh` (fire ad gangen), `pak.py` (pakker til webp) |
| `foto/`, `tekstur/`, `ting/` | villa, strand og stiletter (CC0/Burst), stof og gummi (Poly Haven CC0), kufferten i lag |

**Rapperens billeder** (`v1`, `v2`, `v3` i `$ROD/foto/`) ligger ikke her. Hent dem med `python3 stile/link.py LINK mappe`. Uden dem er polaroiderne grå.

**En ny ting på 10 minutter:** skriv en funktion i `st/ting_o.py` (højdekort, drejet profil eller Poly Haven-model), kør `st/koe.sh`, se den med `st/se.py`, og pak den med `st/pak.py`.

**Vandmærket** står på y = 1054, på det mørke foer lige under hængslerne. Midt på hængslerne kunne det ikke læses.

**Bruges igen til en ny sang:** samme motor, men en anden bund end en kuffert (bordplade, skuffe, kølerhjelm, værktøjskasse, toldbord), og nye scener ud fra den nye sangs egen idé.
