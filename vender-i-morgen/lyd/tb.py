import sherpa_onnx, soundfile as sf, sys, os
d=os.path.dirname(os.path.abspath(__file__))+'/mdl/sherpa-onnx-whisper-turbo/'
NT=int(os.environ.get('NT','1'))
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'turbo-encoder.int8.onnx',decoder=d+'turbo-decoder.int8.onnx',tokens=d+'turbo-tokens.txt',language='da',task='transcribe',num_threads=NT)
a,sr=sf.read(os.environ.get('WAV','a16.wav'),dtype='float32')
def run(s0,s1):
    s=r.create_stream();s.set_option("max_tokens_per_second","25");s.accept_waveform(sr,a[int(s0*sr):int(s1*sr)]);r.decode_stream(s);return s.result.text
if __name__=='__main__':
    st,en,win,hop=map(float,sys.argv[1:5]);t=st
    while t<en: print(f'{int(t//60)}:{t%60:04.1f}',run(t,t+win),flush=True);t+=hop
