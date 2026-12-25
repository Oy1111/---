# Ordtider: CTC forced alignment (bedst) + Whisper (fra "For Livet" og "December", 2026-12-18)

Stierne øverst i hver fil peger på den session, de blev lavet i (`/tmp/claude-0/s/.../scratchpad/`). Ret `SCR`/`M` til din egen scratchpad først.

| Fil | Hvad den gør |
|---|---|
| `sep.py` | Spleeter 2-stem (sherpa-onnx, fp16) → `vocals.wav`. Bruges kun til vokal-envelope og anslag, ikke til Whisper. |
| `wh.py` | Fælles `dec(a,b)`: Whisper turbo int8 (sherpa-onnx), dansk, `max_tokens_per_second=25`, på HELE mixet (16 kHz). |
| `fine.py` | Scanning med korte vinduer: `python3 fine.py a0 a1 ud.json [vindue] [trin]`. Brug **1,3 s vindue, 0,45 s trin**. |
| `ver.py` | Verifikation pr. nøgleord: [t−0,03, t+0,7], [t−0,18, t+0,55], [t+0,12, t+0,85]. Startlinje som argument (kan genoptages). |
| `ctc_align.py` | **Forced alignment af den KENDTE tekst** (bedst, fra "December"): `python3 ctc_align.py lyd.wav lydoffset chunks.json ud.json`. `chunks.json` = `[{"a":9.3,"b":46.6,"lines":["linje 1",…]}]` (mp3-tider; lyd.wav starter ved `lydoffset`). Giver `[ord, start, slut, conf]` pr. ord. Tal skrives om til ord i `NUM` (fx `'16':'seksten'`). |
| `syl.py` | Vokal-envelope + stavelsestoppe/anslag fra spleeter-vokalen → `syl.json` (til at afgøre usikre ord). |
| `fill.py` | Fletter `ctc_voc.json` (spleeter-vokal) og `ctc_mix.json` (hele mixet): gennemsnit hvis de er ≤0,15 s fra hinanden, ellers vokal-tiden. `FIX={(linje,ord):tid}` til manuelle rettelser. Skriver `tekst.txt` med ankre. |
| `gen.py` | `python3 gen.py S0 tekst.txt OUTRO` → `../timing.js` (`S0, TOTAL, OUTRO, BEAT, BEATS, LINES`). |
| `stills.sh` | `./stills.sh mappe t1 t2 …` → kontaktark `mappe/ark.jpg` (8 bred, scale 0.5). |

## Markup i `tekst.txt` (én sanglinje pr. linje, mp3-tider)
- `|` = ny tekstbid
- `*ord` = nøgleord (slam + ghost)
- `!ord` = rødt
- `ord@37.25` = fast tid (anker)

Linjens første ord skal have et anker. Ord uden anker fordeles efter stavelser over den aktive vokal-tid og snappes til nærmeste anslag (±0,09 s).

## CTC forced alignment (metoden fra "December", drill 94 BPM)

Whisper turbo på drill-vokal med autotune/808 gav mest opdigtet tekst. Når teksten er kendt, er forced alignment langt bedre:

1. Model: `sherpa-onnx-omnilingual-asr-1600-languages-1B-ctc-int8-2025-11-12` fra sherpa-onnx GitHub-releases (tag `asr-models`, `….tar.bz2`, ca. 1 GB). Input `x` = rå 16 kHz bølgeform, normaliseret (mean 0, std 1). Output `logits` med 9812 tegn-tokens (mellemrum = id 4, blank = den hyppigste argmax, typisk 0), ca. 20 ms pr. frame. Dansk æ/ø/å findes som tokens.
2. Viterbi i numpy over hele sektioner (20–40 s pr. chunk). Kør den to gange: på spleeter-vokalen og på hele mixet.
3. `fill.py`: de to var enige inden for 0,15 s på 154 af 170 ord. Resten afgøres med vokal-envelopen (`syl.py`) og Whisper-labels i 1,3 s-vinduer (`fine.py`) og skrives ind i `FIX`.
4. Brugerens egne Whisper-segmentstarter (srt/transskription) var 0,2–0,7 s for TIDLIGE. Brug dem kun til rækkefølgen.

## Beat-grid
`librosa.beat.beat_track` gav 125 BPM på et 94 BPM drill-beat. Brug i stedet autokorrelation af onset-envelopen (find perioden mellem 0,4 og 0,9 s) og fas den mod de stærkeste kick-onsets. Downbeat = den fase, hvor flest store onsets lander.

Triol-fælde ("Hun sagde", 144 BPM): autokorrelationen gav både 0,62 s og 0,42 s som toppe. Kør autokorrelationen pr. frekvensbånd (kick, snare, hihat) og se efter takt-toppen (4 slag = 1,67 s): den afgør, at slaget er 0,4166 s. Forfin perioden over hele sangen (fejl på 1 ms bliver 0,1 s efter 100 slag). CTC på både vokal og mix virkede igen: 18 linjer, alle ord ankret i `tekst.txt`, og `gen.py` springer fuldt ankrede spænd over, så `syl.json` ikke behøves.

Punkteret-hihat-fælde ("Mowgli – CPH Platform Freestyle", 2026-12-20): kam-scanningen gav 136 BPM (0,441 s), men linjerne kom hver 2,35 s. Båndvis autokorrelation (kick 30–120 Hz) gav takten 2,356 s = 4 × 0,589 s → 102 BPM; 0,441 s er en punkteret ottendedel (3-3-2-hihats). Tjek altid, om linjeafstanden er et helt antal takter af det fundne tempo. Nedslaget er den fase, hvor kick og snare er stærkest i takt-perioden, og hvor linjerne starter lige efter.

## Tredje stemme: Parakeet v3 ("Bimmer Eller Benza", 100 BPM, 2026-12-25)

CTC-modellen gav en helt tom tekst på denne sang, når den selv skulle skrive, men forced alignment af den kendte tekst virkede: vokal og mix var enige inden for ca. 0,02 s på næsten alle ord. Kun seks steder var de uenige (korte ord som *og*, *vi*, *ham* efter en pause). De blev afgjort med **`sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8`** fra samme GitHub-side (tag `asr-models`). Den kan dansk og giver tider pr. ordstykke, og den er bedre end Whisper til at se, *hvornår* et ord begynder. Rettelserne står i `FIX` i `bimmer-eller-benza/lyd/lav.py`.

- **Fælde, hvis Viterbi skrives om i numba:** gem ikke tilbagesporet som int8 og træk det direkte fra (`s -= bp[t, s]` løber over efter 127). `ctc_align.py` her bruger almindelige heltal og er i orden.
- **Find tempoet i mange takter ad gangen:** autokorrelation ved 1, 2, 4 … 48 takter skal give samme slag. Her gav alle 0,600 s.
- **Begynd loopet, hvor stemmen er stille** (vokal-envelopen), og glid 35 ms fra lyden lige før klippets start ind i slutningen.
