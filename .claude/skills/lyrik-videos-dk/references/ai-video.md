# Klip i videoen: musikvideoen først, AI-video til resten

Brugeren 2026-12-31 lige efter midnat, med fem referencer (Oke, Mocro Maniacs, Udsigt, Frk. Escobar, Top Boy):

> "kan du ikke gøre så den også kan generare ai videoer … så den altid generere videoer hvis den har brug for det … gør så den ikke bruger såën videor men så den bruger også videoer fra musikvideoen hvis sangen har musikvideo ligesom på de her så har han sendt fx et billede af rapperen"

"Såën videor" er læst som de gamle arkivfilm i *Hverdagsting*, som blev sendt lige før. Det er en tolkning, og den er sagt til brugeren.

## 1. Hvad tager man hvornår

| Linjen skal vise | Tag |
|---|---|
| Rapperen, holdet, stemningen | **klip fra sangens musikvideo** (§2). Ellers pressefoto og covers (`stile/rapper.py`) |
| En ting med et mærke (Rolex, Mercedes, Netto) | den ægte ting fra `template/ting/`, eventuelt som **startbillede** til et AI-klip |
| Et sted, vejr, en bil, der kører, ild, røg, vand, en by oppefra | **AI-klip** (§3) |
| Noget, der ikke findes i virkeligheden | AI-klip eller en Blender-ting |
| Danske penge | `seddel.py` og `moent()`. Aldrig AI: modellen digter sedlerne |
| Ord, tal, logoer, skilte | altid egen skrift og `maerker.py` ovenpå. AI skriver volapyk |
| Gamle arkivfilm | **kun** når brugeren siger "Oplysningsfilmen" eller selv beder om gammel film |

I en hel video på 55 s: 3-6 steder med rapperen fra musikvideoen (når den findes) og **3-8 AI-klip på 1-3 s**, dér hvor de gør en linje stærkere. Skal ingen linje bruge et, så lav ingen. Alt får samme farver, korn og lys, så man ikke kan se, hvor det ene holder op.

## 2. Rigtige klip fra musikvideoen

```
python3 stile/musikvideo.py "Kunstner - Titel" mappe      # finder selv sangens video, ellers kunstnerens andre
python3 stile/musikvideo.py --fil video.mp4 mappe         # når brugeren har sendt den
```

- Det er Apples officielle smagsprøve: **30 sekunder i op til 1080p**, uden login. `mv1_ark.jpg` har ét billede pr. klip med tiden på, `mv1_klip.json` har start, slut, bevægelse og lys.
- Prøvet 2026-12-31: Branco & Gilli, Shooter Gang, Benny Jamz, Lamin, Noah Carter og Node har musikvideoer dér. D1MA gav ingen. Apple svarer 403, når man spørger for hurtigt, så vent lidt og prøv igen.
- YouTube beder om login herfra. Gå ikke uden om det. Er de 30 sekunder ikke nok, må brugeren gerne sende videoen som fil.
- **9:16 af 16:9:** find ansigtet (`rapper.ansigter`) og beskær om det, klip personen fri (`rapper.fri`), eller læg hele billedet ind i en ting: et tv, en bagrude, et spejl, en plakat, en filmstrimmel.
- **Vis det som et billede i videoens verden**, ikke som et råt klip oven på: samme tofarvede tone, korn og kant.
- Slørede og maskerede ansigter forbliver slørede og maskerede. Klip med våben eller stoffer bruges ikke sammen med en rigtig persons ansigt.
- Filerne ligger i scratchpad og lægges aldrig i repoet. Rettighederne er kunstnerens og selskabets: sig det i én linje, når videoen sendes.

## 3. AI-video, lavet på maskinen

```
python3 stile/ai_video.py plan.json mappe        # i BAGGRUNDEN, så snart scene-planen er skrevet
```

Modellen er LTX-Video 2B 0.9.8 (åbne vægte). Den er gratis og kræver ingen konto. Værktøjet henter alt selv, gør klippet skarpt til 1080x1920 i 30 billeder/s og lægger et ark ved siden af hvert klip.

**Målt 2026-12-31 på 4 kerner:** modellen hentet på 29 s (16 GB, skal have 18 GB ledig plads). Et klip på 1,9 s tager 116 s at lave og 54 s at gøre skarpt, altså knap 3 minutter. Seks klip er ca. 17 minutter i baggrunden. Kør kun ét ad gangen: den bruger alle kerner og 11 GB hukommelse, så lav prøvebilleder imens, og vent med hele filmens render. Wan 2.2 5B er prøvet: over 7 minutter for ét klip på 2 s, så den er valgt fra. Ingen lyd i klippene.

**Prompten** er på engelsk og siger i den rækkefølge: hvad der er i billedet, hvad der sker, stedet, lyset, kameraet, "cinematic, realistic, 35mm film". 50-80 ord. Én handling og én kamerabevægelse. Samme lys og farver i alle klip i videoen.

**Det kan den:** biler, gader, blokke, regn, våd asfalt, neon, røg, tåge, tunneler, skov, hav, ting på et bord, langsomme kamerature.
Prøverne (øverst en bil fra ren tekst, midt et rigtigt gadefoto gjort levende, nederst en blok fra ren tekst): `ai-video-proeve.jpg`.
**Den gør ikke altid det, man beder om:** "vinduerne tænder ét ad gangen" blev til en blok, der bare stod der. Det, der skal ske præcis på ordet, laver vi selv ovenpå.
**Det kan den ikke:** mennesker tæt på, hænder, dans, tekst, tal, sedler, hurtige bevægelser. En "kvinde af grøn ild" blev en nøgen mannequin og røg ud. Figurer af ild laves i egen motor (skillet groen-ild-lyric-stil), og mennesker højst langt væk, bagfra eller som silhuet.

**Ret det altid bagefter, i egen motor:**
- logoet på bilen er næsten rigtigt, men skævt. Læg det ægte ovenpå fra `maerker.py`, og følg det med `cv2.calcOpticalFlowPyrLK`;
- nummerplader, skilte og al skrift er volapyk. Dæk dem med egen plade (`bil.py`), egen skrift, eller beskær dem væk;
- fladerne bliver lidt glatte. Videoens eget korn (`lys.py`) ovenpå skjuler det og binder klippet sammen med resten.

**Det bedste greb: gør et rigtigt foto af et sted levende.** Gadefotoet `template/ting/billeder/gade-nat.jpg` som `start` blev til en rigtig optagelse: kameraet gled frem, en bil kørte, og en mand gik over pladsen, og huset holdt sin form. Så er Nørrebrogade den rigtige Nørrebrogade. Hent fotoet, og sæt det ind. Startbilledet skal have dybde og lys. Et fladt produktfoto er ikke godt: et Rolex på sort gav næsten ingen bevægelse, der voksede orange visere frem, og den lille skrift flød ud. Ting med mærker bliver i egen motor (`udklip.ting`, `maerker.drej`).

**Faste grænser**
- Aldrig AI-klip af rapperen eller andre rigtige mennesker, heller ikke med deres foto som startbillede. Ansigt, krop og handling på rigtige mennesker ændres ikke.
- Aldrig nøgne eller sexede billeder. Aldrig våben eller stoffer i hånden på en rigtig person.
- Se hvert ark i stor størrelse. Er formen forkert, så skift `seed` eller prompt. Et halvgodt AI-klip er værre end et godt foto.
- **Sig det til brugeren, når videoen sendes:** "Der er AI-klip i, så slå *AI-genereret indhold* til i TikTok, når du lægger den op." TikTok kræver det for realistiske AI-klip, og modellens licens kræver, at det bliver sagt.

## 3b. AI-billeder, lavet på maskinen (plader, lag og startbilleder)

```
python3 stile/ai_billede.py plan.json mappe      # [{"navn","prompt","b","h","seed","ref"}], i baggrunden
```

FLUX.2 klein 4B (Apache 2.0, gratis, ingen konto). **Et stillbillede er tit bedre end et AI-klip:** det er skarpt, holder formen, og kameraet, lyset og alt det, der sker på ordet, laver vi selv ovenpå. Hele *Uden chauffør* er bygget sådan: 20 plader og 6-7 klip.

- **Målt på 4 kerner:** 768x1344 tager 90 s + 14 s, 640x1120 50 s + 9 s. Med et `ref`-billede 150-170 s. Teksten regnes ud én gang (2-4 s pr. prompt). Modellen fylder 16 GB. Alt andet, der regner samtidig, gør den dobbelt så langsom.
- **Grøn rude.** Skriv "the windshield glass is a flat solid pure chroma green surface" (eller spejlet, skærmen, displayet, ruden). Så skæres den ud af sig selv (`plade()` i `template/lys/chauffoer/motor.py`), og en gade, et musikvideoklip eller et tegnet skærmbillede lægges bag med rigtigt perspektiv. I meget mørke billeder bliver det grønne for mørkt til at finde. Så tegnes ruden som en polygon (`amg.py`).
- **Ret i et rigtigt foto med `ref`.** "Remove the steering wheel completely … keep everything else exactly identical" gav brugerens egen Mercedes uden rat, med instrumentet malet færdigt bagved og resten på pixel. "The same car interior, now at night in a tall vertical picture" gav den samme kabine i 9:16 om natten. Så er rattet et lag, der kan dreje.
- **Mærker er altid falske eller skæve.** AI'en gav rattet en opdigtet stjerne, og det så brugeren med det samme (2026-12-31). Begynd med et foto af den rigtige ting som `ref`, og læg det ægte mærke ovenpå fra fotoet eller `maerker.py`. Se hvert billede igennem for mærker: rat, kasket, flaske, gitter, skilte.
- **Lad den øverste tredjedel være mørk** ("vertical composition, the upper third is dark ceiling"), så står teksten altid rent.
- Skriv samme lys i alle prompts ("faint magenta light from the left and warm golden light from the right, very dark, 35mm film grain"), så hører billederne sammen. Slagene og farveskiftene lægges på bagefter (`lys()`).
- Pladerne gøres dobbelt så store med realesr (`plader.py`, 4-5 s stykket), så kameraet kan gå tæt på.

## 3c. Et menneske, der ikke ligner AI (brugeren 2026-12-31: "så det ikke ligner ai")

En AI-video af et menneske eller et dyr tæt på kan altid ses. Det her kunne ikke:

1. **Ét billede med `ai_billede.py`, set bagfra eller fra siden.** Prompten er skrevet som et dokumentarfoto: "Candid documentary photograph shot on a Sony A7S III with a 35mm f/1.8 lens at ISO 6400, available light only, natural skin with pores and stubble, real fabric creases and lint, slight sensor noise, no retouching". Giv `ref` med pladen, så bilen er den samme. Lav to eller tre, og tag den, hvor hænderne er rigtige (134 s pr. stk. på 704x1232 med `ref`). Personen er opdigtet, aldrig en rigtig.
2. **Skær ruderne ud, og læg en RIGTIG optagelse bag.** Pexels har dem gratis: websøg "pexels video …", tag tallet sidst i adressen, og hent `https://videos.pexels.com/video-files/ID/ID-hd_1920_1080_30fps.mp4` (eller 25, 24, 50, 60 fps og 1080_1920). Gør den uskarp med en rund kerne på det lineære lys, så lygterne bliver til runde pletter som i et rigtigt objektiv.
3. **Bevægelsen er vores egen, på fotoet** (`_boej` og `ny_chauffoer` i `chauffoer/eksempel/film.py`): hovedet synker 3 grader på ordet, skuldrene løftes 3 px, hænderne retter rattet 2-3 grader, kameraet ryster 2 px, og gadelygterne stryger hen over ham forfra og bagud.
4. **Hold det mørkt.** For meget lys på huden gav den glatte AI-hud. Fjern kun støj i mørket, og lad porer og skægstubbe være.
5. **Mærket på rattet er altid opdigtet.** Læg det ægte fra fotoet ovenpå, i rattets vinkel.

Hele fotos af rigtige chauffører findes også, men i andre biler og forfra, så de passede ikke ind i brugerens Mercedes.

## 4. Endnu flottere AI-klip: Higgsfield (kræver, at brugeren selv slår det til)

- Brugeren har en gratis konto med 10 credits (2026-12-30). Den forbindelse, der er her, kan kun læse. Den fulde lægges til af brugeren selv på https://higgsfield.ai/mcp?tab=claude
- Kig efter et værktøj, der kan generere video, i starten af hver video. **Findes det:** tjek saldoen først, og brug det til de 1-3 vigtigste klip (start- og slutbillede, 9:16, uden lyd). Resten laves på maskinen. **Findes det ikke:** lav dem alle på maskinen, og nævn det ikke igen.
- Køb aldrig credits, og bed aldrig om nøgler i chatten.

## 4b. Sådan laves hver af de fem (brugeren spurgte "så nu kan den lave såen noget?" 2026-12-31)

| Reference | Her ligger det | Rapperen |
|---|---|---|
| JOSVA, Omar – Oke | `template/lys/chauffoer/`: AI-plade i lag, lys i to farver på slagene, lyset ud på nøgleordet | bakspejl, rude, eller et foto i lag |
| Mocro Maniacs | `template/lys/de16/r06_billedbogen.py` med AI-billeder som sider | klip fra musikvideoen |
| Molo, Benny Jamz – Udsigt | `template/lys/cover/` | coverets egne ting |
| Frk. Escobar | `template/lys/de16/r15_groenild.py`. Ild og mennesker tegnes selv, ikke med AI | silhuet i ild |
| Node – Pull Up (Top Boy) | `template/lys/fotokopi/` | pressefoto og musikvideo som revet fotokopi |

Målt på *Oke* og brugt i *Uden chauffør*: billedet er næsten sort (gennemsnit omkring 0,1), magenta kommer fra venstre og guld fra højre, lyset slår på hvert slag og bytter side, det går helt ud på det vigtigste ord, og teksten er en lille linje og så ét kæmpe nøgleord i creme Anton i øverste fjerdedel.

## 5. Hvad der er AI i de fem referencer

Det kan ikke bevises ud fra billederne, så det her er, hvad de ligner:

| Video | Ser ud til at være AI | Rigtigt | Egen grafik |
|---|---|---|---|
| JOSVA, Omar – Oke | hele billedet: en fyr bagfra foran et koncertpublikum. Ét billede i lag, som kameraet kører ind og ud i | – | trøjens tekst, lyskegler, der følger slagene, og lyset, der går ud på "ensomheden" |
| L.O.C. – Frk. Escobar | tændstikken, kvinden af grøn ild, manden af kul og gløder, spejlgulvet | – | skriften |
| Molo – Udsigt | jetskier forfra, under vand og i luften | havet og båden fra coveret | skummet, mærkerne, skriften |
| Ski Euro – Mocro Maniacs | hænder, løver og figurer i papirklip | fotoet af rapperen i starten | den røde tråd, 1000-kr.-sedlen, skriften |
| Wesmo – Top Boy | – | rapperens foto, måske også mikrofonen og pladespilleren | halvtone, revet papir, masken |

**Grebet at tage med:** ét stærkt billede bærer længe, når det ligger i lag. *Oke* er ét billede i 35 sekunder: personen, publikum og lyset er hver sit lag, kameraet kører, og lyset spiller sangen.
