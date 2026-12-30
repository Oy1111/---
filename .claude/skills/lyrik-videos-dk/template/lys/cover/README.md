# cover/ : coveret bliver hele verdenen

Brugerens reference 2026-12-30: **Molo, Benny Jamz – Udsigt**, 28 sekunder. Coveret er et turkist hav set lige oppefra med en træbåd og fire jetskier. Videoen er **det samme hav hele vejen**, og alt i den er taget fra coveret. Brugeren: "så den laver stil fra sang coveret ligesom her".

![](proeve.jpg)

(Vores eget prøvebillede, bygget med `cover.py` af coveret alene. Lagt ved siden af referencen er de to ens i sted, størrelse, bund og skum.)

## Sådan er referencen bygget

| Princip | I Udsigt |
|---|---|
| **1. Coverets bund er verdenen** | det turkise hav med mørke tangpletter fylder skærmen i hver eneste scene. Ingen anden verden kommer ind |
| **2. Coverets ting er hovedpersonerne** | træbåden og jetskierne spiller alle roller. Rytteren med orange vest er "jeg", de blå og sorte er de andre |
| **3. Coverets materiale er skriften** | kølvandet skriver UDSIGT, FINAYO, BENNY JAMZ, spørgsmålstegnet, ringen, Louis Vuitton-mønsteret og Stone Islands mærke |
| **4. En ting er et bogstav** | båden er I'et i UDS**I**GT |
| **5. Samme sted, nye vinkler** | lige oppefra, vandret med horisont og sol, bagfra, forfra i flok, under vandet, i tåge, over skyerne. Farven er den samme, så det føles som ét sted |
| **6. Coverets farver, og én fremmed** | alt er turkis, hvidt og orange. Kun Valentino er rød, og derfor husker man det |
| **7. Hver linje er en handling med tingene** | *ti gram til hovedet*: jetskien flyver over skyerne · *gør det svært at se*: tåge · *jeg er vågn'*: den vælter og dukker op · *har fortalt dig prisen*: et prisskilt på en snor, 9.99█ kr. · *hvad vil de nå?*: hele flokken kommer imod os · *viser dem vejen*: én foran, resten følger efter · *lig'som Sivasito*: 3, 5, 7, 13 striber · *de vil ikk' se dig op*: bådene ligger som et låg over ham under vandet · *VVS*: en boble bliver til en diamant, og diamanterne bliver til en kæde om båden |
| **8. Loopet er coveret** | den slutter, hvor den begyndte: båden midt i, og jetskierne skriver UDSIGT igen. LIKE / FØLG / ØNSK NÆSTE SANG er skilte på vandet, som skummet skyller væk |

**Mål i px (1080 x 1920):** lille linje 78 px høj ved y 340-440, nøgleord 100-130 px ved y 480-650, skumordet 390 px højt ved y 690-1080 i hele bredden. Rund, fed grotesk i hvid, som bliver en anelse grå nedad, med en blød skygge. Ordene toner ind ét ad gangen, og hele linjen bliver grå, før den går. Sangens navn i en lille pille ved y 1388 de første 4 sekunder. Vandmærket ved y 1445.
**Tempo:** en ny scene hvert 1,0-1,8 sekund. **Overgange:** en væg af skum fejer hen over billedet, kameraet styrter ned i vandet, zoom gennem stjernen, tåge, prisskiltet slår op i linsen, boblen. Næsten alle er lavet af coverets eget materiale.

## Sådan gør du med en ny sang

1. **Hent coveret i 1000 px:** `python3 stile/link.py LINK mappe`. Er linket en musikvideo, så find singlen på Deezer: `https://api.deezer.com/search?q=artist:"NAVN" track:"TITEL"`, feltet `album.cover_xl`.
2. **Skriv fire lister fra coveret, før du vælger idé:** *ting* (hvad kan flytte sig?), *bund* (hvad står de på?), *materiale* (hvad kan man skrive med: skum, røg, sne, blod-rød maling, støv, lys, stof, hår?), *farver* (2-3 og én accent).
3. **Passer coveret?** Det skal have mindst to af de fire. Er det kun et ansigt eller ren tekst, så brug "farverne" eller "som en ting" i stedet.
4. **Find hovedordet, og lad en ting fra coveret være et af bogstaverne.** Det er første og sidste billede.
5. **Lav tabellen: linje → handling med coverets ting → vinkel.** Skift vinkel mindst hver anden linje. Rigtige fotos af samme slags sted (Pexels, Poly Haven) giver de vinkler, coveret ikke har. Farv dem, så de rammer coverets middelfarve.
6. **Mærker i teksten bliver lavet af materialet** (de ægte logoer fra `maerker.py` som maske til `cover.skrevet`), eller de er den ene fremmede farve.
7. **Læg et prøvebillede ved siden af coveret.** Ligner de ikke samme sted, så ret farve og lys først.

## Værktøjet

```bash
python3 cover.py ting cover.jpg mappe "baad=442,272,555,620" "ski=812,380,860,462"     # hver ting fri med gennemsigtig bund. Boksen skal gå tæt om tingen
python3 cover.py bund cover.jpg mappe 1300 2200 "titel=420,40,580,80" "baad=430,265,640,640" …   # bunden som en stor flade uden ting og tekst, 5-10 sekunder
LYS_ROD=mappe python3 proeve.py ud.png                                                  # prøvebilledet herover
```

| Funktion | Hvad |
|---|---|
| `ting(C, boks)` | klipper fri. Ligger der bund i kanten, så gør boksen smallere. Skygger skal ikke med, de laves med `skygge_af` |
| `bund(C, hul, w, h)` | syr stykker af coveret sammen, hvor de ligner hinanden. God til vand, asfalt, stof, himmel, papir, græs, sne. Ikke til rum og ansigter |
| `skrevet(maske, farve, ru, frem)` | gør ord, mærker, streger og ringe til materialet: flosset kant, stænk og et svagt skær. `frem` 0-1 skriver fra venstre. Skum: hvid. Røg: grå med større `ru` og `bred`. Sne, sand, støv: mindre `ru` |

**Fælder:** smalle, høje bogstaver (`barlow-condensed-800` strakt til .60) kan læses i skum, fede og brede flyder sammen. Hold ordet inden for x 40-1040. Bokse om kølvand og skygger skal med i "væk"-listen, ellers kommer de igen i bunden.

**Må ikke:** navn, logo eller figurer fra den, der lavede referencen. Coveret tilhører kunstneren og pladeselskabet, så det bliver ikke lagt i repoet, og det bliver sagt til brugeren. Våben på et cover (som riflen her) er ikke en ting, videoen skal bruge. En nøgen person på et cover vises aldrig råt. Rigtige menneskers ansigt, krop og handling ændres ikke realistisk.
