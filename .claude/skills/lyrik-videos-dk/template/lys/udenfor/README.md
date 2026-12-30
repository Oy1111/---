# udenfor/ : verden set gennem en telefon, og alt det, der er uden for billedet

Først fylder en story hele skærmen, varm og pæn. **Så trækker kameraet sig ud**, og man ser telefonen, hånden og det, billedet er taget af. Inde i telefonen er der solskin, udenfor er der koldt lys og rod. Det er det samme sted, tegnet af det samme kamera, så skarven passer hele vejen. Brugt i *Uden for billedet* (Maluda – Napoli, 2026-12-30).

![](../../../stile/preview/uden-for-billedet.jpg)

## Det kan den

| Hvad | Sådan |
|---|---|
| **En verden** | `Verden(Lag(I, x, y, s, d), …)`. Lag af fotos i storyens mål: 1 = 1 px, når storyen fylder skærmen, og (0, 0) er midten. `d` er dybden (0 = væggen, .03 = tingen foran). `lys`, `vis` og `bev` er funktioner af tiden. Alt inden for 1080 x 1920 er med i storyen, resten er hemmeligheden |
| **Kameraet** | `Kam(x, y, s, r)` siger, hvor storyens midte ligger, og hvor stor den er. `HEL` er hele skærmen, og `Kam(540, 1150, .40)` er trukket ud. `bane(t, (tid, kam, kurve), …)` flytter det |
| **To slags lys** | `story(L)` er varm og mættet, `hjemme(L)` er kold og grå. Kun ægte rødt beholder farven udenfor: neonskilt, Coca-Cola, cover |
| **Telefonen** | `Telefon().saet(ude, inde, k)`: en rigtig hånd med rødt cover (`telefon/`). `ned(k, n)` sænker den ud af billedet |
| **Et skud** | `skud(verden, k, kt, t, inde)` i `film.py`: kameraet `k` ser verden, telefonen er ved `kt` (`None` = ingen telefon) |
| **Storyens knapper** | `napoli/ui.py`: bjælker, profil, sted-mærkat, afstemning, musikmærke, besked fra Mor, "Deler story", "Set af 3", hjerter og LIKE / FØLG / SKRIV som klistermærker |
| **Overgange** | udtræk, telefon op med den næste story, skub inde i skærmen, terning, ind i coverets stjerne og ud af en anden, sedler gennem klippet |
| **Bevægelsesuskarphed** | `lukker(t)` måler, hvor mange px kameraet flytter sig, og lægger 1-12 delbilleder sammen |

## I gang

1. `apt-get install -y libegl1 libgles2 libgl1`, `pip install skia-python opencv-python-headless scipy soundfile numba`.
2. `bash napoli/hent.sh ARBEJDSMAPPE YOUTUBE-LINK sang.mp3` henter fotos, klipper ud og laver loopet.
3. `export ROD=ARBEJDSMAPPE/rod LYS_HENT=ARBEJDSMAPPE/hent HUSK=2`.
4. `python3 napoli/film.py stil MAPPE/ 60 165` er prøvebilleder, og `python3 napoli/tjek_ord.py` siger, hvilke ord der er for korte eller mangler.
5. Frys både `template/` og `assets/` (`mkdir frys && cp -r template frys/ && ln -s $PWD/assets frys/assets`, ellers mangler pengesedlerne), og kør `vaerktoej/byg.sh napoli/film.py napoli 1636` og `lever.sh`.

En ny sang: skriv verdenerne om i `verdener.py` (hvert sted er én funktion), og `AFSNIT` i `film.py` er klippelisten.

## Fælder

- **En verden fylder op til 1 GB.** Fire processer med alle verdener i hukommelsen blev slået ihjel. `HUSK=2` lader hver proces glemme de gamle, og prøvebilleder skal deles i sammenhængende stykker og ikke hver fjerde.
- **Kanten af fotoet kommer til syne, når kameraet trækker sig ud.** Spejling giver to af alting. Stræk den tomme væg i stedet: `op()` opad og `bred()` til siderne.
- **Ting, der kun skal ses udenfor, skal ligge mere end 560 fra midten**, ellers stikker de ind i storyen, når kameraet zoomer lidt.
- **Vandmærket ligger fast ved y = 1000.** Vigtig tekst inde i telefonen (beskeder, likes, sedlen fra mor) skal flyttes uden om det.
- **isnet kan ikke klippe en hånd om en telefon eller sorte ben på mørk baggrund.** Hånden er lavet med farvenøgle og er gemt i `telefon/`. Benene er GrabCut fra et omrids (`klip.py`).
- **En kommentar sat ind midt i en linje slugte otte ord af teksten.** `tjek_ord.py` fandt det. Kør det altid før renderen.
- **Spejlvend aldrig noget med et logo på.**
