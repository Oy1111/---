# Lysbordet (bygget direkte efter brugerens reference R11, Holy Moly-videoen)

Ét stort bord med film og dias, og en lup, der kører fra billede til billede. Intet klip i hele videoen.

- `lysbord.py`: bordet. `Foto()` klargør et billede (rapperen klippes selv fri, så han bevæger sig lidt mere end baggrunden, og stillbilledet lever), `Strimmel()` er en 35 mm-strimmel, `Dias()` er et dias, `krids()`/`ring()`/`streg()` er den røde fedtstift, `Bord().tegn(K, t)` tegner det hele med lup og bevægelsessløring, `linjer()` og `skriv()` er teksten.
- `eksempel/branco.py`: hele Branco – Ingen introduktion (34,3 s, 80 slag). `STOP` er listen over, hvad luppen kigger på hvornår, og `bord()` er, hvad der ligger hvor.
- `eksempel/hent_dias.py`: henter de rigtige fotos til diasene (StockSnap, Burst og iNaturalist, alle frie).

**Målt i referencen:** hvid plade (243,244,247) med svagt mørkere kant og støvfnug; strimlen er 636 px høj, billederne 677 x 428, hullerne 51 x 42 med 86 px imellem, og de lyser helt hvidt; orange tal i kanten ("11 ▸ 11A"); dias er lyse grå rammer på 900 px med vindue 665 x 440 (eller på højkant); luppen står på x 510, y 1005 med sort ring (ydre 315, indre 281), klar fod (401) med lys kant, og den forstørrer 1,5 gange; luppen kører lidt foran kameraet, og en kørsel tager 0,3-0,4 s med kraftig sløring; Anton i sort, lille linje 90 px og nøgleord 160-200 px, kun ca. hvert tredje nøgleord er rødt (190,24,36), og ordet toner frem i 3 billeder; teksten har et hvidt skær, når den går ind over filmen; slutningen zoomer ud over hele bordet, hvor LIKE, FØLG og SKRIV kommer nedenunder, og så ind igen til første billede = loopet.

**Fælder:** mørke musikvideo-billeder skal åbnes (`gamma` .58-.75), ellers er de sorte huller på det lyse bord. Tegn aldrig skygge under hullerne i filmen, for så bliver de grå. Sørg for, at det vigtige på billedet ligger inden for 187 px fra luppens midte. Mærker med stiften må ikke kunne ses i det første billede. Den sidste linje må gerne blive stående 0,15 s ind over loopet, så ordet kan læses.
