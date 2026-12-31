# flipbog/: rigtig film tegnet om med blyant, og lyset kommer ind gennem hullerne i papiret (Flipbogen, D1ma – Losses, §CC)

Lavet 2026-12-31. Hele videoen er **en flipbog**. Hver side er tegnet efter rigtig film eller et rigtigt foto. Papiret er koldt og blågråt som før solopgang. Det eneste varme er **lyset bag papiret**, og det kommer kun ind, hvor der er hul.

![](oversigt.jpg)

## Sådan virker det

| Del | Hvad den gør |
|---|---|
| `moerke(g, lo, hi, gam)` | et gråt billede bliver til "hvor mørkt skal der tegnes" (0-1). `lo` og `hi` er billedets sorte og hvide. Ret dem for hvert klip |
| `blyant(D, p, g)` | tegner siden `p`: tre lag skravering i tre retninger, tuschede kanter og papirets korn. Hver side får nye streger, og hånden ryster lidt, så billedet lever, selv når motivet står stille |
| `film(fil, sek, sx, sy, z, tx, ty)` og `saet(foto, …)` | læg kildens punkt (sx, sy) på skærmens (tx, ty) med z gange størrelsen |
| `rund`, `sdf(maske)`, `smin`, `flet(a, b, k)` | hullet som afstand til kanten. To huller kan lægges sammen (`smin`) eller glide over i hinanden (`flet`), sådan bliver O'et til solen |
| `-hm(maske)` sammen med `np.maximum` | en person foran lyset: hullet stopper ved kroppen |
| `Rk([(ord, tid)], y, st, til)` | en række tekst. `slags='b'` er blyant, `slags='h'` er bogstaver skåret ud, så lyset kommer igennem |
| `Side(p, D, g, hul, rk, …)` | hele siden: papir, blyant, tekst, hul, glød på papiret og bogens ryg og kant |
| `blad(L0, L1, k, vinkel)` | siden bliver vendt om en rulle med skygge og bagside |

Overgange i `start.py`: bladre (alle vinkler), hele bunken der suser forbi, vende bogen 180°, vende siden om sin midte så bagsiden er spejlet, rive midt over (lodret og vandret) med hvide fibre, rive af i stykker, falde ned, blæse væk, skubbe, gå gennem pupillen og lyne op.

## Tempo

Én ny side pr. **16.-del** (0,0968 s ved 155 slag, godt ti sider i sekundet). Film og bevægelse går i sider, mens sidevendingerne og kornet går i 30 billeder i sekundet. Et ord står der helt på den side, det bliver sunget på, og som **svag kladde siden før**.

## Kør den

```
LYS_ROD=mappe python3 start.py ark ud.jpg 7 1.4 7.6 35.9        # små prøvebilleder
ROD=mappe ../vaerktoej/byg.sh start.py navn 1672                 # hele filmen, ca. 6 minutter på 4 kerner
```

`mappe` skal have `kl/` (klip), `fo/` (fotos), `mv/` (musikvideo), `mk/` (masker fra `masker.py` og `masker2.py`), `font/` og `hent/t/Paper001_nor.jpg` (`../hent.py mappe acg:Paper001`). Klip og fotos hentes med `pex.py navn=ID f_navn=ID`; numrene står i `assets/KREDITERING.md`. Lyden klippes med `lyd.py`.

## Fælder

- **Komprimering:** blyant og korn fylder meget. crf 24 med `preset fast` gav 135 MB. Brug crf 28,5 med `preset medium`, så fylder den 40 MB og ser ens ud.
- **To tekster oven i hinanden:** `til` er tiden for det *næste* ord. Rækken forsvinder på den side, hvor det næste ord begynder, og kladden vises kun, når pladsen er tom.
- **Et hul må aldrig ligge bag et ord i blyant.** `Side` lukker selv hullet omkring teksten.
- **Lyse flader:** helt lyst papir får ingen streger. Ellers bliver hele siden urolig (look-tjekket slog ud på ro).
- **Vandmærket** drukner i skravering. Der er gnedet glat bag det (`_vmro`), som når man tværer blyant ud med fingeren.
- **`bleg(D, y0, y1)`** visker tegningen ud mod toppen, så teksten står på rent papir. Den skal med på alle lyse sider.
- **Rigtige mennesker i en linje om dårlige mennesker** (FOLK DER IKK' ER KHEIR I): vis dem uden ansigt. Beskær ved halsen.
