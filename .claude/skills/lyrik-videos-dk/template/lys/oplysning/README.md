# oplysning/: rigtige gamle film i 9:16, og én rød mærkat (Oplysningsfilmen, Shooter Gang – Hverdagsting, §BU)

Lavet 2026-12-30. En oplysningsfilm fra 1950'erne: hver linje er et nyt, ægte filmklip fra Internet Archive (Prelinger, offentlig ejendom), der løber ud i overbelyst hvidt foroven, så teksten altid har ro. Alt er sort-hvidt. Det eneste med farve er en præget Dymo-mærkat, der bliver klistret på det, linjen handler om. **Brug den, når en sang har et ord, der kommer igen og igen og kan sættes på ting** (en dom, en pris, et navn, en undskyldning).

```bash
export ROD=/sti/til/arbejdsmappe                    # her kommer film/ og kl/ til at ligge (ca. 2 GB, ligger ikke i repoet)
D=.claude/skills/lyrik-videos-dk/template/lys/oplysning; V=$D/../vaerktoej
python3 $D/soeg.py "alarm clock" "barber" "police"  # find film: id, titel og år
(mkdir -p $ROD/film; cd $ROD/film; echo Sleepfor1950 BodyCare1948 | tr ' ' '\n' | xargs -P5 -I{} bash $D/hent.sh {})
python3 $D/ark.py Sleepfor1950 6 16                 # hele filmen på ét ark, et billede hvert 6. sekund. Så: ark.py id .25 16 350 360 224 _t
# skriv klippet i klip.py: navn=(film, start, længde, midte 0-1, bredde i px)
curl -L -o $ROD/realesr-general-x4v3.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
pip install torch --index-url https://download.pytorch.org/whl/cpu
for i in 0 1 2 3; do nohup nice python3 $D/op.py $i 4 > $ROD/log$i & done     # 640x480 -> skarpt i 1080 bredt. 1-2 s pr. billede pr. kerne
python3 $D/eksempel/film.py stor $ROD/p_ 14 105 320 # prøvebilleder
python3 $V/stribe.py $D/eksempel/film.py 1702       # vandmærket og hele filmen på ark
bash $V/byg.sh $D/eksempel/film.py navn 1702        # hele filmen
```

| I `eksempel/film.py` | |
|---|---|
| `bil(navn, sek, z, px, py, top='lys'\|'moerk', ramp)` | klippet fylder bredden, står på bunden og løber ud i hvidt eller sort foroven. Det er det, der får et 4:3-klip til at fylde 9:16 uden kanter |
| `GR` | gradering pr. klip (sort, hvid, gamma). Uden den ser 25 film ud som 25 film |
| `maerkat(I, t, t0, x, y, rot, s, tekst)` | mærkaten falder ned på ordet, slår til og bliver siddende. `foer=True`: sad der allerede |
| `leder('ONSDAG')` | filmens nedtællingscirkel med dagen i, klar til *onsdag*, *på fredag* eller 3-2-1 |
| `bevis()` | garantibevis, der rives midt over |
| `s_tv(...)` | coveret kører på et rigtigt fjernsyn fra 1961 |
| `o_slip o_iris o_viser o_braend o_negativ o_blad o_pupil o_oeje o_tremmer o_persienne o_roeg o_striber o_stjerne …` | 25 overgange i film: billedet hopper i porten, blænden lukker, filmen brænder, negativ, vendt blad, ind i pupillen |
| `film(I, n, t)` | korn, ridser, støv, vævning. `KORN=0` giver et rent billede til look-tjekket |
| `laesbar(OT, FRA)` | sørger for, at hvert ord kan ses i mindst 0,36 s, også i hurtig rap. Kan kopieres til alle videoer, der bruger `Fraser` |
| `tekst(I, t)` | bogstaverne er sorte på lyst og creme på mørkt og skifter selv i en overgang |

Mærkaten ligger i `template/ting/dymo.py` og kan bruges i alle stile (rød, sort, blå; med hjerte, plus eller taleboble).

## Fælder

- **Se klippene i bevægelse, før de skæres til.** Fire af 38 blev kasseret først på arket: et hjerte, man ikke kunne genkende, tremmer, der lignede striber, "venner" med kun én person. Er tingen ikke tydelig på ét billede, så find en anden film.
- **Start klippet, når billedet er rent.** Hjertefilmen begyndte med en titel ("diagrammatic view of the heart"), der blinkede i negativ i overgangen.
- **Opskaleringen skal være blandet:** 72 % kunstig og 28 % almindelig. Ren AI giver plastikansigter.
- **For meget korn er uro.** Look-tjekket faldt på kornet alene (0,03 mod 0,34 uden). Halvt korn er nok.
- **Tingene i klippet skal stå under y 545**, ellers er der en kant, hvor det hvide begynder.
- **Mærkaten må ikke røre vandmærket ved y 1445.** Læg den ved 1330 eller derover, eller ved 1566 eller derunder.
- Menneskerne i filmene er skuespillere og forsøgspersoner fra dengang. Sæt aldrig en anklage på dem ved navn, og læg aldrig våben eller stoffer i deres hænder.
