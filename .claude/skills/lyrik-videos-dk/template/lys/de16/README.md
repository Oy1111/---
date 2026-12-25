# De 16: ét klip på 10 sekunder pr. reference

Oversigt, farver og hvad der skal ramme: `references/de-16.md`. Linje for linje: `references/scene-opskrifter.md` §BA. Billede: `stile/de-16.jpg`.

## Kør et klip

```bash
S=.claude/skills/lyrik-videos-dk; D=$S/template/lys/de16; export ROD=/sti/til/arbejdsmappe
python3 stile/hent_sang.py "larry" $ROD/sang                                  # brugerens egne sange fra alle grene
bash $D/hent_billeder.sh $ROD/foto && python3 $D/klargoer.py $ROD/foto      # billeder fra kunstnernes egne videoer og frie fotos (kun første gang, 30 sek.)
export FOTO=$ROD/foto; mkdir -p $ROD/r13; python3 $D/lav_lyd.py r13 $ROD/sang/larry-16/larry.mp3 $ROD/r13/lyd.wav   # start og længde står i klip.json
python3 $D/r13_natlejlighed.py stil $ROD/s_ 10 60 120                         # små prøvebilleder: s_0010.png, s_0060.png …
python3 $D/r13_natlejlighed.py stor $ROD/s_ 60                                # stort (540x960). bash vaerktoej/stor.sh fil.py ud.jpg 10 60 samler dem på ét ark
bash $S/template/lys/vaerktoej/klip.sh $D/r13_natlejlighed.py r13 r13/lyd.wav "klar.mp4"     # 1-2 min.: fire processer, lyd, måling, ark og loop
```

`klip.json` har sang, antal billeder `N`, `start` og `sek` i sangen og hvert ord med tid. Nyt klip: skriv en ny nøgle dér, og kopiér det klip, der ligner mest.

## `f16.py`, det fælles

| Funktion | Det gør den |
|---|---|
| `laes(k)` | ordene med tider, antal billeder og længden fra `klip.json` |
| `Fraser(ord, [([rækker], slut, {y, x, max, just, cap, luft})])` | teksten i rækker, der passer til bredden. `*ord*` er nøgleordet, `_ord_` kursiv, `¤` skriver en rigtig stjerne (C¤SINO), `~` er en fast række |
| `note`, `vand`, `slut` | noten, RAPFRADK og LIKE/FØLG/SKRIV i klippets farver |
| `fri(fil)` | person klippet fri fra et foto (gemmes, så det kun tager tid første gang) |
| `flade`, `oven`, `til_skia`, `saet` | tegn i skia, læg lag sammen, og flyt mellem numpy og skia (0-1 og ganget med alfa) |
| `korn`, `vig`, `pust`, `sloer`, `flyt` | korn, mørke kanter, glød, slør og kamera |
| `koer(billede, N)` | gør filen til et program: `stil`, `stor`, `del a z ud.mp4` |

## Billederne ligger ikke her

Rapperens billeder hører til fotografen og pladeselskabet, så de hentes hver gang til arbejdsmappen: `hent_billeder.sh` tager billeder fra musikvideoerne, og `klargoer.py` henter de frie fotos og skærer alle udsnit til. Mappen gives som `FOTO=` (ellers `$ROD/../v`). Kilderne står i `assets/KREDITERING.md`. Til en ny sang: `stile/rapper.py`, `stile/hent_yt.py` og `stile/soeg_foto.py`. Klip 8, 10 og 14 er stykker af de hele videoer og skal bruge deres arbejdsmappe som `FILMROD=`.

## Fælder

- `til_skia` i `f16` vil have 0-255. Er alt 0-1, så brug udgaven øverst i `r16`, ellers er billedet usynligt.
- En stjerne i et censureret ord skal skrives `¤`, for `*` er mærket for nøgleord.
- Å's ring rammer rækken ovenover: afstanden skal være mindst 0,8 gange versalhøjden (`luft=98` til 124 px), eller flyt ordet en række op. Se det i stort format, for på arket ligner det, at der er plads.
- `cv2.remap` og `cv2.Sobel` vil have float32.
- To ord i ét felt i `klip.json` ("all in") får skriften og indekset til at tælle forkert. Del dem.
- Korte ord ved hurtig rap: flyt tiden op til 0,05 s, så hvert ord står mindst 0,25 s.
- Ild af for få trin får ribber: mange små skridt og lidt slør. Et ansigt, der opløses med støj, ligner et kranie: tag en blød udtoning og vind i stedet.
- En tegnet sky ligner en sten. Brug et rigtigt foto af skyen.
- En note må ikke ligge hen over ansigtet eller luppen: læg den i det tomme felt over vandmærket.
