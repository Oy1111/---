import sys
sys.argv=['x','vocals16.wav']
exec(open('asr.py').read().split("if __name__")[0])
import soundfile as sf
y2,_=sf.read('song16.wav',dtype='float32')
def dec2(a,b):
    s=rec.create_stream(); s.set_option("max_tokens_per_second","25"); s.accept_waveform(sr,y2[int(a*sr):int(b*sr)]); rec.decode_stream(s); return s.result.text.strip()
for a,b in [(19.8,23.0),(23.8,27.0),(27.5,31.0),(31.8,35.0),(31.8,33.0),(33.0,34.0),(34.0,35.0),(33.0,34.4),(35.4,38.5),(38.5,40.4),(40.4,44.3)]:
    print(f'{a}-{b} V: {dec_(a,b)} | M: {dec2(a,b)}',flush=True)
