# synsbedrag/: 23 rigtige synsbedrag, der afslører sig på ordet (Synsbedraget, Kundo – Bedrag, §CG)

Lavet 2027-01-01. Verdenen er kold og sort-hvid. **Det eneste varme er det, der er ægte.** Hver scene har to trin: først ser man forkert, og så ser man rigtigt, præcis på ordet.

![](oversigt.jpg)

## Filerne

| Fil | Hvad den gør |
|---|---|
| `syn.py` | fælles værktøj: `kold(L, farve)` (sort-hvidt, hvor en maske må beholde farven), `spot`, `top` (mørkt felt bag ordene), `skaer` (kamera i et foto), `drejet()` (vase eller søjle drejet af en kurve, med glasur og spejling), `tx()` (en linje tekst) |
| `plan.py` | tiderne for de 24 scener, overgangene (`OV`) og `film(s, t)`, der samler det hele |
| `overgang.py` | `whip, op, zoom, drej, iris, flis, striber, skyd, taage, blink, taend, sluk`. Teksten ligger altid skarpt ovenpå |
| `s1.py` | sedler på snore → hjerte, profilerne → vase, caféfliser, hullet → øjet |
| `s2.py` | broccoliskoven, stregkodeordet, Jorden mellem to fingre, **ordet i bevægelse**, søjlerne, korridoren, pizzaerne |
| `s3.py` | de uendelige profiler, togskinnerne, mini-baren, **farveprøven**, Blender-scenerne, 110 i tågen |
| `s4.py` | de talende stikkontakter, tre lamper og tre skygger, cirklerne, *All Is Vanity*, hjertet til sidst |
| `blend.py` + `blend.sh` | Blender: `klods` (W, H og Y i én klods), `domino` og `maske` (det hule ansigt) |
| `klods.py` | finder ud af, om tre bogstaver kan være samme klods |
| `profil.py`, `forbered.py`, `forb2.py` | klipper rapperen, hånden og AI-tingene fri. `profil.py` laver også `kant.npy`, ansigtets kant som en kurve |
| `ordtid.py` | **kør den hver gang:** hvor længe hvert ord kan læses, om to linjer ligger oven i hinanden, og om alle ord passer med sangteksten (`st/tekst.txt`) |
| `oejet.py` | beviser, at ordet i bevægelse kan læses, og at det ikke kan ses på et stillbillede |
| `ai_plan.json` | prompterne til de seks AI-billeder |

## Genbrug hver for sig

- **En anden rapper i profil:** læg hans foto som `f/cov1400.jpg`, kør `profil.py`, og ret tallene 236-1086 (isse til hals) i `s1.s_vase` og `s3.kontur`. Kræver et rent foto fra siden mod en lys bund.
- **Et andet ord i bevægelse:** ret ordene og tiderne i `s2.beord()` og pauserne i `FRYS`. Det skal kunne stå i 108 x 190 prikker, så højst 6-7 bogstaver.
- **En anden figur på snore:** ret kurven i `s1.punkter()`. Læg altid først ting langs kanten.
- **Tre andre bogstaver i klodsen:** ret dem i `klods.py`. Findes der en løsning med 1.0, så flyt den over i `blend.py`.

## Kør den

```
export ROD=/en/mappe SKILL=/sti/til/lyrik-videos-dk          # ROD/b = filerne her, ROD/f = fotos, ROD/ai = AI-billeder, ROD/w/lyd.wav = lyden
python3 $SKILL/stile/ai_billede.py ai_plan.json $ROD/ai      # seks billeder, ca. 2,5 minut pr. stk.
python3 $SKILL/template/lys/hent.py $ROD/hent model:marble_bust_01:2k tex:fine_grained_wood:2k tex:oak_veneer_01:2k
python3 profil.py && python3 forbered.py && python3 forb2.py
python3 blend.py maske r/mt .18 8 0 && bash blend.sh          # første gang gemmer bustens form. Derefter 191 billeder, ca. 20 minutter
python3 film.py stil MAPPE/ 0 236 528 1385                    # små prøver. `stort 236 ud.png` giver fuld størrelse
bash $SKILL/template/lys/vaerktoej/byg.sh film.py synsbedrag 1653
```

Kundos foto, sangen og de færdige billeder ligger ikke her.
