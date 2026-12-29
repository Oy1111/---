# fedtstift/ : gul fedtstift på sort-hvide fotos

Et rigtigt sort-hvidt foto fylder skærmen, og **én pen tegner det, der ikke er der**. Strøgene er voksede, ru og levende (12 billeder i sekundet), de har skygge og lyser en smule op på fotoet omkring sig, og de kan løbe væk igen. Brugt i *Gul streg* (Benny Jamz, Kesi – Tjep, 2026-12-29).

![](../../../stile/preview/gul-streg.jpg)

## Det kan den

| Hvad | Sådan |
|---|---|
| **Én streg, der bliver tegnet** | `Tegning(strøg, t0, t1, b=10)`. Pennen bruger tid efter længden og slipper aldrig. `tegn(I, [T…], t, M)`, hvor `M` er kameraet |
| **Stregen løber væk igen** | `Tegning(…, ud=(u0, u1))`: forfra, som en slange. Sådan forsvinder pengene fra hånden på *tjep* |
| **Et rigtigt foto bliver til pennestrøg** | `traek.fra_foto(billede, maske, …)`: stregtegning, skelet og strøg i den rækkefølge, en pen ville tage dem. Se `eksempel/streger.py`. Færdige: `streger/` med jet, yacht, Mercedes, Rolex, 1000-kr.-seddel, bil og rapperen ved bilen. `hent(fil)` og `saet(S, x, y, b)` |
| **Former** | `ring`, `flueben`, `kryds`, `kruse` (overstregning), `boks`, `gnist`, `stjerne`, `hjerte`, `pil`, `krone`, `vinge`, `fart`, `traad`, `tusind` (1000-kr.-sedlen), `skriv('1.000.000', x, y, st)` i håndskrift |
| **Læg en tegning på en skrå flade** | `quad(S, h, fire_hjørner)` |
| **2,5D** | `billede(navn, M, Mf)`: figuren og baggrunden har hvert sit kamera, og `fg` tegner bag figuren |
| **Film** | `film(I, t)`: korn, mørke kanter. `laek(I, t, k, side)`: lyslæk, også som klip (filmen brænder over). `pisk` og `ryk`: hurtige panoreringer |
| **Kæmpeord i takt** | `slam(I, 'TJEP', t, (tre tider), til, størrelse, y, farver)`: samme ord slår tre gange, og farven skifter |

Pladerne er 1350 × 2400. Ved zoom 1 ses de midterste 1080 × 1920 (x 135–1215, y 240–2160). `net.py ud.jpg navn…` lægger et koordinatnet over, så stregerne rammer tingen på fotoet.

## I gang

1. `pip install opencv-python-headless skia-python onnxruntime torch scikit-image`. Modellerne lægges i `ARBEJDSMAPPE/../models/`: `birefnet.onnx` (klipper fri) og `sk_model.pth` (stregtegning, kun til nye strøg).
2. `python3 eksempel/hent.py ../fo` henter de 23 fotos. Skriv dine egne numre ind.
3. Fra arbejdsmappen: `plader.py` (foto til sort-hvid plade, udsnit pr. foto), `MOTOR=… bash maskealle.sh`, `bagom.py navn…` (baggrunden bag figuren), `streger.py` eller kopiér `streger/` til `st/`, og `bank.py` (Danske Bank på mobilen og sedlerne).
4. Scenerne i `eksempel/film.py`: `S` er listen med tider, `TX` er linjerne, `slams()` er de store ord, og `HV`, `RUL`, `KRUS` og `BRAND` er overgangene.
5. `ROD=ARBEJDSMAPPE ../vaerktoej/ark.sh film.py ark.jpg 6 30 90 …` til prøver, og `byg.sh film.py navn 1656` til filmen (cirka 3 minutter).

## Fælder

- **Tænk på hullet, før fotoet vælges.** De bedste billeder mangler noget: en tom hånd, en tom bænk, en fiskestang uden fisk, en tom side. Det er dér, stregen skal hen. Et foto, der allerede viser det hele, giver bare pynt.
- **Ret udsnittet, så tingen ligger under y ≈ 700.** Den øverste tredjedel er til teksten. `top` i `plader.py` gør fotoet mørkere deroppe.
- **Gule ord på gule streger drukner.** Er der meget gult bag ordet, så gør ordet creme, eller flyt stregen ned.
- **Mange tegnede sedler på én gang bliver til rod.** Én seddel pr. *tjep*, som flyver ud mod os, kan læses. Ti kan ikke.
- **Tallet på kontoen skal væk, når pengene er gået.** Først stod millionen der stadig, og så gik joken tabt. Nu er 12,50 kr. det eneste, der står tilbage.
- **Den gamle linje lå som en skygge under den nye**, når scenen klippede hårdt og begge stod samme sted. Tiden står i `HAARDT`, og så er den gamle væk i selve klippet.
- **Ét stort slør på et ord, der flyver ind, bliver til klodser.** Tre små efter hinanden bliver blødt.
- **Omridset af en yacht tog havnen med.** Lav masken på et tættere udsnit.
- **Klip fri i én proces pr. billede** med `enable_cpu_mem_arena=False`, ellers løber hukommelsen tør på 15 GB.
- **`look_tjek.py` siger "for lidt ro"** på grund af kornet. Se selv efter.
