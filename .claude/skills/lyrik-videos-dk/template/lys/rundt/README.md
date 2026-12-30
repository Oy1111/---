# Rundt: runde ting i sollys, der ruller over i hinanden

Lavet 2026-12-30 til Suspekt feat. Lukas Graham – Søndagsbarn ("En omgang til", nr. 89, §AZ). Brug den, når en sang handler om at bestille, eje, feste eller gentage sig: alt, teksten nævner, findes som noget rundt.

![](oversigt.jpg)

**Idéen i motoren:** ét sted i billedet (midten i 540, 1185, radius 432) ligger altid én rund ting. Et skift er altså aldrig et klip: tingen vender, ruller, skrumper, bliver suget op eller hældt over i den næste. Alt er set lige oppefra i den samme skarpe sol fra venstre.

## I gang

```bash
export SB_ROD=/sti/til/arbejdsmappe          # hent/ foto/ tx/ st/ ud/
cd .claude/skills/lyrik-videos-dk/template/lys/rundt
python3 ../hent.py $SB_ROD tex:rough_linen:2k tex:marble_01:2k tex:coast_sand_01:2k tex:waffle_pique_cotton:2k tex:herringbone_parquet:2k tex:wood_floor_deck:2k tex:white_planks_clean:2k tex:asphalt_02:2k tex:terrazzo_tiles:2k hdri:spiaggia_di_mondello
for g in fliser sand dug blaa marmor lagen parket deck planker asfalt terrazzo; do python3 gulve.py $g; done      # 1-2 s hver
cd soendagsbarn && ./ark.sh ud.jpg 6 330 0.6 2.45 5.85     # kontaktark af tiderne, 0,3 s pr. billede
```

| Fil | Hvad |
|---|---|
| `motor.py` | gulve i solen, `saet()` (lægger en rund ting med lang skygge, drejning, vending, fartsløring), `vaeske()` (øl, vin, vand, skum), `draaber()`, `blink()`, `palme()`, `kaustik()`, `fald()` |
| `sprite/*.webp` | 37 færdige ting fotograferet i himmellys og sollys (1,9 MB). `rgba('ur', sol, him, rot)` giver tingen i det lys, du vil have |
| `studie.py` | fotostudiet i Blender (bpy): `python3 studie.py NAVN 20` = en ny ting på 20-60 s. En ny ting er oftest én linje: `drej([(radius, højde), …], materiale)` |
| `fl.py` | etiketter og skiver med ægte logoer (Rolex, Canon, Eleiko, Moët, Treo, Roomba, NU-uret, hotelskilt, pandekager, kapsler) |
| `soendagsbarn/scener.py` | 32 scener. `soendagsbarn/samlet.py` har 29 skift og tidslinjen |

**Ting, der ligger klar:** spejl, ur (Rolex med ugedag, der hopper), parasol (blå og gul), linse (Canon, blænden åbner sig og viser et foto), hat, dolk, vaegt (Eleiko 20 kg), glas, vin, prop, moppe, moet, nuur (alle tal er NU), flaske, knop, pande_a/b, brik (hotelnøgle), robot (Roomba med kappe), jacuzzi, and, ring, treo_T/R/E/O, kap_like/foelg/skriv, vaekkeur, lommeur, hat_fest, faelg (Cadillac), disko, buket. Og abe, gris og måne i `foto/`.

**Skift, der kan kopieres** (`skift()` i `samlet.py`): solen blænder, mønt der vender, verden glider, ind gennem hullet, ind i øjet, øjenlåg, to halvdele mødes, moppen tørrer væk, solstråler, urviser, skrumper til proppen, proppen i kameraet, glasset løber over og ud, døren går op, støvsugeren suger billedet ind, ring i vandet, afløb, vandet stiger, robotten kører over, næsebor, skum der falder sammen (loopet).

## Lært

1. **To farver og én accent.** Første udgave havde sand, mursten, trægulv og turkise fliser: look-tjekket sagde dobbelt så meget farve og kant som referencerne. Med alle gulve i coverets to farver (midnatsblå og hvid) og gul som eneste accent faldt farven fra 0,22 til 0,13 og kanterne fra 0,15 til 0,07. `GULV` har derfor to tal for hvert gulv: hvor meget af materialets egen farve og hvor meget struktur, der må være tilbage.
2. **Solen for sig og himlen for sig.** To billeder pr. ting er nok til at skrue på lyset bagefter. Ting, der drejer, får solen fra fire sider, så lyset bliver stående, når tingen drejer.
3. **Skyggen er tingens egen silhuet** gentaget langs solens retning i lav opløsning. `z` er højden i radier: 0,1 for en mønt, 1,5 for et vinglas.
4. **`toarray()` fra skia er ikke ganget med alfa.** Divider aldrig med alfa bagefter, og gang selv, før du lægger til. Fejlen gjorde alle bobler til hvide klatter.
5. **Glas og bobler:** kun kant, et lille glimt og lidt mørke. Er de fyldte, ligner de sne.
6. **Modeller står op:** ure og dolk fra Poly Haven skal have `rot=(-pi / 2, 0, 0)` for at ligge ned. Anden skal vippe 45°, ellers ligner den et æg. Vækkeurets glas er sort, så urskiven tegnes ind under spejlingen.
7. **Skifter gulvet farve midt i en linje,** så lav to linjer med samme plads og hver sin farve, og skift på `vis=`.
8. **Hele filmen** (1680 billeder) tog 8 minutter med fire processer, så der er råd til tre-fire kontaktark undervejs.
