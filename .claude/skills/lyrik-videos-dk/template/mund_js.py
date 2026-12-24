"""Lav motion-reels lipsync.json om til en JS-fil i VIDEO-tid (til mundsync.js).
Brug: python3 -I mund_js.py lipsync.json ud.js START_S VARIGHED_S [NAVN]
  START_S = hvor i sangen videoen starter (fx 16.6), VARIGHED_S = videoens længde (fx 55)."""
import json, sys
src, out, start, dur = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
name = sys.argv[5] if len(sys.argv) > 5 else "MUND_DATA"
d = json.load(open(src))
rate = d.get("rate", 100)
a = d["open"][int(round(start * rate)): int(round((start + dur) * rate))]
with open(out, "w", encoding="utf-8") as f:
    f.write(f"// Mund-åbning 0..1 pr. 1/{rate} s i VIDEO-tid (sang - {start} s), fra vokal-stemmens envelope.\n")
    f.write(f"window.{name}={{rate:{rate},open:[" + ",".join(f"{v:.2f}" for v in a) + "]};\n")
print("ok", out, len(a), "værdier")
