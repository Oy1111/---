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
| `stile/seks-stile-7-12.jpg` og `stile/preview/fotoautomaten.jpg` (stills fra prøveklippet) | pressefoto af Branco og udsnit af coverne til Ingen introduktion, No Warning, Do You Love Me? og Frihed | tilhører fotograferne og pladeselskaberne: kun små billeder i en fotostrimmel. Fotofilerne ligger ikke i repoet | Deezer og iTunes, hentet med `stile/rapper.py` |
| samme, nummer 10 | logoerne Dior, Gucci, Dolce & Gabbana og Prada | tilhører firmaerne | `logoer.json` |
| samme | materialerne Metal009, Fabric061, Paper001 (ambientCG) og white_plaster_02 (Poly Haven) | CC0 | `template/lys/eksempel2/materiale.py` |

| previews `projektoren.jpg`, `revet-fotokopi.jpg`, `lysbordet.jpg` og de tre videoer i §AZ | billeder fra kunstnernes egne musikvideoer (LaminVEVO, NODEVEVO, BrancoVEVO på YouTube) og pressefotos og covers (Deezer, iTunes) | tilhører fotograferne, filmholdene og pladeselskaberne: kun små stills i repoet. Hentes med `stile/hent_yt.py` og `stile/rapper.py` |
| `template/lys/lysbord/` | 15 fotos til dias: StockSnap (Defender, patroner, celle, hånd i hånd, øjne, skak, bildør, leopard, babyhånd, fotoalbum, gadehjørne), Burst (timeglas), iNaturalist 386217484 (forglemmigej) | CC0, og Burst er fri til brug | `eksempel/hent_dias.py` |
| `template/lys/projektor/` | skriften Saira | OFL | Google Fonts. Kloden er NASA Blue Marble (fri) |

**Rapperens billeder** (pressefoto, cover, musikvideo) tilhører fotografen og pladeselskabet. `stile/rapper.py` skriver kilderne i `kilder.txt`. Læg dem ikke i repoet, men i videoens arbejdsmappe, og skriv i leveringen, hvor de kommer fra.
