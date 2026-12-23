"""Ordtider med faster-whisper: flere kørsler (modeller x start-offsets x prompts) -> multi.json.
Brug: python fw_multi.py lyd.wav START SLUT [--models medium.en,small.en | mobiuslabsgmbh/faster-whisper-large-v3-turbo] [--offsets=-3,-1.7,-0.9,-0.1,0.15] [--lang en|da] [--prompt "første linje"]  (negative offsets kræver "=")
Medianen af mange kørsler (fw_median.py) er mere stabil end én kørsel eller korte scan-vinduer.
- Lyd læses med soundfile og gives som numpy (faster-whisper/PyAV kan fejle med TypeError på metadata_errors).
- HF Hub 429: modeller hentes med retry-løkke.
- Transskribér kun afsnittet (+ lidt luft); hele sange kan hænge på CPU.
"""
import sys, json, time, argparse
import soundfile as sf, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('wav'); ap.add_argument('start', type=float); ap.add_argument('end', type=float)
ap.add_argument('--models', default='medium.en,small.en'); ap.add_argument('--offsets', default='-3,-1.7,-0.9,-0.1,0.15')
ap.add_argument('--lang', default='en'); ap.add_argument('--prompt', default=None); ap.add_argument('--out', default='multi.json')
a = ap.parse_args()
from faster_whisper import WhisperModel
from huggingface_hub import snapshot_download
aud, sr = sf.read(a.wav, dtype='float32')
if aud.ndim > 1: aud = aud.mean(1)
if sr != 16000:
    import subprocess, tempfile
    tmp = tempfile.mktemp(suffix='.wav'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', a.wav, '-ac', '1', '-ar', '16000', tmp], check=True)
    aud, sr = sf.read(tmp, dtype='float32')
runs = []
for model in a.models.split(','):
    repo = model if '/' in model else 'Systran/faster-whisper-' + model  # fx mobiuslabsgmbh/faster-whisper-large-v3-turbo (dansk)
    for i in range(8):
        try: path = snapshot_download(repo); break
        except Exception as e: print('retry', model, e, flush=True); time.sleep(15 * (i + 1))
    m = WhisperModel(path, device='cpu', compute_type='int8', cpu_threads=4)
    for j, off in enumerate(float(x) for x in a.offsets.split(',')):
        s0 = max(0, a.start + off); prompt = a.prompt if j % 2 else None
        segs, _ = m.transcribe(aud[int(s0 * sr):int(a.end * sr)], language=a.lang, word_timestamps=True, beam_size=5, initial_prompt=prompt)
        ws = [[w.word.strip(), round(w.start + s0, 3), round(w.end + s0, 3)] for s in segs for w in s.words]
        runs.append({'model': model, 'a': s0, 'words': ws}); print(model, s0, len(ws), flush=True)
        json.dump(runs, open(a.out, 'w'), ensure_ascii=False)
