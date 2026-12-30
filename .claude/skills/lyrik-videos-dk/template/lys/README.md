# Rigtige billeder og rigtigt lys: motoren til den rigtige stil

Lavet 2026-12-24, fordi brugeren skrev om de flade idéer: "det er ikke den rigtige stil … det ligner ikke det samme", og bad om stile som i referencerne: rapperens fotos og musikvideo, rigtige ting, og nogle gange én ting fra Blender. **Begynd her, når en ny video skal bygges.** Motoren giver lampe, skygger, korn, mørke kanter og den rene skrift, så billedet ligner noget, der er filmet. Idéen skal stadig være ny og komme fra sangen.

![](../../stile/seks-nye-stile.jpg)

Brugeren har fået de seks som ét klip (36 s) med numre. Siger de "brug nummer 3", "stil 3" eller "brug TV-muren": `python3 stile/vaelg_stil.py --brug "nummer 3"`.

| Nr. | Navn | Sang | Idéen | Det rigtige i billedet | Blender |
|---|---|---|---|---|---|
| 1 | **Mørkekammeret** | Ukendt Kunstner – Jesu Blod | "Vende min sjæl på vrangen": fotoet ligger i fremkalderen som negativ, og på *vrangen* bliver det vendt. På *scenen* tændes det hvide lys som et spot | pressefotoet, en bakke, metalbord, væske med bølger | nej |
| 2 | **Køleskabet** | Benny Jamz – Kold Sport | Holdsport = elleve kolde Faxe Kondi som holdfoto, med anfører og rygnumre. Rim på *kold*, isen springer på *topform*, B-holdet ligger bulet på hylden under, og bolden stopper døren på *stop'* | dåsernes ægte logo, coveret som magnetfoto, huskesedlen, dug og rim | hylden og dåserne: fire stillbilleder |
| 3 | **TV-muren** | Sondergaard – Chat Freestyle | Hele Danmark ser med: chatten ruller på gamle fjernsyn, tælleren løber, og på *mig* bliver de syv skærme til hans ansigt | fotos og covers af ham, bykort, sne og striber | fjernsynene: ét stillbillede og ét lag lys pr. skærm |
| 4 | **Vandpytten** | D1ma – Moonlight | Alt ses som spejling i våd asfalt. Månen danser på slaget, telefonen *ringer*, så der kommer ringe i vandet, og et vindue tændes på *derhjemm'* | asfalt, en gade om natten, månen, coveret på en iPhone | nej |
| 5 | **Sandet** | Gilli, Kesi, Sivas – Rica | Et flys skygge suser over stranden på *fart på*, og et boardingkort lander for hver by | sand, palmeskygger, polaroids af de tre, Avianca og Aeromexico | nej |
| 6 | **Søgelyset** | Ukendt Kunstner – Mand over bord | Sort hav om natten, og en lyskegle leder. *Sorger* flyder og synker, og redningskransen lander på *bord* | havet (rigtige bølger), kransen, linen | kransen og huen: 63 billeder |

**Syvende sted, hele videoen:** `skygge/` er sollys på en væg med hænder, hoveder, palmer, vinduer, persienner og ting, som skyggerne kan røre ved (Skyggehånden, Hajde, §AW). Se `skygge/README.md` og `skygge/oversigt.jpg`.

**Ottende sted, hele videoen:** `opslag/` er papir på en mur om natten: ark, der smækkes op, vendes, brænder, krølles, får huller og blæser væk, og strimler, der rives af (Opslaget, ABG, §AX). Se `opslag/README.md`.

**Niende sted, hele videoen:** `magnet/` er 170.000 jernspåner på et sort bord med en rød magnet: fotos, biler, dyr og ord samler sig af spåner, og rigtige ting ligger ovenpå (Magneten, Come my Way, §AY). Der ligger også ting klippet fri til alle stile: håndjern, kromkranie, stopskilt, stilet, redningskrans, galakse, æsel og en galopperende hest. Se `magnet/README.md` og `magnet/oversigt.jpg`.

**Tiende sted, hele videoen:** `rundt/` er runde ting i skarp sol lige oppefra, der ruller, vender og hældes over i hinanden (En omgang til, Søndagsbarn, §AZ). 37 ting ligger færdige i to slags lys: Rolex, Canon-linse, stråhat, parasol, Cadillac-fælg, vinglas, Moët, pandekager, Roomba, Jacuzzi, badeand, ring, vækkeur, diskokugle, buket m.m. Se `rundt/README.md`.

## I gang

```bash
cd .claude/skills/lyrik-videos-dk
python3 template/lys/hent.py mappe tex:asphalt_02:4k                      # materialet, kun første gang
LYS_ROD=mappe python3 template/lys/eksempel/start.py foto.jpg ud.png      # et foto på asfalt under en lampe, med skrift. Kopiér den, og byg videre
```

| Trin | Kode | Det gør den |
|---|---|---|
| Materialet | `M = Mat('asphalt_02', 1.6)` | farve, normaler, ruhed og højde fra et ægte materiale |
| Lyset | `L = flade(M, [Lampe(x, y, højde, farve, styrke, rækkevidde), …])` | fladen set lige oppefra. Styrke 1-1,5 er nok |
| Skyggen | `L *= (skygge_af(a, 5, 8, 5, .5) * skygge_af(a, 26, 40, 30, .7))[..., None]` | én smal og én blød skygge. `skygge_af` giver det lys, der er **tilbage**, så der ganges |
| Tingen | `L = laeg(L, billede, a, x, y)` | foto, logo eller Blender-ting lagt ovenpå (regnet om med `lin`) |
| Kameraet | `I = fremkald(L, t, eks=1.1, vig=.8, tone=…)` | filmkurve, glød, korn, mørke kanter, farvetone |
| Skriften | `I = skrift(I, stak(196, dict(ord=[('DET', .2)], st=112, til=2.), dict(ord=[('MIG', .6)], st=330, til=2., ind='slag', venter=0)), t)` | en lille linje og ét kæmpe nøgleord. Tallene er ordtiderne |
| Det faste | `vandmaerke(I)`, `maerkat(I, 'POV: …', t)`, `gem(I, fil)` | vandmærket, noten og filen |
| Overgange | `crt_sluk`, `sne`, `lodret`, `lysind` og funktionen `billede` i `samlet.py`, `whip` i `lys.py` | fjernsynet, der slukker, sne på skærmen, rap med kameraet, skygge ind over, og lys lige i linsen (den kan loope) |

- **Materialerne:** `python3 hent.py mappe tex:asphalt_02:4k acg:Metal009 hdri:hansaplatz model:lifebuoy:2k` (Poly Haven og ambientCG, CC0). `eksempel/materiale.py` henter alt til de seks. Kig efter flere på polyhaven.com/textures.
- **Fotos af rapperen:** `python3 stile/rapper.py "Navn" mappe/rap/kortnavn --link LINK`.
- **Prøvebilleder:** `LYS_ROD=mappe python3 eksempel/still.py s4 1.0 1.9` skriver `mappe/st/s4.png` (0,5-3 s pr. billede).
- **En scene er en fil** med `SEK`, `START`, `bag(rute)` og `billede(t, V, ren=False)`. `eksempel/samlet.py` sætter dem sammen med overgange. Seks sekunder bliver renderet på 1-4 minutter med tre processer.
- **Blender-tingene** ligger færdige i `eksempel/plader/` (fjernsyn og køleskab). Kransen laves med `ring.py 0 1` (63 billeder, ca. 12 minutter). De andre: `tvmur.py amb lys uv` og `koel.py hold|kap|rim|kaprim 100 22` (2-6 minutter pr. billede).

## Sådan ligner det noget, der er filmet

1. **Én lampe med et sted og en højde.** Lav lampe = lange skygger. Et koldt, svagt lys fra den anden side gør skyggerne blå i stedet for sorte. Tænd, sluk eller flyt lampen på nøgleordet.
2. **Alt kaster skygge på det, det ligger på:** en smal, mørk skygge helt tæt på og en bred, blød længere væk. Skyggen fjerner lampens lys, men ikke lyset fra himlen (se `SOLSAND` og `RUM` i `s5.py`).
3. **Regn i lineært lys**, og lad `fremkald` lave billedet til sidst. Så brænder det lyse blødt ud, og tingene hører sammen.
4. **Korn .045 er nok.** Referencerne har mindre korn, end man tror.
5. **Teksten er ren:** Anton i creme, en lille linje på 112 og ét nøgleord på 300-360 i øverste tredjedel. `skrift` giver den lidt papir og en skygge på scenen. `lys=` lader scenens lampe falde på bogstaverne.
6. **Fotoet af rapperen er en ting i scenen:** et print, en polaroid, en skærm, et magnetfoto. Han er aldrig sat ind i stedet eller handlingen.
7. **Én Blender-ting som lag:** render den for sig med dybde og samme kamera og lys, og læg den ned i scenen (`ringlag.py`). Skærme renderes sorte med ét lag lys pr. skærm og et uv-kort, og så kan alt vises på dem (`tvmur.py` og `s3.py`).
8. **Kør look-tjekket.** De seks ligger på 0,26-0,43 i "lys og skygge", referencerne på 0,42 og de flade idéer på 0,13.

## Rettet undervejs (gør det rigtigt fra starten)

- **Huse i en vandpyt smelter**, når bølgerne er ens for alt. Husene spejles roligt (`spejl(.36)`), og kun månen danser (`.62`).
- **Et ansigt over flere skærme** kan først kendes, når øjnene ligger på hver sin øverste skærm. Det samme med et Danmarkskort: ét kort med bynavn pr. skærm er bedre end ét kort over syv.
- **En hvid hat set oppefra er en hvid klat.** Vip den 36° mod kameraet, og gør båndet højere.
- **Ting, der flyver ind foran søgelyset, bliver sorte.** Giv dem et svagt lys fra kameraets side.
- **Dåser og flasker:** logoet skal vende rigtigt mod kameraet, og lampen skal halveres, ellers bliver hele køleskabet hvidt.
- **Tekst på både lyst og mørkt:** tegn den i to farver, og vælg efter lyset bag hvert punkt (`L_LYS` og `L_MORK` i `s2.py`).
- **Blenders EXR med flere lag er delt i flere dele.** `ringlag.hent` læser dem alle.
- **Den forrige linje skal være væk 0,1 s, før den næste kommer**, ellers står ordene oven i hinanden.

Månekortet er fra Solar System Scope (CC BY 4.0). Resten af materialet er CC0. Logoer og fotos tilhører mærkerne, fotograferne og pladeselskaberne.
