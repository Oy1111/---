# De 12 nye idéer (brugeren 2026-12-24 kl. 09.04)

Lavet, fordi brugeren skrev: "for hver ny edit, så laver du en ny stil og ny idé ligesom de her videoer … helt nye idéer og ny stil." Hver idé er til en rigtig dansk sang og har sit eget udseende. Brugeren har fået dem som ark med nummer: `stile/12-nye-ideer.jpg`. Siger brugeren "idé 3": `python3 stile/vaelg_stil.py --brug "idé 3"`. (Rene numre fra 1 til 12 er stilene i `template/lys/`.) **Brug idéerne, ikke det flade udseende:** det sagde brugeren nej til 2026-12-24 kl. 09.48.

```
python3 template/ide/hent.py                 materialet til nr. 8 og 9 (ligger ikke i repoet)
python3 template/ide/ideer.py mappe 7 9 12   tegner nr. 7, 9 og 12
python3 template/ide/beat.py lyd.wav         eget beat, 120 BPM, 24 s, sømløst (kun til fremvisninger uden sang)
python3 template/ide/klip12.py video ud.mp4 lyd.wav   alle 12 i bevægelse, 24 s, én takt pr. idé
```

Alle 12 er en funktion af tiden (`i7(t)`, t fra 0 til 2 sekunder), og hændelserne lander på slagene 0,5, 1,0 og 1,5. Hjælperne ligger i `faelles12.py`: `fra(t, start, varighed)` går fra 0 til 1, `blid` gør den blød, `hop` skyder over og falder på plads, `puls` slår på slaget, `sving(t, slag)` svinger i takt. Skift `BPM` ét sted, så følger det hele med.

| Nr. | Sang | Det, man ser | Nyttigt til andre videoer |
|---|---|---|---|
| 1 | Benny Jamz, Gilli – Mozart | nodelinjer = ledninger, fugle = noder, sko i snoren | `fugl()`, `sko()` med ægte swoosh, g-nøglen i `noegle.txt` |
| 2 | Artigeardit – Hvis væggene kunne tale | danske stikkontakter, der taler | `stik(mund=, oejne=, tape_=)` |
| 3 | Carmon – Danser Med Diablo | dansetrin: sneakers og klove | `saal()`, `klov()`, `stiplet()`, `pil()` |
| 4 | Kesi – Ligesom Mig | "Find 5 fejl" | `fyr()`, `fladbil()` med ægte mærke, `gadebillede()` |
| 5 | Thor Farlov, Kesi – Hjerte Til Salg | annonce på Vinted | `plaster()`, `stjernelinje()`, app-kort |
| 6 | MellemFingaMuzik, Gilli – A.P. Møller | containere staver navnet | `ordnet()` (pixelbogstaver), `cont()`, `maersk()` |
| 7 | Icekiid – Kobra | slipset er en kobra | kobraen, jakkesættet, slangen som O |
| 8 | Tobias Rahim, Andreas Odbjerg – Stor Mand (sangen er lavet som Uendeligt zoom, §BG) | små arbejdere passer et kæmpe foto | `arb()`, `stillads()`, foto bag og foran bogstaver |
| 9 | Carmon, Icekiid – Hun Er Varm | gammel film i varmekamera | `ironbow()`, hud fundet på farven, én person varm og én kold |
| 10 | Sivas – Blod på mine hænder | håndtryk bliver til vinger | `tryk()`, `stempel()` |
| 11 | Dani M, Icekiid – Trylleri | to hvide handsker på sort | `handske()`: hånden i tre flade toner |
| 12 | Gilli, D1ma – Falder Fra Månen | hele faldet på én skala | højdeskalaen, flyet med SAS på halen |

**Det, der virkede**
- To ting, der har samme form (slips og slange, node og fugl), er stærkere end mange ting på ét sted.
- Titlen er altid stor og kan læses på et sekund. Bunden er én farve.
- Fotoet i nr. 8 er kun gjort sort-hvidt. Ansigtet bliver ikke rørt, og arbejderne er tydeligt tegnet ovenpå.

- **Overgangen er sangens egen ting.** Ind gennem den talende mund, ud gennem et tændt vindue, containere falder på plads, malerrullen maler det næste billede, håndtryk dækker det hele, tørklædet tryller det væk, og kameraet følger ham op fra trampolinen, tilbage til første billede (loopet).

**Fælder**
- Bogstaver af containere kunne ikke læses, før alle andre containere fik samme lyse farve. Pixelskrift kræver to farver og ikke flere.
- Kobraens hoved lignede en peberfrugt, til hovedet, skjoldet og bugen fik hver sin sorte kant.
- I varmekameraet forsvandt ansigterne, da hele huden var varm. Løsningen er lokal kontrast (hud minus sløret hud), så øjne og mund bliver køligere.
- Et logo, der males i én farve (`farve=`), mister sine huller: Mærsk-stjernen forsvandt i kassen. Tegn lagene hver for sig, som `maersk()` gør.
- Tegn ikke to sorte ting oven på hinanden: fuglene måtte flyve ind under titlen og uden om nodenøglen.
- Et håndværktøj skal sidde fast i hånden i hvert billede. Malerrullen slap stangen, da kun rullen flyttede sig.
- Prøv en bevægelse på skæve tidspunkter. Tages billederne med samme afstand som takten, ser en mund, der taler, ud til at stå stille.
- Slå altid op, hvem der er med på sangen. Fire af tolv navne manglede en kunstner.
