import sherpa_onnx, soundfile as sf, numpy as np, sys, json
M='sherpa-onnx-whisper-turbo/'
import glob
enc=[f for f in glob.glob(M+'*encoder*.onnx') if 'int8' in f] or glob.glob(M+'*encoder*.onnx')
dec=[f for f in glob.glob(M+'*decoder*.onnx') if 'int8' in f] or glob.glob(M+'*decoder*.onnx')
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=enc[0],decoder=dec[0],tokens=glob.glob(M+'*tokens.txt')[0],language='da',task='transcribe',num_threads=3)
y,sr=sf.read(sys.argv[1]); y=y.astype(np.float32)
def dec_(a,b):
    s=rec.create_stream(); s.set_option("max_tokens_per_second","25"); s.accept_waveform(sr,y[int(a*sr):int(b*sr)]); rec.decode_stream(s); return s.result.text.strip()
if __name__=='__main__':
    step=float(sys.argv[2]) if len(sys.argv)>2 else 10
    t=0
    while t<len(y)/sr:
        print(f'{t:6.1f}', dec_(t,t+step),flush=True); t+=step
