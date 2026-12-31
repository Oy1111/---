# spar_es/: coverets spillekort som hele verdenen (Spar es, Jamaika – Bandolero, §BY)

Lavet 2026-12-31. Coveret er et spar es: hvidt papir til venstre, sort til højre og et hoved i midten, der skifter farve ved stregen. **Hele filmen er det ene kort.** Det sorte ark ligger oven på det hvide med rigtig skygge i kanten, og alt, der krydser stregen, skifter mellem sort og hvid: fotos, ord, former. Rødt er den eneste farve. Guld får kun kronen, pladerne, flasken og mønterne. Der er ingen klip: stregen drejer, flytter sig, bliver til horisont, mållinje og lunte.

![](oversigt.jpg)

Kan bruges til alle covers og idéer, der har to halvdele (sort og hvid, dag og nat, før og nu, ham og hende).

## I gang

```bash
mkdir -p min/w min/ud && cd min && export LYS_ROD=$PWD
D=../.claude/skills/lyrik-videos-dk/template/lys/spar_es
cp COVER.jpg w/cover.jpg
python3 $D/bandolero/pynt1.py papir hvid & python3 $D/bandolero/pynt1.py papir sort & python3 $D/bandolero/pynt1.py form; wait
python3 $D/start.py prove.jpg          # fire færdige billeder, kun af papiret, formerne og teksten
```

`w/hvid.png` og `w/sort.png` er de to papirer, 1240 x 2080, syet af coverets eget papir (`cover.py bund`). `w/hoved.png` og `w/spar.png` er formerne fra coveret. Er coveret et andet, så ret udsnittene i `pynt1.py`, eller tag to rigtige papirfotos.

Hele Bandolero kræver sangen, coveret og fotografierne, som ikke ligger i repoet (kilderne står i `assets/KREDITERING.md`). AI-billederne: `python3 stile/ai_billede.py bandolero/ai_plan.json $LYS_ROD/ai`.

```bash
cd $D/bandolero
python3 tekst.py                                   # ord, der står for kort eller for tæt
python3 ark.py ud.jpg 8 0 1.4 2.5 …                # kontaktark på fire kerner
for i in $(seq 0 11); do echo "$((i*138)) $(((i+1)*138)) $LYS_ROD/b/$(printf %02d $i).mp4"; done | OMP_NUM_THREADS=1 xargs -P4 -L1 python3 samlet.py bid
python3 lyd.py $LYS_ROD                            # læser lyd/sang.wav, skriver ud/lyd.wav
```

## `es.py`

| Kald | Det gør den |
|---|---|
| `Mask().plan(x, vinkel, y)` | det sorte ark. Stregen går gennem (x, y). 0 = lodret med sort til højre, 90 = vandret med sort nederst, 180 = sort til venstre |
| `.x(HOVED, x, y, højde, rot=)` | skærer en form ud, der skifter farve ved stregen (XOR). Også `SPAR, HJERTE, RUDER, KLOEVER` og `logosti('gucci')[0]`. Fem hoveder oven i hinanden giver et mønster af sig selv |
| `.tal()` | masken som billede (m). Den bruges til alt det næste |
| `verden(m, t, h, under=)` | de to ark i lampelys. `under` = det, der ligger mellem arkene, så noget kan glide ind under det sorte |
| `tryk(L, Foto, m, paasaet(…), t, lh, ls, farve=)` | et foto trykt på papiret: på hvidt bliver lyst til bart papir, på sort bliver mørkt til bart papir. `farve=guld` eller `platin` gør det til metal |
| `modsat(…)` (i film.py) | et sort motiv: sort på hvidt, hvidt på sort (skorpionen) |
| `skive(n, guld, rot)`, `ind(L, I, a, x, y)` | guld- og platinplade med riller, faste lysstriber og coveret som etiket, der drejer |
| `blok(…)`, `skriv(L, U, m, t)` | teksten er skåret i papir i den modsatte farve af det, den ligger på. `*` = rødt ord |
| `hjoerner(L, m, t, 'K', 'spar', k)` | rang og kulør i hjørnerne. k = vending |
| `faerdig(L, t)` | til sidst |

## I `bandolero/`

- `dele.py`: `bundt(b)` (100 tusindlapper med banderole), `bold(d, drej)` (fodbold regnet ud af 12 femkanter og 20 sekskanter), `boldmoent(…)` (bolden snurrer og er en tyver), `ild(t)` (et foto af flammer, der bliver ved med at brænde), `damekort`, `tikort`, `laegkort`, `modevaeg` (ti modehuses logoer).
- `film.py`: `LIN` er stregens rejse gennem hele filmen, `KORT` er hjørnerne, `s0` til `s21` er scenerne, `braendt()` brænder det hvide ark væk, og `s21` viser viften, hvor hvert kort er et rigtigt billede fra filmen.

## Fælder

- **Det, der er på vej ud, skal være helt væk, før næste scene tager over.** Ellers forsvinder det midt i billedet. Regn ud: start på udgangen + varighed = scenens start. Se det på `over`-arket: seks billeder før og fem efter hvert skift.
- **Ild ser kun ægte ud på sort.** På det hvide ark blev flammerne lyserøde. Lad det hvide brænde væk, så det sorte kommer frem, og læg ilden BAG personen.
- Teksten skal have den maske, der er på skærmen lige nu. Brænder arket, så send den brændte maske til `skriv`.
- Drejer stregen mere end 2 grader på et billede, så læg 5-18 masker sammen, ellers ses trappetrin.
- `np.clip`, ikke `kl` og `blod` fra `lys.py`, når x er et helt billede. `es.blod` klarer begge.
- Et navnetræk, der mangler: ejerens egen side har det tit (Balenciaga hos Kering). `logo.py spor` tegner det af.
