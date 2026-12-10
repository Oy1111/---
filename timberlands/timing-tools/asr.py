import sherpa_onnx, soundfile as sf, numpy as np, sys
M='/tmp/mdl/sherpa-onnx-whisper-turbo/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'turbo-encoder.int8.onnx',decoder=M+'turbo-decoder.int8.onnx',tokens=M+'turbo-tokens.txt',language='da',task='transcribe',num_threads=4)
y,sr=sf.read(sys.argv[1] if len(sys.argv)>1 else 'vocals16.wav',dtype='float32')
def dec_(a,b):
    s=rec.create_stream(); s.set_option("max_tokens_per_second","25"); s.accept_waveform(sr,y[int(max(0,a)*sr):int(b*sr)]); rec.decode_stream(s); return s.result.text.strip()
if __name__=='__main__':
    st,en,win,hop=map(float,sys.argv[2:6])
    t=st
    while t<en:
        print(f'{t:6.1f}', dec_(t,t+win),flush=True); t+=hop
