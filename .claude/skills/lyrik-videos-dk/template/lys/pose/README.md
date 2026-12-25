# Posen: en gennemsigtig ting med vand, der bryder lyset som en rigtig linse

Brugt til *Guldfiskeposen* (Emil Stabil – Boom Boom Boom, §BH i `references/scene-opskrifter.md`). Én ting i 3D, regnet i numpy/numba uden Blender. Alt andet er fotos.

| Fil | Hvad |
|---|---|
| `pose.py` | `Pose().tegn(B, M, E, UD, x, y, S, ...)`: posen som dråbe eller hjerte (`hjerte=0..1`), folder i plastikken, vandspejl der bliver vandret, når posen svinger, brydning (n = 1,33), genskin, dug (`dug`), tryk (`tryk`), buler fra en finger (`buler`), dirren (`modes`) og to lag ting i vandet (`I1` foran, `I2` bagest). 0,8-1,3 s pr. billede |
| `fisk.py` | en rigtig guldfisk klippet ud af et foto og bøjet som et bånd i dybden. `'roed'` eller `'hvid'`. 0,01 s pr. fisk |
| `tivoli.py` | baggrund af to rigtige Tivoli-agtige natfotos i navy, koral og grøn, skiveformet uskarphed (`skive`) og et rundt-om-billede til genskin (`rundt`) |
| `rekvisit.py` | `saet()` lægger alt på plads (størrelse, vinkel, sløring), og her ligger kat, haj, kranie, finger, lighter, Mercedes, silikonefisk, prismærke, fartskilt, superlim, sedler og bobler |
| `eksempel/` | hele filmen: `film.py`, `tekst.py`, `ord.json` og `lav.py` (lyden) |

**Kør den:** `LYS_ROD=mappe python3 eksempel/film.py stil UD/ 0 300 900`. Mappen skal have `fo/` (fotos) og `kl/` (masker): `python3 eksempel/hent.py mappe` henter og klipper dem. Hele filmen: `vaerktoej/byg.sh`, ca. 15 minutter på fire kerner.

**Kan genbruges til:** glas, flaske, snekugle, akvarium, vandballon, dråbe, isterning, linse. Skift `PROFIL` (højde og radius) for at få en anden form.
