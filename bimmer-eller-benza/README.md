# Volkan – Bimmer Eller Benza (55 s) · stil: "Indlæser"

**Status 2026-12-25: venter på mp3'en.** Beskeden havde link og tekst, men ingen lydfil, og den ligger ikke på nogen gren. Idé, udseende, motor og tre prøvebilleder er færdige. Når sangen kommer: lyd og ordtider → scener → render.

**Idéen i én sætning:** Hele videoen er en bilannonce på en skærm i mørke, hvor billedet loader på et elendigt langsomt internet. Hver gang han synger "vi venter", snurrer loading-hjulet, og for hvert omkvæd bliver pixlerne finere, til man kan se, om det er en bimmer eller en Benza.

**Trukket:** udseende `skaerm`, form `afsloering`, én tagning uden klip, kameraet kører sidelæns, ren skrift (Anton). Linket er en musikvideo, så coveret styrer kun farverne (kold grå og sort fra p-kælderen). Rapperen er ikke med. Accentfarven er ravgul som et blinklys.

| Fil | Gør |
|---|---|
| `kode/foto.py` | annoncens to fotos: brugerens BMW og Mercedes i en rigtig p-kælder med tændte lygter |
| `kode/skaerm.py` | motoren: `film(P, cx, cy, z, tx, ty, ro)` filmer en side i ægte LCD-pixels (rød, grøn, blå) med perspektiv, uskarphed, fingeraftryk og støv. `loader` og `klodser` er billedet, der loader |
| `kode/proeve.py` | siden, hjulet, fejlboksen og de tre prøvebilleder (`ark3.sh`) |

```bash
export ROD=/en/arbejdsmappe; S=.claude/skills/lyrik-videos-dk/template
pip install opencv-python-headless skia-python numba scipy soundfile; apt-get install -y libegl1 libgl1
python3 -I $S/lys/hent.py $ROD/hent hdri:parking_garage acg:Fingerprints001
cd bimmer-eller-benza/kode && python3 foto.py && ./ark3.sh        # -> $ROD/p.jpg
```

## Linje → det, der sker på skærmen (tiderne sættes, når lyden er her)

| Linje | På skærmen |
|---|---|
| Hvis de ikke rammer millen i morgen, prøver de igen ugen efter | fejlboks "Ramte ikke millionen. Prøver igen om 7 dage", og markøren trykker *Prøv igen* på "igen" |
| Imens de deler poser i gården | *Del*-menuen folder ud, og poserne bliver sendt som filer |
| sidder drengene inde i Vestre | kortet zoomer ind på Vestre Fængsel, og adgang nægtet-gitteret går ned |
| Drømmer om en bimmer eller benza | klodserne samler sig til BMW'en på *bimmer* og til Mercedesen på *benza*, finere for hver gang |
| Og vi venter og vi venter | loading-hjulet med det ægte mærke i midten, og procenten går i stå |
| Efter 2-15, gider ikke ældre | årgangs-skyderen trækkes op, og de gamle biler ryger ud af listen |
| Sørger for et hus til den ene af mine forældre | huset loader i en ny fane: "Til: Mor" |
| For den anden var der aldrig til at hjælpe mig | *Hjælp* bliver trykket på: "Far blev ikke fundet" (404) |
| Da jeg havde brug for ham / har ikk' brug for ham | kontakten *Far*: ulæste beskeder, og så *Slet kontakt?* |
| at elske mit barn eller viv | baggrundsbilledet: barnehånd i en stor hånd |
| Og selvom jeg har meget modgang | fejlbokse stabler sig op på slaget |
| Læner mig tilbage, tænder, gør mit hoved lam | skærmen dæmpes og bliver langsom, en glød spejler sig i glasset |
| Så jeg køber kun en bil for at outshine ham | lysstyrken skrues helt op, og forlygterne brænder ud gennem skærmen |
| LIKE / FØLG / SKRIV | knapperne under annoncen |
| loop | "Forbindelsen blev afbrudt" → siden henter forfra, første klods er første billede |

## Målt på prøven
- 40 billeder i bevægelse, komprimeret til 720p med 1,8 Mbit: pixelmønstret holder, og gennemsnitligt flimmer pr. felt er 0,5 ud af 255.
- Look-tjek: alle fem mål består (ro 0,26 · farve 0,10 · kanter 0,06 · kulører 2,3 · lys 0,26). Kornet skal være lavt (`korn=.022`), ellers falder "ro" til 0,05, fordi pixels og støv allerede er fin struktur.
- 1 sekund film renderer på cirka 8 sekunder med fire processer.
- z over 6 viser hver pixel tydeligt, z under 3 er et rent foto. Overskriften på siden skal være væk (`top=0`), når teksten ligger over den.
- `biler.dk` og lignende domæner kan være rigtige sider. Brug sangens titel i adresselinjen.
