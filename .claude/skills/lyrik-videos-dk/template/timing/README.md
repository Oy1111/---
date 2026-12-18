# Ordtider med Whisper (fra "For Livet", 2026-12-18)

Stierne øverst i hver fil peger på den session, de blev lavet i (`/tmp/claude-0/s/.../scratchpad/`). Ret `SCR`/`M` til din egen scratchpad først.

| Fil | Hvad den gør |
|---|---|
| `sep.py` | Spleeter 2-stem (sherpa-onnx, fp16) → `vocals.wav`. Bruges kun til vokal-envelope og anslag, ikke til Whisper. |
| `wh.py` | Fælles `dec(a,b)`: Whisper turbo int8 (sherpa-onnx), dansk, `max_tokens_per_second=25`, på HELE mixet (16 kHz). |
| `fine.py` | Scanning med korte vinduer: `python3 fine.py a0 a1 ud.json [vindue] [trin]`. Brug **1,3 s vindue, 0,45 s trin**. |
| `ver.py` | Verifikation pr. nøgleord: [t−0,03, t+0,7], [t−0,18, t+0,55], [t+0,12, t+0,85]. Startlinje som argument (kan genoptages). |
| `gen.py` | `python3 gen.py S0 tekst.txt OUTRO` → `../timing.js` (`S0, TOTAL, OUTRO, BEAT, BEATS, LINES`). |
| `stills.sh` | `./stills.sh mappe t1 t2 …` → kontaktark `mappe/ark.jpg` (8 bred, scale 0.5). |

## Markup i `tekst.txt` (én sanglinje pr. linje, mp3-tider)
- `|` = ny tekstbid
- `*ord` = nøgleord (slam + ghost)
- `!ord` = rødt
- `ord@37.25` = fast tid (anker)

Linjens første ord skal have et anker. Ord uden anker fordeles efter stavelser over den aktive vokal-tid og snappes til nærmeste anslag (±0,09 s).
