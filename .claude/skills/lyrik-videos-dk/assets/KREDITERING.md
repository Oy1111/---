# Kilder

| Fil | Hvad og hvem | Licens | Kilde |
|---|---|---|---|
| `template/ting/maerker/logoer.json` | 240 logoer. Hvert logo har sin kilde i feltet `kilde` | logoerne tilhører firmaerne og bruges kun til at vise mærket, når sangen nævner det | Simple Icons, Iconify, World Vector Logo, mærkernes egne sider. Fundet med `stile/logo.py` |
| `template/ting/maerker/foto/*.webp` (bil, ur, telefoner, mønter, sedler, maske) | klippet ud af de 16 billeder, brugeren sendte 2026-12-23. Bilerne har fået opdigtede danske plader | brugerens billeder | sendt af brugeren |
| `assets/penge/` | danske sedler og mønter, brugeren sendte 2026-12-21 | brugerens billeder. Aldrig som flad kopi | sendt af brugeren |
| `template/ting/billeder/haand-*.png` | hånden, der tørrer ruden: en 3D-krop, ikke et foto af nogen | CC0 | MakeHuman, lavet med `template/ting/billeder/haand.py` |
| `template/ting/billeder/gade-nat.jpg` | gade om natten (Hansaplatz i Hamborg, ikke en dansk gade, så skriv ikke et dansk navn hen over den) | CC0 | Poly Haven |
| `template/ting/oppefra/*.webp` | 46 ting fotograferet oppefra: skeer, glas, flasker, nøgle, sko, myg, kalender m.m. Bygget i Blender. Kompas, lommeur, lighter, lysestage, redningskrans, spand, clipboard og lampe er modeller fra Poly Haven, og hænderne er fra MakeHuman | CC0 (modellerne). Logoerne på flasker, dåser, sko og nøgle tilhører firmaerne | Poly Haven, MakeHuman, og `mand-over-bord/st/` |
| `template/ting/ttf/` | skrifter | OFL | Fontsource |
| `template/ting/pinata/ikoner.json` | 18 figurer fra Fluent Emoji (lama, papegøje, chili, hus, kuffert, sanser m.m.), lammet fra Noto Emoji og æslet "Piñata" af Delapouite fra game-icons.net. De bliver tegnet om til crepepapir | MIT (Fluent, Microsoft), Apache 2.0 (Noto, Google), CC BY 3.0 (game-icons.net) | Iconify |
| `template/look/eksempel/otte.jpg` og `stile/preview/otte-flade.jpg` (stills fra prøveklippet) | pressefotos af Gilli, Kesi, Sivas og Shakira og coveret til Shakiras "Grandes Exitos" | tilhører fotograferne og pladeselskaberne: kun små billeder til at vise stilarten. Fotofilerne ligger ikke i repoet | Deezer, se `template/look/eksempel/materiale.py` |
| samme | tre stykker film: "Design for Dreaming" (1956, Prelinger) og "House on Haunted Hill" (1959) | står som frie (public domain) på Internet Archive | archive.org, se `materiale.py` |
| samme | logoerne WhatsApp og Tango | tilhører firmaerne | `logoer.json` |
| `template/lys/rundt/foto/abe.webp`, `gris.webp` | chimpanse (© Wairambar Rainforest) og gris (© Tim Johnson), klippet fri | CC BY | iNaturalist, observationerne 127958395 og 261545658 |
| `template/lys/rundt/foto/maane.webp` | månens overflade | CC BY 4.0 | Solar System Scope |
| `template/lys/rundt/sprite/*.webp` | 37 runde ting bygget i Blender (`studie.py`). Dolk, badeand, vækkeur og lommeur er modeller fra Poly Haven | CC0. Mærkerne tilhører deres ejere | egne billeder |

**Rapperens billeder** (pressefoto, cover, musikvideo) tilhører fotografen og pladeselskabet. `stile/rapper.py` skriver kilderne i `kilder.txt`. Læg dem ikke i repoet, men i videoens arbejdsmappe, og skriv i leveringen, hvor de kommer fra.
