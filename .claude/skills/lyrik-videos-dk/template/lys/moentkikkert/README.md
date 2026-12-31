# moentkikkert/: hele verden set gennem en møntkikkert (Møntkikkerten, ZK – Udsigt, §CA)

Lavet 2026-12-31. Det koster 20 kr. at se udsigten. **Alt i filmen er enten kikkerten selv eller det, man ser i den.** Hjemme er gråt, drømmen er varm. Kikkerten er ét rigtigt foto, der er skilt i lag, så hovedet kan nikke, dreje, blinke og få en ven ved siden af sig. Den har et ansigt, og det er hele tricket.

![](oversigt.jpg)

**Kan bruges til:** drømme, udsigt, at blive holdt øje med, at komme væk, at tiden går, ferie, at kigge på nogen. Linsen virker også alene i en anden stil: ét kig i en kikkert på ordet *se*, *langt væk*, *spotter* eller *øje*.

## I gang

```bash
export LYS_ROD=$PWD                                   # arbejdsmappen. Billederne ligger i $LYS_ROD/u (eller KIK_ROD)
python3 forbered_kikkert.py foto.jpg u/lag            # Pexels 14749287, 2600 px bred: bag.jpg og kik.npz (krop og hoved)
python3 start.py proeve.jpg                           # kikkerten med to verdener i øjnene
```

Hele *Udsigt* kræver fotografierne (`u/foto/ID.jpg`), optagelserne (`u/vid/ID.mp4`) og ZK's to egne videoer (`u/mv/`). Numrene står i `forbered.py`, `film.py` og `assets/KREDITERING.md`.

```bash
python3 forbered.py u; python3 forbered_moelle.py u; python3 forbered_figur.py u
python3 lyd.py fuld.wav u/ud/lyd.wav
python3 film.py                                       # skriver de ord, der står for kort
python3 samlet.py stills mappe 0 4.7 13.95 21
python3 samlet.py bid 0 53 00.mp4 &  …                # 32 stykker, fire ad gangen
```

## `kikkert.py`

| Kald | Det gør den |
|---|---|
| `linse(L, t, r, fok, dobbelt, luk, lgrad, ryst)` | lægger verdenen L bag glasset: rund blænde, tønde-fordrejning, farvekant, støv, fnug og fedtfinger. `fok` = uskarp, `dobbelt` = de to øjne er ikke samlet (dobbeltsyn), `luk` 0-1 = metalbladet, der falder ned, når tiden er gået |
| `kikkert(L, x, y, s, rot, drej, nik, lys, oejne, plader, foer)` | kikkerten med halsen i (x, y). `oejne` = to gange (billede eller farve, styrke, lukket 0-1). `drej` = ser til siden, `nik` = ser ned. `plader` = skilte på soklen. `foer` = noget mellem krop og hoved |
| `gennem(k, …)` | kører ind gennem et øje (`ind:0`, `ind:1` i `film.py`) og ud igen (`ud:0`) |
| `sving(A, B, k, retning)` | kikkerten bliver revet til siden. Overgangen inde i linsen |
| `se('foto/ID', px, py, zoom, rot)` | et foto med punktet (px, py) midt i linsen. `klip('navn', sek)` er et billede fra en optagelse |
| `graa`, `guld`, `rosa`, `aften(L, himmelmaske, hz)` | hjemme, drøm og solnedgang. `aften` skifter himlen ud |
| `ordmaske('ROTTERDAM', x, y, st)` + `verdord(L, maske, himmelmaske, farve, styrke, dis)` | ordet står ude i landskabet, bag broen eller møllen |

## Fælder

- **Øjet viste ansigtet to gange.** Billedet i øjet er højt og smalt, og kanten blev spejlet. Nu fylder det altid hele øjet: `q = max(r / R0, min(r / 540 · 1,04, 1))`.
- **En optagelse på afstand er for lille.** Møllen blev et foto med vingerne skåret af og drejet i kode (`forbered_moelle.py`).
- **Ord på lys himmel forsvinder.** `top(L, .35-.5)` gør himlen mørkere foroven, og ord ude i landskabet er mørke mod lys himmel.
- **Ord, der slutter lige før den næste linje.** `_tider()` lader hver blok stå, til den næste begynder, og sørger for, at de aldrig ligger oven i hinanden.
- **Rapperen står højt i klippet.** Så skal linjen ligge på benene (`T(til, 1020, …)`), ikke hen over ansigtet.
- **Mønten i farten.** Ni billeder i samme eksponering, men med samme vinkel i alle ni, ellers ligner den en stak tallerkener.
- **Silhuetten på *skinne*** skal skæres ud mod havet i samme række (`forbered_figur.py`), ikke med én fast farvegrænse.
- **Et menneske fra et billedbureau hører ikke til i et vindue hos Danske Bank.** Banken fik sin egen kikkert, der kigger igen.
