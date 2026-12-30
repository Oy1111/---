# Færdige ting til videoerne

**Udseendet** (blæk, prikker, fotokopi, ensfarvet, tavle, film, dørspion, kontaktark) ligger ved siden af i `../look/README.md`. Her er **tingene**, der bliver sat ind i det.

Alt her er tegnet i skia og numpy, kan bruges i enhver scene, og er rene funktioner af tiden `t` i sekunder. Lærredet er 1080 x 1920. **Mærkerne er de ægte** (brugeren 2026-12-23 kl. 21.32: "altid rigtige mærker/logoer … på alle ting").

```python
import sys; sys.path.insert(0, '.claude/skills/lyrik-videos-dk/template/ting')
from faelles import *                      # W, H, P, rekt, sti, tekst, laeg, fjeder, blod, ud ...
import maerker, udklip, oppefra, skaerme, bil, automat, seddel, skilte, papirer
S = skia.Surface(W, H); c = S.getCanvas()
bil.koer_ind(c, 'papir', t, 12.40, 540, 1500, 900, maerke='mercedes')      # helt fremme og lygterne blinker præcis på 12,40
skilte.paa_pind(c, skilte.butik('LIDL'), 700, 1750, 420, t, 14.10)          # skyder op på 0,17 s på ordet "Lidl"
automat.haev(c, 540, 960, 900, t - 16.0, beloeb=5000)                       # kort ind, pinkode, beløb, fem tusindlapper ud
```

Se det hele på ét ark: `eksempel/proeve.jpg` (30 s, to billeder i sekundet). Koden er `eksempel/proeve.py`, og `python3 eksempel/proeve.py ark ark.jpg 1 4 7 10 13 16 19 22` tegner udvalgte tider igen. Resultater gemmes i `/tmp/ting-gem` (`TING_GEM` bestemmer hvor), så flere processer deler dem.

## Mærker og ægte ting

| Fil | Hvad | Prøv |
|---|---|---|
| `maerker.py` | 248 ægte logoer i mærkets farver eller i alle materialer, drejende i 3D, eller som en væg, der ruller | `logo(c, 'gucci', x, y, b, 'broderi')` · `drej(c, 'bmw', x, y, b, 90 * t, 'krom')` · `vaeg(c, ['prada', 'dior'], t, T=4)` · `ark_over('ark.png')` |
| `udklip.py` | brugerens egne ting klippet ud: Mercedes, BMW, Rolex med rigtige visere, Nokia 3310 med egen tekst, iPhone, hævekort, mønter, maske, seddelbundt. 12 stile til fotos | `ting(c, 'mercedes', x, y, b, mat='halvtone')` · `ur(c, x, y, b, (23, 45), sek=t)` · `nokia(c, x, y, h, ['HVOR ER DU'])` · `kort(c, x, y, b, grader, 'danske-bank')` · `moentregn(c, t)` |
| `oppefra.py` | **79 ting fotograferet lige oppefra i seks lys**: Mercedes-nøgle, Tuborg (askebæger, kapsel, tændstikker), Jack Daniel's, Tanqueray, Coca-Cola, Capri-Sun, ølkrus, vinglas i fire vinkler, Nike-sko, myg, snemand, redningskrans, ror, kompas, lommeur, lighter, pilleglas, stetoskop, en hånd der peger … De får rigtig glans og skygge fra den lampe, du giver dem | `tegn(c, 'krus', x, y, b, rot=12, lampe=(700, 600, 900))` · `lager('noegle')` til en numpy-motor · se `oppefra/ark.jpg` |
| `oppefra.py` (nye 2026-12-25) | Richard Mille, nøgler med ægte mærke (`n_jeep`, `n_lambo`, `n_ferrari`, `n_porsche`, `n_bmw`, `n_bentley`), `kumme` (toilet), `musefaelde`, `badeand`, `piskeris`, `skaal`, `pose`, `container` (Maersk), `seddelbundt` (100.000 kr.), `hundetegn`, `sovemaske`, `mundbind`, `skimaske`, `troeje` (Off-White), `hvidloeg`, `hjerte`, `kuffert_lukket`, `display` | `oppefra.tegn(c, 'badeand', 540, 1300, 420)` |
| `oppefra.py` (nye 2026-12-29) | `ipod` (sort skærm, som du selv tegner på: midte og mål står i `template/lys/ledning/st/ting_l.py`), høretelefonerne `prop_l` og `prop_r`, `jack`, `paere`, vielsesringe i hvidguld `ring_a` og `ring_b`, `knap` og `nitte` fra et par jeans | `oppefra.tegn(c, 'prop_l', 540, 900, 160, rot=20)` |
| `skaerme.py` | telefonens skærm: låseskærm, sms, opkald, MobilePay, Danske Bank, Instagram, Spotify | `udklip.iphone(c, x, y, h, lambda c, w, h: skaerme.sms(c, w, h, 'Bror', [(0, 'dem', 'hvor er du?'), (.8, 'mig', 'nørrebro')], t))` |
| `bil.py` | bilen tegnet forfra og fra siden med logoet på gitter, hjelm og hjul (Mercedes, BMW og Audi har eget gitter, alle andre mærker virker også), og bybussen med linje og mål i ruden | `tegn(c, 'ler', x, y, b, maerke='bmw')` · `tegn(c, 'papir', x, y, b, visning='bus', linje='5C', maal='NØRREBRO')` |
| `skilte.py` | butikker med ægte logo (28 klar, alle navne i biblioteket virker), byskilt, gadeskilt, S-togsskilt, vejskilt, byzone, neonrør | `butik('NETTO')` · `station('Nørrebro')` · `gadeskilt('Nørrebrogade')` · `byskilt('NØRREBRO')` · `paa_pind(...)` · `klik_paa(...)` |
| `by.py` | en dansk gade, der kører forbi, med ægte butikker i stueetagen | `raekke('papir', butikker=('7-ELEVEN', 'NETTO', 'LIDL'))` · `koer(...)` |

## Danske penge

| Fil | Hvad | Prøv |
|---|---|---|
| `automat.py` | Danske Banks hæveautomat i alle materialer med levende skærm: velkommen, pin, beløb, vent, penge, afvist, saldo | `haev(c, x, y, b, dt, beloeb=5000)` · `tegn(c, x, y, b, 'afvist')` |
| `seddel.py` | 1000, 500, 200, 100 og 50 kr. i rigtige størrelser: bøjer, falder, flyver, lander, vifter | `regn(c, t, 26, lag='bag', vaerdier=(1000, 500, 200))` · `bunke(...)` · `bue(...)` · `vifte(...)` |
| `seddeltaeller.py` | maskinen, der tæller op til tallet i linjen | `tegn(c, x, y, b, t, t0, t1, 42)` |
| `papirer.py` | kassebon, girokort med kvittering, rykker, lønseddel, papir der rives eller brænder | `giro(6500, stempel='RYKKER')` · `bon('NETTO', [...])` · `riv(...)` · `braend(a, b, k)` |

## Materialer, tekst, glas og overgange

| Fil | Hvad |
|---|---|
| `materialer.py` | samme tegning i papir, filt, træ, ler, voks, gelé, krom, guld, broderi, linoleum, tegneserie, kridt, blåtryk og neon (`lav`), og ethvert billede som strik, mosaik, perler, pixel eller halvtone. `ord_` laver ord i materialet |
| `streg.py` | bogstaver, der skrives i rigtig rækkefølge: finger i dug, kridt, spray, sne |
| `rude.py` | dugget glas: ord skrevet med en finger, en hånd der tørrer, dryp, vand der stiger, ringe på slaget |
| `maske.py` | strikmasken, der rulles ned række for række, og en tegnet, anonym figur at lægge den på |
| `pinata/` | **enhver ting, ethvert logo eller ord som piñata af crepepapir**: hænger i en snor, bliver slået med en pind og springer på slaget, så konfetti, slik med ægte mærker eller danske sedler vælter ud. **Papirflag** med et ord pr. flag, hvor bogstaverne falder ud, når de bliver sunget, eller brænder. Rapperen som papirklip i tre toner. 26 figurer klar (lama, æsel, papegøje, chili, telefon, WhatsApp, kuffert, hus, flaske …). `pinata.haeng(c, pinata.lav_logo('whatsapp'), x, y, t, slag=(1.0,), brud=1.6, slik='penge')` · `pinata.raekke(c, (('Mami', .5), ('rica', 1.0)), 150, t)` · `eksempel/pinata_proeve.py` |
| `kaede.py` | guldkæden falder om halsen, og et ur, der kan synke i vand |
| `overgange.py` | 21 overgange, hvor noget fysisk sker: dør, skak, rul, persienne, riv, brænd, splint, dug, vindue, pisk, hul, strik, blade, klap. Nye 2026-12-24: `kasser` (det næste billede falder ned i klodser), `maler` (en malerrulle maler det frem), `ark` (et ark glider op som i en app), `aftryk` (håndtryk ét for ét), `klud` (et stykke stof trækkes hen over), `mund` (ind gennem en åben mund), `lodret` (kameraet følger noget, der flyver op). **Vælg den, der er sangens egen ting:** malerrullen i en sang om at bygge, kluden i en om trylleri |
| `dymo.py` | præget Dymo-strimmel (label maker) med hævede bogstaver og glans: `strimmel('HVERDAGSTING', 128, ikon='hjerte')` og `saet(I, q, x, y, rot, s)`. Til en dom, en pris, et navn eller LIKE/FØLG/SKRIV |
| `billeder/`, `ttf/`, `maerker/foto/` | hånden, natgaden, skrifterne og udklippene. Kilderne står i `assets/KREDITERING.md` |

## Regler

- **Præcis på ordet:** tingen er helt fremme i samme billede, som ordet er sunget. Den begynder 0,10-0,25 s før.
- **Nyt materiale hver gang.** Tingene er de samme, men verden, materialet og idéen skal være ny i hver video. Brug 3-6 af dem i én video, ikke alle.
- **3D på enkelte ting er i orden i alle stile** (`drej`, `kort`, `moent`, `seddel`). Hele videoer i 3D er kun nogle gange.
- **Penge er altid i bevægelse, skrå eller buede.** Aldrig en flad kopi af en seddel. Kort og girokort har opdigtede navne og numre.
- **Strik, mosaik og perler af fotos** skal være mindst 800 px brede, ellers kan man ikke se, hvad det er.
- **Masken** lægges på den tegnede figur, ikke på et foto af en rigtig person.
- **Mærket sidder på tingen, som det gør i virkeligheden,** og må ikke ligne en reklame eller et samarbejde.

## Mangler der noget?

- **Et logo:** `python3 stile/logo.py find "navn"`, så `hent` og til sidst `ark` for at se det.
- **En ting:** find eller få et billede, klip det fri med `python3 stile/rapper.py --klip foto.jpg`, og gem det som `maerker/foto/<navn>.webp` (højst 2000 px). Så virker `udklip.ting(c, '<navn>', …)` med det samme.
- **Et nyt sted eller en ny butik:** `skilte.andet('NAVN', plade, skrift)`.
- Skriv den nye ting i tabellen her, og commit.
