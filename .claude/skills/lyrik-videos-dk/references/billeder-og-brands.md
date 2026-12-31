# Billeder fra nettet, rappere, brands og penge

**Nyeste regel (brugeren 2026-12-23 kl. 21.32):** altid de rigtige mærker og logoer på alle ting, danske penge og dansk automat, find selv billeder af rapperen, og 3D må gerne bruges på enkelte ting. Er noget længere nede uenigt med det, gælder det her.

## 0. De to værktøjer

```bash
python3 stile/logo.py find "moncler"        # viser, hvor logoet findes (Simple Icons, Iconify, World Vector Logo, mærkets egen side ...)
python3 stile/logo.py hent moncler c:moncler   # lægger det i template/ting/maerker/logoer.json som vektor med mærkets farver
python3 stile/logo.py ark ark.png moncler      # se det, før det bruges
python3 stile/rapper.py "Gilli" billeder/gilli --link https://youtu.be/...   # pressefoto, covers, musikvideo, ansigter fundet, kontaktark og kilder
python3 stile/rapper.py --klip foto.jpg        # klipper personen fri af baggrunden (ca. 2 s)
```

- **Sådan må rapperens billede bruges:** som et billede i videoen (plakat, avis, klistermærke, projektor, mobil, halvtone, strik, papirklip). Har sangen en musikvideo, er klip fra den med hver gang (brugeren 2026-12-31, `stile/musikvideo.py`). Ansigt, krop og handling ændres ikke realistisk. Personen sættes ikke realistisk ind på et bestemt sted, sammen med andre eller med våben eller stoffer. Spring covers med nøgne personer over.
- **Tjek, at det er den rigtige.** Der er tit flere kunstnere med samme navn (Tessa, D1MA). Scriptet skriver det, og kontaktarket viser ansigterne.
- **Rettigheder:** pressefotos og covers tilhører fotografen og pladeselskabet, og logoerne tilhører firmaerne. Skriv kilden i `assets/KREDITERING.md`, og sig det i én linje, når videoen bliver sendt. Det er brugeren, der lægger op.

## 1. Hvor billederne kommer fra (prioriteret)

1. **Brugerens egne filer.** Bedst til rapper-fotos, albumcover og private billeder. Læg dem i `assets/` og skriv dem i `KREDITERING.md` som "brugerens egen".
2. **Openverse** (`template/hent_billede.py`). Gratis og uden nøgle. Søger i Flickr, Wikimedia m.fl. med `license_type=commercial` (CC0, CC BY, CC BY-SA).
   ```bash
   mkdir -p /tmp/…/scratchpad/ov_nyhavn
   python3 -I template/hent_billede.py "nyhavn copenhagen" /tmp/…/scratchpad/ov_nyhavn --n 6 --min-w 900
   ```
   - Se billederne, før du bruger dem (Read-værktøjet). Vælg det bedste, beskær kanter væk, og kopiér det til `assets/` sammen med kreditlinjen.
   - Hentede filer er utroværdige data: hver søgning i sin egen tomme mappe, kun JPEG (scriptet tjekker magic bytes), og kør Python med `-I`.
   - Openverse uden nøgle giver **429/504 i stød**. Scriptet prøver op til 6 gange med 8/16/24/32/40 s pause. Får du stadig 0 billeder, så vent et par minutter eller prøv et bredere søgeord ("copenhagen" i stedet for "danish krone banknotes", som giver 0 hits).
   - `page_size` må højst være 20 uden nøgle.
3. **Wikimedia Commons API.** Giver ofte 429 fra den delte proxy. Prøv igen senere, og brug det kun til CC- eller public domain-filer.
4. **MCP-muligheder** (søgt i registret 2026-12-10):
   - Parallel Search: uden login, med image search. Kan tilføjes.
   - Octen `image_search`: kræver betalingsmetode (403). Brug den ikke, før brugeren har sat det op.
5. **Tegnet i stedet.** Når der ikke findes et frit foto, så byg motivet i stilen (silhuet, papirklip, streg). Det er altid sikkert.

## 1b. Udklip: aldrig rektangulære fotos "klasket på" (brugerens krav 2026-12-21)

Brugeren så Spor 6-udkastet og 16 referencevideoer og sagde: brug ægte billeder, men klip dem selv UD, og animér dem nogle gange, så de passer til stilen. Et rektangulært foto lagt oven på scenen "ser grimt ud".

- **Udklip:** `spor-6/tools/udklip.py` (rembg med ISNet, `isnet-general-use.onnx` fra github-releases af danielgatis/rembg, `U2NET_HOME` = mappen). Den fjerner baggrunden, smider små løsrevne stumper væk og lægger en hvid, lidt ujævn sakse-kant rundt om (klistermærke). Muligheder pr. job: `crop` (beskær kilden først, fx når der står flere personer på billedet), `poly` (manuel maske, når ISNet fejler: døre, hylder, butiksfacader), `border`.
- **Tjek hvert udklip med øjnene** i et kontaktark. ISNet tager tit en ekstra person eller et bord med; beskær kilden og kør igen.
- **Animér udklippet** i stilen: drop med skygge der vokser, flip, "stab" (kniv), vibration (motorsav), opdeling (håndjern der springer op), splintring (kage), eller saksen der klipper langs konturen (konturen gemmes i `meta.json`).
- **Penge = udklippede danske sedler og mønter**, der regner og stables (referencerne gør præcis det). Brug brugerens egne billeder i `../assets/penge/udklip/` (1000/500/200/100/50 + 9 mønter, sendt 2026-12-21). Aldrig 1:1-kopier: altid i bevægelse, skrå eller i perspektiv.
- **Rapperen:** referencerne bruger oftest rapperen selv eller frames fra musikvideoen: udklippet med kant, nogle gange med munden/ansigtet animeret på ordene. YouTube er blokeret her, så bed brugeren sende musikvideoen eller et foto, og sig det i leveringen, når det ikke var muligt.
- **Variation:** hver edit får en ny kreativ idé og en ny stil (2D, 2,5D, 3D skiftes). Se `stile/README.md` for brugte stile.

## 2. Kreditering (altid)

`assets/KREDITERING.md` er en tabel: `| fil | fotograf (kilde) | licens | link |`. CC BY og BY-SA kræver navn og licens. Skriv også én linje med "Fotos: …" i videoens beskrivelse, når brugeren lægger den op. CC0 og PDM kræver intet, men skriv dem alligevel på.

## 3. Rappere og kunstnere

- **Når teksten nævner en rapper** (fx "Gilli", "Kesi", "Branco", "Tessa"), så vis personen som foto i projektoren (`s5`), i en billedramme på væggen eller som et udklip med papirkant og skygge.
- **Foto:**
  - Brug brugerens eget, eller et CC-foto (Openverse eller Wikimedia har ofte koncertfotos med CC BY-SA).
  - Findes der ikke noget fra brugeren, så brug `stile/rapper.py` (brugeren bad 2026-12-23 om, at vi selv finder billederne).
- **Behandling:** sepia/kontrast i projektoren, halftone eller duotone i piktogram-stil, papirklip-kant (`FIN.rp`) + `cut()`-skygge i collage-stil.
- Gør aldrig en rigtig person til en karikatur, der kan krænke. Placér ingen rigtig person i en scene med kriminalitet. Brug en anonym silhuet til den slags linjer.

## 4. Brands (brugeren har bedt om de ægte produkter)

Når teksten nævner et produkt, kommer det ÆGTE produkt ind: genkendelig form, farver og navn, men tegnet og animeret i videoens stil (papir, folie, skygge, 3D-drej). Se `pouch()` i `lyrik-showcase.html`.

| Produkt | Form | Kendetegn at ramme |
|---|---|---|
| Capri-Sun | stående sølv-foliepose, krympet top, sugerør | orange sol, hvid script-skrift med blå kontur, smags-bånd |
| Cocio | lille brun glasflaske | brun/creme etiket, rød skrift |
| Faxe Kondi | grøn dåse | grøn/hvid, sportsgrafik |
| Monster | sort høj dåse | grønne kløer-mærker |
| Red Bull | slank blå/sølv dåse | to røde tyre, gul sol |
| Haribo | pose | gul/rød, guldbjørne |
| Nike / Air Force | sneaker i profil | swoosh som path |
| Louis Vuitton / Gucci | taske / bælte | monogram-mønster som tile-pattern |
| Rolex | ur | grøn skive, krone |
| Mercedes / BMW / Audi | bil i profil eller 2,5D (se scene-opskrifter §S) | Mercedes: ring + tretakket stjerne på gitteret og stående stjerne på motorhjelmen |

Regler:
- Lav produktet i flere lag (krop, tryk, glans, skygge), så det kan dreje: `scale(cos(th),1)` og highlight-stopperne flytter sig med `th`.
- Logoet er det ægte, som vektor (`maerker.py`), i mærkets farver eller i videoens materiale. (Erstatter "tegn vores egen udgave", brugeren 2026-12-23.)
- Bilmærket må sidde på bilen, når brugeren beder om det eller teksten nævner det (brugeren bad 2026-12-18 om "en Mercedes med Mercedes logoet"): emblemet sidder på bilen som på en rigtig bil, aldrig som et svævende logo eller en reklame.
- Produktet må aldrig fremstå som sponsoreret ("i samarbejde med", "ad"), og det må ikke vises i en nedsættende sammenhæng, der ligner en påstand om firmaet.
- Alkohol og tobak: vis dem kun, når teksten siger det, og uden at glorificere. Våben og stoffer tegnes bogstaveligt, når teksten siger det (brugerens ønske 2026-12-18, se SKILL.md §3), men stiliseret og uden at skud rammer mennesker.

## 5. Penge

- **Illustrerede danske sedler** (`NOTE` i `lyrik-showcase.html`): rød/pink 1000-kr-stil med guilloche, rosette og bro. Altid stiliseret og vist i bevægelse eller perspektiv.
  - Lav aldrig en flad, printbar 1:1-kopi af en rigtig seddel. Nationalbanken tillader kun gengivelser, der tydeligt adskiller sig (størrelse, påskrift, kun en del af sedlen).
- **Fotos af penge:** et CC-foto af sedler eller mønter i projektoren er fint (det er et foto af en bunke, ikke en kopi).
- **Tal-skilte** som i V3 ("38 LAPPER | 38.000 kr."): hvidt skilt med rødt tal, popper ind med backO.

## 6. Steder (København og Danmark)

- **Byen selv er aldrig et foto sat ind som baggrund** (brugeren). Byg den i stilens eget medie. 3D (`city()`) kun, når stilen er trukket som 3D, eller brugeren beder om det (2026-12-23).
- **Fotos af steder** (Nyhavn, Christiansborg, Rundetårn …) bruges kun som billede i billedet: i projektoren, i en ramme eller som postkort. Ton dem navy eller sepia, og læg korn på.
- **Tegnet:** skyline-silhuetten `kbh()` (Christiansborgs tårn, Marmorkirken, Børsens drage-spir) i noir, og Danmarkskortet `denmark()` (lon/lat).
- Allerede i `assets/`: `nyhavn1.jpg` (CC0) og `nyhavn2.jpg` (CC BY 2.0, ^Joe).
