# zoom/: ét kamera, der trækker sig ud hele vejen (Uendeligt zoom, Stor Mand, §BG)

Hvert billede viser sig at være en lille ting i det næste: kortet er etiketten på en plade, pladen er midten af et ur, uret er et klistermærke på en dollar, dollaren sidder i en brødrister … og til sidst sidder det hele på én stor mand, som selv er et lille billede på kortet, filmen begyndte med. Ingen klip. Alt er trykt i to farver: blå kuglepen og gul tusch på papir.

```bash
export ROD=/sti/til/arbejdsmappe
python3 eksempel/hent.py                                                   # fotos (StockSnap, Burst), Natural Earth og OpenStreetMap i $ROD/hent
python3 ../../../stile/rapper.py "Tobias Rahim" $ROD/tr --link LINK        # rapperens billeder; "Andreas Odbjerg" i $ROD/ao
cp $ROD/tr/video-03.jpg $ROD/hent/v3.png                                   # billedet, de to bliver klippet fri af
python3 eksempel/lav.py $ROD/hel.wav al_v0.json al_v1.json                 # loop.wav + eksempel/ord.json (tiderne pr. ord)
python3 eksempel/plader.py                                                 # alle flader, 1-2 minutter -> $ROD/pl. Én ad gangen: plader.py bar aakort
HOJ=760 eksempel/ark.sh $ROD/ark.jpg 8 55 150 245 345 480 585 685          # se dem
bash ../vaerktoej/byg.sh $PWD/eksempel/film.py stor 1677                   # hele filmen, 5-6 minutter i baggrunden
bash ../vaerktoej/lever.sh stor $PWD/eksempel/loop.wav ud.mp4 28.5
```

| Fil | Det, den gør |
|---|---|
| `tryk.py` | trykkeriet. `Lag` er en flade med mængden af blåt og gult blæk (`kb`, `ky`). `blaek(gråt foto)` gør et foto til blæk, `raster` giver trykkeriets prikker, `farv` giver papir, ujævnt blæk og forskudte farver. Fotos, streg og skrift bliver til farve samme sted, så de hører sammen. Skift `BLAA`, `GUL` og `PAPIR`, og hele filmen skifter farve |
| `pen.py` | kuglepennen. `streg`, `skravl` (skravering, der bliver tegnet), `haand` (håndskrift), `mand` (den lille tegnede mand med led) og `Tekst` (ordene står som tomme omrids og bliver fyldt ud på ordet; nøgleord får gul tusch bagved) |
| `eksempel/film.py` | 15 niveauer (`Niv`), kameraet og render |
| `eksempel/plader.py` | fladerne til netop denne sang |

**Sådan virker zoomet.** Et niveau er en klasse med `A = A_(x, y, størrelse, drejning)`: dér ligger det forrige billede. `bund` tegner det, der er bagved, `over` det, der er foran, og `maske` klipper det forrige billede til (firkant, rund eller en sti). Med `hul = True` kan man se igennem det forrige billede. `matrix(k, u, t)` regner én glidende bevægelse ud fra det forrige billede i fuld skærm (`u = 0`) til dette (`u = 1`). Den følger det punkt, der ligger fast i begge, så zoomet aldrig hopper. Det sidste niveau peger på det første, og så er filmen en ring.

**Regler, der holder det roligt**
- 95 % af turen sker på 0,7 s omkring linjens første ord, og resten er en langsom drift, mens ordene bliver sunget. Hele tiden samme fart giver kvalme og ulæselig tekst.
- Turen starter 0,52 s før linjens første ord og er landet 0,22 s efter.
- Det forrige billede må fylde 10-30 % af det næste. Mindre end 10 % er for langt et spring, mere end 30 % ligner et almindeligt zoom ud.
- Højst én hændelse pr. linje oven i zoomet.
- `foelg = True`, når det forrige billede sidder på noget, der bevæger sig (hjertet banker, manden svajer). Ellers glider det af.
- Bevægelsessløringen er op til ni delbilleder, og kun når farten er høj.
- Alle flader skal have kant nok: `HEL` er til dem, der ses gennem et rundt hul.

Motoren kan bære andre farver og materialer (fx sort og rød på avispapir). Zoomet må ikke bruges igen som idé uden, at brugeren beder om det: den er brugt til Stor Mand.
