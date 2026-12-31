# modlys/: publikum foran ét blændende scenelys, og ordene er selve lyset (Modlyset, Anton Westerlin, Lamin, Ozzy – Entré, §CD)

Lavet 2026-12-31. **Coveret er hele verdenen:** rød og orange røg, ét kæmpe lys og sorte hænder. Der er ikke andet i filmen. Hver linje er noget, hænderne holder op foran lyset, og ordene er scenelyset, der tænder ét ord ad gangen.

![](oversigt.jpg)

## Hvorfor alt hører sammen

Alt i billedet er **kun lysstyrke** (`k.E`), også fotos, optagelser, 3D-hænder, sedler og bogstaver. Først til allersidst bliver lysstyrken til farve med **coverets egen farvekurve** (`lut.npy`, målt på coveret: hvor lyst → hvilken farve). Derfor kan en telefon fra ét foto, et publikum fra en optagelse og en rapper fra et pressefoto stå i samme lys. Nyt cover = ny kurve: slet `lut.npy`, læg coveret som `w/cover1000.jpg`, og ret de to felter (venstre og højre side) i `_lut()`.

## Sådan virker det

| Del | Hvad den gør |
|---|---|
| `K(t, bund, kilder, straaler, roeg, seed)` | et nyt billede: røg, der lever, med lyskilder `(x, y, rx, ry, styrke)` og stråler `(x, y, vinkel, bredde, styrke)` |
| `publikum(k, navn, ts, y, sk, …)` | et publikum i silhuet foran lyset. `navn` er en matte fra `forbered.py` eller et foto i `pex/`. Alt under kanten er sort |
| `haender(k, [han(…)])` | 3D-hænder i silhuet (fra `skygge/`), der kan gribe om en seddel eller et krus |
| `ordlys(k, rækker, t, px, py)` | ordene tænder som lamper: skarpt bogstav, stråler væk fra pæren `(px, py)`, og et blødt mørke bag, så rækken altid kan læses. Næste ord står svagt |
| `staa(top, række, række, …)` | stabler rækkerne med lige meget luft og giver Å og É plads |
| `storskaerm(k, foto, sx, sy, sk, …)` | et foto af rapperen på en LED-væg i røgen, med publikum foran |
| `k.farve(rgb, a)` | det eneste, der må have sin egen farve: telefonens skærm |
| `fremk(k)` og `korn(I, n)` | lys → coverets farver, slør i det lyse og korn |

## Optagelser → silhuet

`python3 forbered.py m14084 0 10.1 [sel]` gætter baggrundens lys i nabolaget og deler med det, så kun **omridset** er tilbage. Scenelyset i den oprindelige optagelse forsvinder, og vores eget kan stå bag. `sel` er til optagelser med lidt kontrast. En matte fylder ca. 280 MB, så den ligger i `mat/` og aldrig i repoet.

## Overgange (`overgang.py`)

Alle er noget **lyset, røgen eller hænderne** gør: hvidt glimt, slukket lampe, ind gennem lyset, op, ned, hurtig drejning, spring på slaget, røg, ild nedefra, en stråle, der fejer hen over, iris, dobbelteksponering, vægge af lamper, der går ud, og en hånd lige foran linsen. `daemp()` og `glo()` holder dem røde: **et rødt lys, der bliver svagere, bliver mørkerødt og aldrig gråt.**

## Kør den

```
LYS_ROD=mappe python3 start.py stil st/ 0 222 930 1352 stor      # prøvebilleder
ROD=mappe ../vaerktoej/byg.sh start.py navn 1667                 # hele filmen, ca. 3½ minut på 4 kerner
```
`byg.sh` starter `start.py` fra projektmappen, så kopiér `start.py`, `motor.py`, `overgang.py`, `forbered.py`, `lut.npy` og `ord.json` derhen først. Fotos (`pex/`), optagelser og cover (`w/cover1000.jpg`) ligger ikke i repoet. Numrene står i `assets/KREDITERING.md`.

## Til en ny sang

Tag motoren, og find **en ny ting, som lyset er**: billygter, en projektør på et stadion, solen bag en dør, en svejseflamme. Publikum og hænder hører til Entré.
